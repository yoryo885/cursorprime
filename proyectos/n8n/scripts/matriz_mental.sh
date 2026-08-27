#!/usr/bin/env bash
# Matriz Mental — produce un video (Python) y devuelve stdout para n8n.
# Uso: bash matriz_mental.sh '{"tema":"ansiedad anticipatoria"}'
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROYECTOS_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
CURSORPRIME="${CURSORPRIME:-$(cd "$PROYECTOS_ROOT/.." && pwd)}"
ROOT="${MATRIZ_MENTAL_ROOT:-$PROYECTOS_ROOT/Matriz Mental}"
CODIGO="$ROOT/documentos/codigo/scripts"

TEMA=""
SLUG=""
Nicho="${Nicho:-psicologia aplicada}"

if [ "${1:-}" = "" ]; then
  echo "Uso: $0 '{\"tema\":\"...\"}'  |  $0 --tema '...' [--slug slug]" >&2
  exit 1
fi

if [ "${1:-}" = "--tema" ]; then
  TEMA="${2:-}"
  SLUG="${4:-}"
  shift 4 2>/dev/null || true
else
  TEMA="$(python3 -c "import json,sys; d=json.loads(sys.argv[1]); print(d.get('tema',''))" "$1")"
  SLUG="$(python3 -c "import json,sys; d=json.loads(sys.argv[1]); print(d.get('slug',''))" "$1")"
fi

ARGS=(--completo --json --skip-scout)
[ -n "$TEMA" ] && ARGS+=(--tema "$TEMA")
[ -n "$SLUG" ] && ARGS+=(--slug "$SLUG")
ARGS+=(--nicho "$Nicho")

exec python3 "$CODIGO/main.py" "${ARGS[@]}"
