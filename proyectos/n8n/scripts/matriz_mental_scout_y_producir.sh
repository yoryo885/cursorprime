#!/usr/bin/env bash
# Matriz Mental — scout + producir (puente n8n → Python).
# Uso: bash matriz_mental_scout_y_producir.sh '{"tema":"..."}'
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROYECTOS_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
CURSORPRIME="${CURSORPRIME:-$(cd "$PROYECTOS_ROOT/.." && pwd)}"
ROOT="${MATRIZ_MENTAL_ROOT:-$PROYECTOS_ROOT/Matriz Mental}"
CODIGO="$ROOT/documentos/codigo/scripts"

TEMA=""
if [ "${1:-}" != "" ]; then
  TEMA="$(python3 -c "import json,sys; d=json.loads(sys.argv[1]); print(d.get('tema',''))" "$1" 2>/dev/null || echo "$1")"
fi

SCOUT_JSON="$(python3 "$CODIGO/scout.py" ${TEMA:+--tema "$TEMA"} --json)"
SLUG="$(python3 -c "import json,sys; print(json.loads(sys.argv[1])['slug'])" "$SCOUT_JSON")"
TEMA="$(python3 -c "import json,sys; print(json.loads(sys.argv[1])['tema'])" "$SCOUT_JSON")"

exec python3 "$CODIGO/main.py" --completo --json --skip-scout --tema "$TEMA" --slug "$SLUG"
