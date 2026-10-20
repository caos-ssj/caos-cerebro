---
tipo: conocimiento
clase: video
estado: resumido
tags: [tema/ia, tema/desarrollo, tema/automatizacion]
dominio: conocimiento
resumen: "El tutorial de Claude más completo y directamente aplicable de todo el lote indexado hoy: recorre en 20:51 minutos, con un único negocio ficticio de hilo conductor (un estudio de fotografía), las 8…"
pilar: ia
aplicado_a: stack-ia
fecha_verificacion: 2026-09-27
fecha: 2026-09-27
publicado: 2026-09-27
duracion: 20:51
podcast: "Migue Baena IA (YouTube)"
fuente: "[[conocimiento/Fuentes/Migue Baena|Migue Baena]]"
origen: "extraído por el asistente de la transcripción ASR de YouTube (pista `es`, 614 fragmentos) + metadatos yt-dlp + verificación web de las funciones de Claude citadas (2026-09-27)"
nivel_confianza: A
enlace: https://www.youtube.com/watch?v=u5-J3z0TUg0
enlaces_alt:
  - https://claude.com/connectors/google-calendar
  - https://www.hostinger.com/connector
  - https://fireflies.ai/blog/fireflies-claude
  - https://techcrunch.com/2026/09/16/anthropic-merges-claude-chat-and-cowork-in-one-interface/
---

# 2026-09-27 Migue Baena — Cómo usar Claude mejor que el 99% de la gente

> **El tutorial de Claude más completo y directamente aplicable de todo el lote indexado hoy: recorre en 20:51 minutos, con un único negocio ficticio de hilo conductor (un estudio de fotografía), las 8 capas reales del producto — importar memoria, planes, modelos/esfuerzo, prompting con dos hábitos, conectores, Proyectos, Skills, Cowork (delegación agéntica con subagentes y tareas programadas) y Claude Code (modo plan) —, terminando con la construcción real de una pequeña app de gestión de clientes sin escribir código.** Cada función descrita se verificó independientemente y **existe tal cual se describe**; el único matiz temporal es que **Cowork se está fusionando con el chat normal desde el 16-09-2026** ("las próximas semanas" para Pro/Max), así que puede que el vídeo describa una interfaz que cambia de nombre poco después de su publicación (27-09-2026, 11 días después del anuncio).

## Contexto del contenido
- **Vídeo:** canal **Migue Baena IA** (@MigueBaenaIA), publicado **2026-09-27** (el mismo día de esta sesión), duración **20:51**, **5.863 visualizaciones / 194 likes / 11 comentarios** (snapshot yt-dlp 2026-09-27, pocas horas después de publicado). Categoría "Science & Technology". **12 capítulos oficiales** en la descripción (ver Transcripción).
- **El autor ya es Fuente en la bóveda**: indexado previamente por el vídeo del método MIT/NotebookLM ([[conocimiento/Notas/2026-07-02 Migue Baena - El método MIT para aprender cualquier tema en 90 minutos con NotebookLM|nota]]). Este es su **2.º vídeo indexado**.
- **Sin subtítulos manuales** → transcripción ASR (pista `es`). ⚠️ El motor confunde "Claude"→"Cloud"/"clock", "Sonnet"→"Sonic", "Cowork"→"Cork", "Higgsfield"→"Hicksfield/Hixfield", "subagentes"→"subentes".
- **Contenido patrocinado (06:58 → 08:57, ~2 min):** bloque de **Hostinger Connector** con código de descuento (transcrito "conector Maena"/"Baena 10", probablemente `CONNECTORBAENA10`) — mismo patrón de sponsor que ya aparece en otros vídeos de este canal y del canal Fazt/Adrián Sáenz ya indexados en la bóveda (Hostinger es sponsor recurrente del nicho de divulgación de IA en español).

## Las 8 capas del producto, verificadas
1. **Importar memoria desde ChatGPT/Gemini** (00:35) — función real de Configuración → Memoria de Claude: se genera un prompt para extraer un resumen del contexto acumulado en otra IA y pegarlo de vuelta. No traslada conversaciones completas, solo resúmenes.
2. **Planes (Free/Pro/Max)** (01:39) — descripción correcta y prudente: no da cifras de precio "porque pueden cambiar" (buena práctica, a diferencia de otros vídeos del lote que sí citan precios exactos que luego quedan desactualizados).
3. **Modelos y esfuerzo** (02:31) — Haiku (rápido/tareas simples), Sonnet (uso diario), Opus (tareas complejas multi-paso), Fable (mayor consumo, casos difíciles) + niveles de esfuerzo (medio/alto/extra alto). Consistente con la nomenclatura pública real de los modelos Claude.
4. **Prompting con 2 hábitos** (05:06) — dar contexto (no redactar perfecto, adjuntar lo que haga falta) y no aceptar la primera respuesta (tratarla como borrador, pedir que detecte sus propios puntos débiles). Método simple, sin fórmulas mágicas, coherente con buenas prácticas documentadas de prompting.
5. **Conectores** (08:57) — ✅ Verificado: Gmail/Calendar/Drive vía Google Workspace (integrado desde 24-02-2026, conector de Calendar desde marzo 2026); **Fireflies** confirmado como conector MCP oficial real (transcripciones y action items de reuniones, disponible para Claude Pro/Max/Team/Enterprise); **Higgsfield** como conector personalizado vía su propio servidor MCP para generación de imágenes (Claude no genera imágenes nativamente, a diferencia de ChatGPT/Gemini — dato correcto y bien explicado).
6. **Proyectos** (11:01) — espacios con memoria, instrucciones y archivos propios y separados entre sí; descripción exacta de la función real.
7. **Habilidades / Skills** (13:14) — crear una skill a partir de una conversación ya afinada ("convierte este proceso en una habilidad llamada X"), que además puede usar conectores (guardar resultados en Drive). Requiere activar "ejecución de código y creación de archivos" en Configuración → Capacidades — detalle preciso y útil que otros vídeos del lote omiten.
8. **Cowork** (15:39) y **Claude Code** (18:26) — Cowork como delegación agéntica completa (objetivo + acceso a información + qué debe entregar), con reparto en **subagentes** en paralelo y **tareas programadas** recurrentes; Claude Code con **modo plan** (revisar el plan antes de tocar código) para construir una app real (panel de gestión de clientes) guardando datos en el navegador. ⚠️ **Matiz temporal importante**: Anthropic anunció el 16-09-2026 la fusión de Cowork con el chat normal ("Claude pasa de 3 a 2 modos: Chat y Code"), con despliegue gradual "en las próximas semanas" para Pro/Max — el vídeo, publicado 11 días después, probablemente ya convive con ese cambio o lo describe justo antes de que desaparezca como sección separada. La mecánica que describe (delegar un objetivo completo con subagentes) sigue siendo válida; el nombre "Cowork" como pestaña propia puede no durar.

