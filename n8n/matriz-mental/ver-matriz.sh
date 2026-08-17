#!/usr/bin/env bash
# Abre la Matriz Mental (mapa de sistemas n8n)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
PORT="${PORT:-8769}"

if command -v lsof >/dev/null; then
  lsof -ti:"${PORT}" | xargs kill -9 2>/dev/null || true
elif command -v fuser >/dev/null; then
  fuser -k "${PORT}/tcp" 2>/dev/null || true
fi

python3 -m http.server "$PORT" --directory "$ROOT" >/tmp/matriz-mental-server.log 2>&1 &
sleep 0.4
URL="http://127.0.0.1:${PORT}/"
echo "Matriz Mental → ${URL}"
if command -v open >/dev/null; then open "$URL"
elif command -v xdg-open >/dev/null; then xdg-open "$URL" >/dev/null 2>&1 || true
fi
