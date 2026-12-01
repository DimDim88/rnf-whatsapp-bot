# הרמס + RNF: חיבור לטלפון

```
 אפליקציית הרמס בטלפון ─┐
 לקוחות בוואטסאפ ───────┼──► סוכן הרמס (מחשב/שרת 24/7) ◄── צ'אט האתר (app.py)
                        └── אותו מחירון (SOUL.md), אותו זיכרון
```

## התקנה (על המחשב או השרת שיריץ את הרמס)
```bash
git clone https://github.com/DimDim88/rnf-whatsapp-bot.git
cd rnf-whatsapp-bot
./hermes/setup.sh
```
אחר כך:
1. בקובץ `~/.hermes/.env` מכניסים מפתח מודל (`OPENROUTER_API_KEY` או `OPENAI_API_KEY`).
2. `hermes whatsapp`: סורקים את ה-QR בוואטסאפ (הגדרות > מכשירים מקושרים). מומלץ מספר נפרד לבוט.
3. `hermes gateway install`: הרמס רץ ברקע ונדלק לבד אחרי הפעלה מחדש.

## חיבור אפליקציית הטלפון
באפליקציה (Hermex באייפון / Hermes Mobile באנדרואיד) מזינים:
- **כתובת:** `http://<IP של המחשב>:8642` (באותה רשת Wi-Fi)
- **מפתח:** הערך של `API_SERVER_KEY` מתוך `~/.hermes/.env`

מחוץ לבית: עדיף Tailscale (חינמי) מאשר לפתוח פורט בראוטר.

## צ'אט האתר
`app.py` שולח את השאלות להרמס. משתני סביבה:
- `HERMES_URL`: למשל `http://127.0.0.1:8642`
- `HERMES_API_KEY`: אותו `API_SERVER_KEY`

```bash
pip install -r requirements.txt
HERMES_API_KEY=... python app.py
```

## עדכון מחירון
עורכים את `hermes/SOUL.md`, מריצים שוב `./hermes/setup.sh`, ואז `hermes gateway restart`.