## ⚠️ Sección patrocinada / intencionalidad (verificado 2026-09-27)
- **Sponsor confirmado: Hostinger Connector** (06:58–08:57). Verificado como producto real: integración oficial de un clic vía OAuth (sin tokens ni configuración manual) disponible para Claude Code, Cursor, JetBrains, Devin Desktop y Codex, que expone Websites/VPS/Dominios/Email Marketing/Ecommerce como herramientas. El precio citado (plan Unlimited desde 3,79 €/mes con 48 meses prepago) es plausible para el modelo de precios de Hostinger (descuentos mayores a más meses contratados) pero no se verificó la cifra exacta de forma independiente — tratar como cifra de snapshot del autor.
- **Sin overclaims detectados**: a diferencia de otros vídeos del lote (Eric Alanis, Jauregui ya indexado), este vídeo no promete ingresos ni resultados de negocio — es un tutorial de producto puro, con un negocio ficticio como hilo conductor pedagógico, no un caso real de facturación.

## Estrategias y acciones aplicables
- [ ] **Aplicar el hábito de "no aceptar la primera respuesta"** (05:06) al propio flujo de trabajo con Claude en la bóveda: pedir explícitamente que detecte sus propios puntos débiles antes de dar una nota o análisis por bueno.
- [ ] **Evaluar Fireflies MCP** si en algún momento la agencia graba llamadas de scoping con clientes — conector oficial, un clic, ya confirmado real.
- [ ] **Revisar si "Cowork" sigue existiendo como sección separada** en la propia cuenta de Claude del usuario, dado el anuncio de fusión del 16-09-2026 — puede que la interfaz ya haya cambiado desde que se grabó este vídeo.
- [ ] **El patrón "Proyecto con instrucciones + archivos + Skill reutilizable"** (11:01–15:39) es exactamente el patrón que la bóveda ya usa para el Cerebro-QA y podría formalizarse como una Skill propia de Claude para acelerar la creación de fichas de Conocimiento (en vez de repetir instrucciones cada vez).

## Mi interpretación / crítica
- **Es el vídeo de mayor calidad pedagógica del lote de hoy**: un solo hilo narrativo (Lumbre Studio) que atraviesa las 8 capas sin saltos, terminando en un entregable tangible (una app real construida con Claude Code). Ningún otro vídeo del lote logra esa cohesión.
- **Precisión técnica alta**: cada función descrita se pudo verificar de forma independiente y coincide con la documentación pública — a diferencia de otras fichas del lote donde hay overclaims o cifras sin poder auditar.
- **Único riesgo**: al ser un vídeo sobre la interfaz de un producto en evolución rápida (Cowork fusionándose con chat justo estos días), parte del contenido (nombres de pestañas, ubicación de menús) puede quedar desactualizado en semanas, aunque los conceptos (proyectos, skills, conectores, subagentes, modo plan) son estables.
- **Sin funnel de venta**: a diferencia del otro vídeo ya indexado de este mismo canal (que sí tenía un funnel de Notion/skool/HubSpot), aquí solo remite a "mi tutorial completo de Claude" en la descripción — venta de contenido propio (visitas), no de un producto de pago.

## Conexiones
- [[conocimiento/Fuentes/Migue Baena|Migue Baena (fuente)]] — 2.º vídeo indexado del canal.
- [[conocimiento/Notas/2026-07-02 Migue Baena - El método MIT para aprender cualquier tema en 90 minutos con NotebookLM|Migue Baena — método MIT con NotebookLM]] — primer vídeo del canal ya indexado.
- [[conocimiento/Notas/2026-07-16 Ruva IA - Claude ahora PUBLICA por ti - todas tus redes programadas con 1 clic|Ruva IA — Metricool MCP]] — mismo lote, ambos usan conectores MCP personalizados de forma muy similar.

## Preguntas abiertas
- ¿Ya se fusionó "Cowork" con el chat normal en la cuenta Claude Pro que usa el usuario, o sigue existiendo como sección separada? Verificar en la propia cuenta antes de dar por buena la mecánica de "pestaña Cowork" descrita aquí.
- ¿El código de descuento real de Hostinger Connector es exactamente `CONNECTORBAENA10` (como en el vídeo de Adrián Sáenz de Hostinger con cupón `ADRIAN`) o cada creador tiene el suyo propio? No se verificó activándolo.
