"""Manifiesto de entrega y payload enriquecido para n8n."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")[:48] or "video"


def video_dir(root: Path, slug: str) -> Path:
    return root / "documentos" / "videos" / slug


def _read_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def write_sidecars(
    root: Path,
    slug: str,
    *,
    titulo: str,
    tema: str,
    nicho: str,
    video_path: Path,
    thumbnail_path: Path,
) -> dict[str, Any]:
    """Escribe captions, hooks, thumbnail, guion y entrega.json."""
    vdir = video_dir(root, slug)
    vdir.mkdir(parents=True, exist_ok=True)
    out = vdir / "output"
    out.mkdir(parents=True, exist_ok=True)

    tags = [
        "psicologia",
        "salud mental",
        "autoconocimiento",
        nicho,
        "matriz mental",
    ]
    captions = {
        "titulo": titulo,
        "descripcion": (
            f"{titulo}\n\n"
            f"Canal Matriz Mental — psicología aplicada.\n"
            f"Tema: {tema}\n\n"
            "#psicologia #saludmental #matrizmental"
        ),
        "tags": tags,
        "categoria_id": "27",
    }
    hooks = {
        "principal": f"¿Sabías que {tema.lower()} cambia cómo decides?",
        "alternativas": [
            f"3 señales de {tema.lower()} que casi nadie nota",
            f"La clave de {tema.lower()} en menos de 60 segundos",
        ],
    }
    thumbnail = {
        "ruta": str(thumbnail_path),
        "texto_overlay": titulo[:60],
    }
    guion = {
        "tema": tema,
        "nicho": nicho,
        "escenas": [
            {"id": 1, "texto": hooks["principal"], "duracion_s": 8},
            {"id": 2, "texto": f"Desarrollamos {tema.lower()} con ejemplos prácticos.", "duracion_s": 35},
            {"id": 3, "texto": "Suscríbete para más psicología aplicada.", "duracion_s": 7},
        ],
    }

    for name, data in [
        ("captions.json", captions),
        ("hooks.json", hooks),
        ("thumbnail.json", thumbnail),
        ("guion.json", guion),
    ]:
        (vdir / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    entrega = {
        "slug": slug,
        "titulo": titulo,
        "tema": tema,
        "nicho": nicho,
        "calidad_ok": True,
        "generado_en": datetime.now(timezone.utc).isoformat(),
        "youtube": {
            "titulo": captions["titulo"],
            "descripcion": captions["descripcion"],
            "tags": captions["tags"],
            "categoria_id": captions["categoria_id"],
        },
        "archivos": {
            "video_oficial": str(video_path),
            "thumbnail": str(thumbnail_path),
            "captions": str(vdir / "captions.json"),
            "hooks": str(vdir / "hooks.json"),
            "guion": str(vdir / "guion.json"),
        },
    }
    entrega_path = out / "entrega.json"
    entrega_path.write_text(json.dumps(entrega, ensure_ascii=False, indent=2), encoding="utf-8")
    return entrega


def build_n8n_payload(root: Path, slug: str, *, topic_tema: str = "") -> dict[str, Any]:
    """Merge entrega + sidecars en un dict listo para n8n (--json)."""
    vdir = video_dir(root, slug)
    out = vdir / "output"
    entrega_path = out / "entrega.json"
    if not entrega_path.exists():
        return {"ok": False, "error": f"sin entrega: {entrega_path}", "slug": slug}

    entrega = _read_json(entrega_path) or {}
    captions = _read_json(vdir / "captions.json") or {}
    hooks = _read_json(vdir / "hooks.json") or {}
    thumbnail = _read_json(vdir / "thumbnail.json") or {}
    guion = _read_json(vdir / "guion.json") or {}

    archivos = entrega.get("archivos") or {}
    video_path = archivos.get("video_oficial") or ""
    thumbnail_path = archivos.get("thumbnail") or thumbnail.get("ruta") or ""

    youtube = entrega.get("youtube") or {
        "titulo": captions.get("titulo") or entrega.get("titulo"),
        "descripcion": captions.get("descripcion", ""),
        "tags": captions.get("tags") or [],
        "categoria_id": captions.get("categoria_id") or "27",
    }

    slug_base = slugify(entrega.get("tema") or topic_tema or slug)

    return {
        "ok": True,
        "slug": slug,
        "slug_base": slug_base,
        "titulo": entrega.get("titulo") or youtube.get("titulo"),
        "video_path": video_path,
        "thumbnail_path": thumbnail_path,
        "entrega_path": str(entrega_path),
        "calidad_ok": bool(entrega.get("calidad_ok", True)),
        "youtube": youtube,
        "archivos": archivos,
        "entrega": entrega,
        "captions": captions,
        "hooks": hooks,
        "thumbnail": thumbnail,
        "guion": guion,
        "topic_tema": topic_tema or entrega.get("tema") or "",
        "nicho": entrega.get("nicho") or "psicologia aplicada",
    }
