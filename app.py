"""צ'אט האתר של RNF. השאלות עוברות לסוכן הרמס, כך שהאתר, הוואטסאפ
ואפליקציית הטלפון עובדים כולם מול אותו סוכן עם אותו מחירון וזיכרון."""
import os
import uuid

import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)

# כתובת שרת ה-API של הרמס ומפתח הגישה (API_SERVER_KEY מ-~/.hermes/.env)
HERMES_URL = os.environ.get("HERMES_URL", "http://127.0.0.1:8642").rstrip("/")
HERMES_KEY = os.environ.get("HERMES_API_KEY", "")
HERMES_MODEL = os.environ.get("HERMES_MODEL", "hermes-agent")


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/health")
def health():
    return jsonify({"ok": True, "hermes": HERMES_URL})


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    user_input = (data.get("message") or "").strip()
    if not user_input:
        return jsonify({"reply": "שאלה לא התקבלה."})

    # מזהה שיחה כדי שהרמס יזכור את ההקשר של אותו מבקר
    session_id = data.get("session_id") or str(uuid.uuid4())
    headers = {
        "Authorization": f"Bearer {HERMES_KEY}",
        "Content-Type": "application/json",
        "X-Hermes-Session-Id": f"web-{session_id}",
    }
    payload = {
        "model": HERMES_MODEL,
        "messages": [
            {"role": "user", "content": f"[פנייה מהצ'אט באתר] {user_input}"}
        ],
    }
    try:
        r = requests.post(f"{HERMES_URL}/v1/chat/completions",
                          json=payload, headers=headers, timeout=120)
        r.raise_for_status()
        reply = r.json()["choices"][0]["message"]["content"]
        return jsonify({"reply": reply, "session_id": session_id})
    except Exception as e:  # noqa: BLE001
        app.logger.error("Hermes error: %s", e)
        return jsonify({"reply": "מצטערים, יש תקלה זמנית. נסו שוב בעוד רגע.",
                        "session_id": session_id}), 502


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
