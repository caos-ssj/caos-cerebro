---
tipo: apunte
clase: video
estado: resumido
tags: [tema/ia, tema/desarrollo]
dominio: conocimiento
resumen: "La frontera open-weight occidental se activa en la misma semana: Beam (Reflection, 501B/23B, Apache 2.0) y Mistral Large 4 (1,05T/~50B, multimodal, seguridad) más el vídeo Vidu Q4. Refuerza el carril local $0; no cambia el stack de hoy."
pilar: ia
aplicado_a: [stack-ia, contenido]
origen: "resumen sobre la transcripción (no conservada) + verificación web del 2026-10-09; ficha ligera desde 2026-10-13"
nivel_confianza: B
fecha: 2026-10-09
fecha_verificacion: 2026-10-09
publicado: 2026-10-09
duracion: 14:40
enlace: https://youtu.be/LiwO3ENCz5c
enlaces_alt:
  - https://reflection.ai/blog/introducing-beam
  - https://mistral.ai/news/mistral-large-4/
  - https://techcrunch.com/2026/10/05/reflection-debuts-beam-a-open-weight-ai-model-to-rival-chinese-models-at-lower-compute-cost/
  - https://www.prnewswire.com/news-releases/vidu-launches-q4-preview-making-flagship-ai-video-creation-accessible-to-everyone-<ID_NUMERICO>.html
---

# 2026-10-09 AI Revolution en Español — Beam, Mistral Large 4 y Vidu Q4

> **La frontera *open-weight* occidental se activa en la misma semana**: Beam (Reflection AI, EE. UU.) y Mistral Large 4 (Francia), más el vídeo Vidu Q4. Refuerza la tesis del carril local/$0 pero **no cambia ninguna decisión de hoy**. Vídeo de un agregador de noticias, **con segmento patrocinado** (Explain the Screen).
> **Apunte (ficha ligera):** sin transcripción conservada. Pasó de `Notas/` a `Apuntes/` el 2026-10-13 por decisión del usuario (Retroalimentación #22); el contenido y su verificación del 2026-10-09 no cambian.

## Qué trae
- **Beam** (Reflection AI): primer modelo abierto; MoE **501 B totales / 23 B activos**, solo texto, para código/razonamiento/agentes; **pesos Apache 2.0** este mes; RL sobre ~10 500 GB300; **3–4× menos cómputo** que rivales. ≈ GLM-5.2.
- **Mistral Large 4** "Le Chonk": **1,05 T / ~50 B activos**, multimodal, 1 M de contexto, 160+ idiomas; pesos abiertos a finales de octubre; **top-5 en ciberseguridad** (AA Cyber Index); ronda de 3 000 M €.
- **Vidu Q4** (ShengShu): vídeo con audio nativo, hasta 15 refs de imagen + 3 de voz, 2K/4K, desde ~$0,014/s.

## Verificado vs. exagerado
- ✅ **Confirmados** en prensa y en las notas de los propios laboratorios: Beam 501B-A23B / Apache 2.0 / 80,9 SWE-bench, Mistral Large 4 (1,05 T / 49-52 B, pesos a fin de mes) y Vidu Q4.
- ⚠️ Agregador **con sponsor** y cifras descuidadas: el precio de Mistral «$36/M entrada» es falso (~$1,36/M en preview) y el «$0,014/s» de Vidu solo cuadra en promo. Benchmarks **auto-reportados**.

## Pros para el proyecto
- **Valida el carril local ($0) y el pitch:** los modelos abiertos ya eran **56 % del tráfico del AI Gateway de Vercel** (agosto); la apuesta «integración + modelo local + dominio local» gana respaldo. → `stack-ia`.
- **Apache 2.0 en Beam = pesos comerciales:** el criterio de licencia que faltaba para el carril producto.
- **Eficiencia MoE:** la dirección (pocos parámetros activos) que encaja con la política ≤$0/RAM; los 501 B/1 T aún **no corren en el portátil**.
- **Ciberseguridad de Mistral 4:** útil para revisiones de seguridad de cliente (encaje con el ángulo QA).

## Lo que NO cambia hoy
- Nada del stack actual (Ollama llama3.2:3b / qwen3.5:4b / nomic-embed-text, WeKnora RAG, n8n) se toca: es información de rumbo, no una migración.
- Única acción: **probar Vidu Q4** para los Reels (¿mejora la consistencia a coste marginal?).

## Conexiones
