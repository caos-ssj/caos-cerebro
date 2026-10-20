---
tipo: indice
estado: activo
tags: [indice, fichas, tecnicas, automatizacion]
dominio: automatizacion
resumen: "Saber técnico operativo del perfil Automatizador de IA (n8n, MCP, APIs, herramientas). Separado de `Conocimiento/` (contenido consumido) por su naturaleza: aquí se documenta *cómo funciona y en qué…"
fecha: 2026-09-25
---

# Índice de Fichas Técnicas

> Saber técnico operativo del perfil **Automatizador de IA** (n8n, MCP, APIs, herramientas).
> Separado de `Conocimiento/` (contenido consumido) por su naturaleza: aquí se documenta *cómo
> funciona y en qué estado real está* lo que desplegamos; en `Conocimiento/` se indexa lo que
> aprendemos de fuentes externas. Regla «real siempre»: solo estado verificado en esta máquina.

## Fichas

- **[[conocimiento/Fichas/n8n|n8n]]** — flujos de automatización (2.8.4 self-host, puerto 5678, workflow Lead-Capture v1). `aplicado_a: stack-ia`.
- **[[conocimiento/Fichas/MCP|MCP]]** — Model Context Protocol (obsidian + telegram conectados; trading pendiente). `aplicado_a: stack-ia`.
- **[[conocimiento/Fichas/WeKnora|WeKnora]]** — plataforma RAG + agentes (v0.8.2 docker local, Ollama $0, MCP conectado a opencode con 31 tools · ★ 2026-09-29). `aplicado_a: agencia-ia`.
- **[[conocimiento/Fichas/EasyEffects - Ecualizador Libre|EasyEffects]]** — ecualizador de audio (Linux). ⚠️ **Herramienta personal**, no del perfil IA: candidata a moverse al área personal si el usuario lo decide.
- **[[conocimiento/Fichas/Stack Gratis - Contenido con IA (Video-Reels)|Stack Gratis - Contenido con IA (Vídeo/Reels)]]** — Piper TTS, CapCut, tiers gratis de imagen, ffmpeg; research 2026-09-27, nada instalado aún. `aplicado_a: agencia-ia` (marketing de contenido, no cliente).
- **[[conocimiento/Fichas/JavaScript para n8n|JavaScript para n8n]]** — gap P1 de flujo con nodos JS; documentación y 1 workflow real completado. `aplicado_a: stack-ia`.
- **[[conocimiento/Fichas/Agentes - System Prompts|Agentes - System Prompts]]** — plantillas base de system prompt para agentes de rol (código, redactor, QA) en WeKnora/Herdr. `aplicado_a: stack-ia`.
- **[[conocimiento/Fichas/Skills de Agentes - Inventario|Skills de Agentes - Inventario]]** — las skills que ven Claude y opencode, su uso medido, las 7 propias de CAOS y las pruebas de disparo (2026-10-13). `aplicado_a: stack-ia`.
- **[[conocimiento/Fichas/e2e - Testing agentico web|e2e]]** — testing E2E agéntico web (tester-army, TS): evaluado 2026-10-12 contra clinica-panel local (login + triaje verde, replay 18.2k→2.4k tokens); Ollama local no sirve como driver. `aplicado_a: stack-ia`.

## Crea una ficha nueva
Usar la plantilla genérica de tipo `ficha` (frontmatter `tipo: ficha`, `dominio: automatizacion` o
`qa`, y tag `tema/*`). Añade aquí la entrada con un enlace `...`.

## Notas relacionadas