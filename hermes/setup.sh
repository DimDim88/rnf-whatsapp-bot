#!/usr/bin/env bash
# התקנה והגדרה של הרמס עבור RNF. להריץ על המחשב/שרת שיריץ את הסוכן 24/7.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
HH="${HERMES_HOME:-$HOME/.hermes}"

if ! command -v hermes >/dev/null 2>&1; then
  echo ">> מתקין את Hermes Agent..."
  curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
  export PATH="$HOME/.local/bin:$PATH"
fi

mkdir -p "$HH"
if [ -f "$HH/SOUL.md" ]; then cp "$HH/SOUL.md" "$HH/SOUL.md.bak"; fi
cp "$HERE/SOUL.md" "$HH/SOUL.md"
echo ">> האישיות של הרמס (SOUL.md) הותקנה ב-$HH"

if [ ! -f "$HH/.env" ]; then
  cp "$HERE/env.example" "$HH/.env"
  KEY="$(openssl rand -hex 32)"
  sed -i.bak "s/^API_SERVER_KEY=$/API_SERVER_KEY=$KEY/" "$HH/.env" && rm -f "$HH/.env.bak"
  chmod 600 "$HH/.env"
  echo ">> נוצר $HH/.env עם מפתח API חדש. הוסף בו את מפתח המודל (OPENROUTER_API_KEY)."
fi

cat <<EOF

השלבים הבאים:
  1. ערוך את $HH/.env והכנס מפתח מודל.
  2. hermes whatsapp            # סרוק QR: וואטסאפ > הגדרות > מכשירים מקושרים
  3. hermes gateway install     # מריץ את הרמס כשירות קבוע ברקע
  4. באפליקציית הטלפון של הרמס:
       כתובת:  http://<כתובת-IP-של-המחשב>:8642
       מפתח:   הערך של API_SERVER_KEY בקובץ $HH/.env
EOF
