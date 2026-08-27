# Matriz Mental — YouTube faceless (n8n + Python)

Canal de **psicología aplicada**. n8n orquesta; Python produce el MP4 y la metadata.

> **No confundir** con `n8n/matriz-mental/` en la raíz del repo — eso es un catálogo visual de sistemas n8n del intento anterior. Este flujo vive en `proyectos/Matriz Mental/` + `proyectos/n8n/`.

## Flujo

```
TopicAgent → scout + pipeline Python → metadata en disco
  → Telegram QC (título, hook, tags, paths)
  → upload YouTube BORRADOR (private/unlisted)
  → Google Sheets (estado borrador_yt + url_borrador)
  → Telegram link borrador
  → webhook approve → update privacyStatus=public
  → Sheets url_publico
```

**Constitución:** n8n solo orquesta; Python produce el MP4.

## Archivos clave

| Ruta | Rol |
|------|-----|
| `proyectos/Matriz Mental/documentos/codigo/scripts/main.py` | Pipeline `--completo --json` |
| `proyectos/Matriz Mental/documentos/codigo/scripts/scout.py` | Scout de temas |
| `proyectos/Matriz Mental/documentos/codigo/nucleo/entrega.py` | `build_n8n_payload()` |
| `proyectos/n8n/scripts/matriz_mental_scout_y_producir.sh` | Puente n8n → Python |
| `proyectos/n8n/workflows/Matriz Mental.json` | Workflow importable |

## Salidas del pipeline (por slug)

```
proyectos/Matriz Mental/documentos/videos/{slug}/
  captions.json      # título, descripción, tags, categoría YT
  hooks.json         # gancho principal + alternativas
  thumbnail.json     # ruta PNG
  guion.json         # escenas
  output/entrega.json
  output/{slug}.mp4
  thumbnail.png
```

## Probar en local (sin n8n)

```bash
# Scout + producir + JSON n8n (última línea stdout)
bash proyectos/n8n/scripts/matriz_mental_scout_y_producir.sh '{"tema":"ansiedad anticipatoria"}'

# Solo producir (tema conocido)
bash proyectos/n8n/scripts/matriz_mental.sh '{"tema":"procrastinación emocional"}'

# Directo Python
python3 "proyectos/Matriz Mental/documentos/codigo/scripts/main.py" \
  --completo --json --tema "límites sanos"
```

Verificar payload:

```bash
bash proyectos/n8n/scripts/matriz_mental_scout_y_producir.sh '{"tema":"test"}' | tail -1 | python3 -m json.tool
```

Debe incluir: `ok`, `entrega`, `captions`, `hooks`, `youtube`, `video_path`, `entrega_path`.

## Configurar en n8n UI (manual)

1. Importar `proyectos/n8n/workflows/Matriz Mental.json`
2. Credenciales placeholder `CONFIGURE_*`:
   - **YouTube OAuth2** — canal Matriz Mental
   - **Telegram** — bot + chat_id para QC
   - **Google Sheets** — hoja `Matriz Mental`
3. Copiar `.env.example` → `.env` y completar:
   - `MATRIZ_MENTAL_ROOT` (opcional; default `proyectos/Matriz Mental`)
   - `YOUTUBE_PRIVACY=unlisted` (recomendado)
   - `TELEGRAM_*`, `GOOGLE_SHEETS_ID`, `N8N_WEBHOOK_URL`

## Modos `YOUTUBE_PRIVACY`

| Valor | Uso |
|-------|-----|
| `private` | Solo tú — primeras pruebas |
| `unlisted` | Con link — **default recomendado** |
| `public` | **Nunca** en upload inicial; solo nodo **Publicar YouTube** post-QC |

## Columnas Google Sheets sugeridas

| Columna | Ejemplo |
|---------|---------|
| `slug` | `video_ansiedad_anticipatoria` |
| `titulo_yt` | Ansiedad anticipatoria |
| `tags` | psicologia, salud mental, … |
| `categoria` | 27 |
| `hook` | ¿Sabías que…? |
| `estado` | `borrador_yt` / `publicado` / `rechazado` |
| `url_borrador` | https://youtu.be/… |
| `url_publico` | https://youtu.be/… |
| `entrega_path` | …/output/entrega.json |

## Checklist de aceptación

- [ ] `matriz_mental_scout_y_producir.sh` llama `documentos/codigo/scripts/main.py --completo --json`
- [ ] `main.py --json` devuelve payload con `entrega` + `captions` + `hooks`
- [ ] Workflow carga metadata completa desde disco (`Cargar metadata pipeline`)
- [ ] Upload inicial es `unlisted`/`private`, **no** `public`
- [ ] Post-QC approve → nodo **Publicar YouTube** (`privacyStatus: public`)
- [ ] Cero archivos nuevos en `n8n/matriz-mental/`
