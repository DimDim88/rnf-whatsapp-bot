from flask import Flask, request, jsonify, send_from_directory
from openai import OpenAI
import os

app = Flask(__name__)

# The key is read from the environment only; never commit it to the repository.
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"), timeout=20, max_retries=1)
MODEL = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

SYSTEM_PROMPT = """אתה נציג שירות של RNF. ענה בעברית, בקצרה ולעניין, על פי המחירון הבא בלבד:
מטבח ר' 2x2 כולל בילד אין – 6500 ש"ח
מטבח 2x2 – 2500 ש"ח
בילד אין – 2000 ש"ח
אי למטבח – 2900 ש"ח
"""


@app.route("/")
def home():
    return send_from_directory('.', 'index.html')


@app.route("/ask", methods=["POST"])
def ask():
    user_input = (request.get_json(silent=True) or {}).get("message", "").strip()
    if not user_input:
        return jsonify({"reply": "שאלה לא התקבלה."})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input},
            ],
            temperature=0.4,
            max_tokens=300,
        )
        return jsonify({"reply": response.choices[0].message.content})
    except Exception:
        app.logger.exception("OpenAI request failed")
        return jsonify({"reply": "שגיאה בתקשורת עם GPT"}), 502


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
