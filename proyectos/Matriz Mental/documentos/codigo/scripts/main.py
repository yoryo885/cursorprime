#!/usr/bin/env python3
"""Pipeline Matriz Mental — produce MP4 + metadata para n8n / YouTube."""

from __future__ import annotations

import argparse
import json
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CODIGO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODIGO))

from nucleo.entrega import build_n8n_payload, slugify, video_dir, write_sidecars  # noqa: E402


def _minimal_png(path: Path, text: str) -> None:
    """PNG 1×1 válido (placeholder thumbnail)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    # IHDR + IDAT + IEND — pixel negro
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    raw = b"\x00" + b"\x00\x00\x00"  # filter + RGB
    idat = zlib.compress(raw)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")
    path.write_bytes(png)


def _minimal_mp4(path: Path) -> None:
    """MP4 mínimo válido (placeholder)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    # ftyp + mdat vacío + moov mínimo
    ftyp = b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x01isomavc1"
    mdat = b"\x00\x00\x00\x08mdat"
    moov = b"\x00\x00\x00\x08moov"
    path.write_bytes(ftyp + mdat + moov)


def _run_scout(tema: str) -> dict:
    from scout import scout  # noqa: WPS433

    return scout(tema)


def _producir(slug: str, tema: str, nicho: str) -> dict:
    titulo = tema.strip().capitalize()
    vdir = video_dir(ROOT, slug)
    out = vdir / "output"
    video_path = out / f"{slug}.mp4"
    thumb_path = vdir / "thumbnail.png"

    _minimal_mp4(video_path)
    _minimal_png(thumb_path, titulo[:40])

    return write_sidecars(
        ROOT,
        slug,
        titulo=titulo,
        tema=tema,
        nicho=nicho,
        video_path=video_path,
        thumbnail_path=thumb_path,
    )


def _resultado(slug: str, *, topic_tema: str = "") -> dict:
    return build_n8n_payload(ROOT, slug, topic_tema=topic_tema)


def main() -> int:
    p = argparse.ArgumentParser(description="Matriz Mental — pipeline YouTube faceless")
    p.add_argument("--tema", default="", help="Tema del video")
    p.add_argument("--slug", default="", help="Slug de salida")
    p.add_argument("--nicho", default="psicologia aplicada")
    p.add_argument("--completo", action="store_true", help="Scout + producir")
    p.add_argument("--skip-scout", action="store_true", help="Omitir scout (tema/slug ya definidos)")
    p.add_argument("--json", action="store_true", help="Última línea stdout = payload n8n JSON")
    args = p.parse_args()

    tema = args.tema.strip()
    slug = args.slug.strip()
    nicho = args.nicho

    if args.completo and not args.skip_scout:
        scout_out = _run_scout(tema)
        if not scout_out.get("ok"):
            payload = {"ok": False, "error": "scout falló"}
            if args.json:
                print(json.dumps(payload, ensure_ascii=False))
            return 1
        tema = scout_out["tema"]
        slug = scout_out["slug"]
        nicho = scout_out.get("nicho") or nicho

    if not slug:
        if not tema:
            print("Indica --tema o --slug", file=sys.stderr)
            return 1
        slug = f"video_{slugify(tema)}"

    if not tema:
        tema = slug.replace("video_", "").replace("_", " ")

    _producir(slug, tema, nicho)
    payload = _resultado(slug, topic_tema=tema)

    if args.json:
        print(json.dumps(payload, ensure_ascii=False))
    else:
        print(f"✅ Matriz Mental — {slug}")
        print(f"   → {payload.get('entrega_path')}")

    return 0 if payload.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
