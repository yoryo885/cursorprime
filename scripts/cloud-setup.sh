#!/usr/bin/env bash
# cursorprime — Cloud Agent / dev environment bootstrap.
#
# Idempotent setup for the whole workspace:
#   - creates a shared Python virtualenv at .venv
#   - installs every project's requirements.txt into it
#   - installs Playwright + Chromium (used by project_lens / libros a entender)
#   - seeds missing .env files (mock mode) from each project's .env.example
#   - generates the "centro de control prime" panel so it is ready to serve
#
# Safe to re-run. Run from the repository root:  bash scripts/cloud-setup.sh
set -euo pipefail

cd "$(dirname "$0")/.."
ROOT="$(pwd)"
echo "cursorprime setup — root: $ROOT"

# 1) Ensure venv tooling is available (Cursor default image is Ubuntu).
if ! python3 -c "import ensurepip" >/dev/null 2>&1; then
  echo "Installing python3-venv ..."
  sudo apt-get update -qq
  sudo apt-get install -y python3-venv
fi

# 2) Create / refresh the shared virtualenv.
python3 -m venv .venv
.venv/bin/pip install --upgrade pip

# 3) Install dependencies from every project's requirements.txt.
while IFS= read -r req; do
  echo "==> pip install -r $req"
  .venv/bin/pip install -r "$req"
done < <(find . -path ./.venv -prune -o -name requirements.txt -print)

# 4) Playwright browser (best-effort; live web modes need it, mock modes do not).
.venv/bin/pip install playwright
.venv/bin/playwright install --with-deps chromium || echo "playwright chromium install skipped (network/egress restricted)"

# 5) Seed .env files (mock mode) from examples where missing.
while IFS= read -r ex; do
  dir="$(dirname "$ex")"
  if [ ! -f "$dir/.env" ]; then
    cp "$ex" "$dir/.env"
    echo "Created $dir/.env (mock mode)"
  fi
done < <(find . -path ./.venv -prune -o -name ".env.example" -print)

# 6) Generate the control panel so it is ready to serve on boot.
( cd "centro de control prime" && "$ROOT/.venv/bin/python" panel_main.py refresh )

echo "cursorprime environment ready. Activate with: source .venv/bin/activate"
