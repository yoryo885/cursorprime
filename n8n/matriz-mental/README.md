# Matriz Mental — vista de sistemas n8n

Mapa visual de **todos** los sistemas n8n de cursorprime.

No hay un workflow cuyo nombre sea «Matriz Mental». Esta carpeta es esa matriz: producto × etapa, con el lienzo de nodos de cada flujo.

## Abrir

```bash
cd n8n/matriz-mental
python3 -m http.server 8769
```

Luego: [http://127.0.0.1:8769/](http://127.0.0.1:8769/)

## Qué muestra

| Capa | Fuente |
|------|--------|
| Sistemas activos | `n8n/sistemas/` (9 productos, 28 workflows) |
| Cola (no importar) | `n8n/cola/` |
| Datos de nodos | `sistemas.json` (generado desde los JSON de n8n) |

Ejes de la matriz: **Captar · Diagnosticar · Atender · Publicar · Producir · Operar**.  
Etapas de cada flujo: **Entrada · Procesar · Entregar · Avisar · Operar**.

## Importar en n8n

Los JSON reales siguen en `n8n/sistemas/{id}/workflows/`. En n8n: **Import from File** → Activate.
