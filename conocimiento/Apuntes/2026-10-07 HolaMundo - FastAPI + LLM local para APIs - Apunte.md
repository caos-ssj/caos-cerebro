---
tipo: apunte
clase: video
estado: resumido
tags: [tema/ia, tema/desarrollo]
dominio: conocimiento
resumen: "Patrón para exponer el cerebro como API: FastAPI + validación Pydantic + routers + cliente httpx async contra un LLM local en /v1/chat/completions. El método encaja; el modelo de 27 B del demo no."
pilar: ia
aplicado_a: [stack-ia, n8n]
origen: "resumen sobre la transcripción (no conservada) + verificación web del 2026-10-09; ficha ligera desde 2026-10-13"
nivel_confianza: B
fecha: 2026-10-09
fecha_verificacion: 2026-10-09
publicado: 2026-10-07
duracion: 52:15
enlace: https://youtu.be/WrnFtgGLO38
enlaces_alt: []
---

# 2026-10-07 HolaMundo — FastAPI + LLM local para APIs

> **Patrón reutilizable: montar una API en FastAPI (Pydantic + routers) que hable con un modelo local por `/v1/chat/completions`.** Sirve para exponer el cerebro (RAG, clasificadores, asistentes) como servicio que consumen apps y workflows. Contenido **patrocinado** (Academia Hola Mundo).
> **Apunte (ficha ligera):** sin transcripción conservada. Pasó de `Notas/` a `Apuntes/` el 2026-10-13 por decisión del usuario (Retroalimentación #22); el contenido y su verificación del 2026-10-09 no cambian.

## Qué nos importa (el método)
- **FastAPI**: endpoints con decoradores (`@app.get` / `@app.post`) y **Swagger en `/docs`** — probar sin Postman.
- **Validación con Pydantic** (`BaseModel` + `Field(gt=0, min_length=…)`): responde **422** diciendo campo y motivo. Aplicable a payloads de leads/formularios.
- **Routers** por dominio (`routers/…`, `storage.py`) para que `main.py` solo declare la app y registre routers.
- **LLM local**: `POST /llm/ask` `async def` + `httpx.AsyncClient` → `POST :8080/v1/chat/completions` con `{model, messages:[{role:"user", content:prompt}]}`; lee `choices[0].message.content`. No bloquea el servidor.

## Encaje en el proyecto
- Es el **mismo formato que ya usamos**: Ollama (`:11434/api/chat`) y freellmapi (`:3001/v1/chat/completions`). FastAPI sería la capa que hoy se pega a mano en n8n.
- **WeKnora ya corre con FastAPI** (su `mcp-server` / `docreader`): no es tecnología nueva en casa.

## Lo que NO aplica
- El tutorial es de iniciación (CRUD en memoria, sin BD, auth, tests ni docker; él mismo los deja pendientes): sirve el **patrón**, no su estructura.
- El demo usa un Qwen de 27 B en llama.cpp; no cabe en la política ≤$0 / RAM del portátil (usamos llama3.2:3b / qwen3.5:4b).

## Conexiones
