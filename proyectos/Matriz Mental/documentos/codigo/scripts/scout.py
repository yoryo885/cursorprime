#!/usr/bin/env python3
"""Scout de temas — Matriz Mental (psicología aplicada / YouTube faceless)."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from nucleo.entrega import slugify  # noqa: E402

DEFAULT_TEMAS = [
    "ansiedad anticipatoria",
    "procrastinación emocional",
    "límites sanos en pareja",
    "autoestima y comparación social",
]


def scout(tema: str = "", limit: int = 3) -> dict:
    candidatos = [tema] if tema else DEFAULT_TEMAS[:limit]
    elegido = candidatos[0]
    slug = f"video_{slugify(elegido)}"
    return {
        "ok": True,
        "tema": elegido,
        "slug": slug,
        "nicho": "psicologia aplicada",
        "candidatos": candidatos,
        "scout_en": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Scout Matriz Mental")
    p.add_argument("--tema", default="", help="Tema sugerido (opcional)")
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    result = scout(args.tema, args.limit)
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(f"Scout → {result['tema']} ({result['slug']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
