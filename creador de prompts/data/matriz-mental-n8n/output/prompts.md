# Prompts — Mostrar Matriz Mental de sistemas n8n

- **Tipo:** cursor
- **Proyecto:** n8n
- **Slug:** `matriz-mental-n8n`
- **Vista:** `n8n/matriz-mental/index.html`
- **Generado:** 2026-08-17

## Pedido

En n8n hay un sistema que se llama **matriz mental**. Mostrarlo.

## Qué hay realmente

No existe un workflow n8n cuyo `name` sea «Matriz Mental». Lo que sí existe es el **catálogo de sistemas** de cursorprime. La Matriz Mental es ese mapa: producto × etapa, con lienzo de nodos.

## Sistemas activos (mostrar estos)

| Eje | Sistema | Workflows |
|-----|---------|-----------|
| Captar | Embudo comercial HTML | formulario landing |
| Diagnosticar | Marketing Audit | disparar informe · interés en plan · seguimiento Wasap |
| Publicar | Presencia web locales | alta · web publicada · checklist Google · entrega |
| Atender | Bot WhatsApp pymes | mensaje · intención · FAQ · cita · handoff |
| Producir | Libros / KDP | nicho · resumen · listing |
| Producir | LinkedIn ghostwriter | brief · posts · pack |
| Producir | Creador de contenido | lote · imágenes · listo · video Telegram |
| Producir | Videos TikTok | guion · render · listo · publicar |
| Operar | Ops health | healthcheck |

Cola (no importar): ping, Wasap FAQ corto, audit genérico, contenido genérico, Cola Wasap, Vértice PDF/upsell.

## Prompt listo para copiar

```
Actúa como agente de cursorprime sobre el catálogo n8n.

## Objetivo
Mostrar la Matriz Mental: el mapa de sistemas n8n (producto × etapa) con lienzo de nodos. No inventar un workflow nuevo con ese nombre.

## Fuente de verdad
- Activos: n8n/sistemas/ (9 productos, 28 workflows)
- Cola: n8n/cola/ (no importar)
- Vista: n8n/matriz-mental/index.html + sistemas.json
- Índice: n8n/SISTEMAS.md

## Entrega
- Vista HTML navegable (matriz + canvas)
- Lista de workflows activos con archivo JSON
- Dejar claro que no hay login n8n: los flujos viven en git

## Restricciones
- Español
- No crear sistemas de la cola en n8n
- No inventar métricas ni APIs conectadas (Meta/Kling/Vercel siguen pendientes)
```
