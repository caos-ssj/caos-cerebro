---
tipo: conocimiento
clase: video
estado: resumido
tags: [tema/ia, tema/desarrollo, tema/devops, tema/automatizacion]
dominio: conocimiento
resumen: "Recorrido de 13 herramientas que Fazt usa a diario para desarrollar con IA en 2026, agrupadas en cuatro capas: agentes de código (Claude Code, Codex, OpenCode, Pi), orquestación/asistencia (Herdr,…"
pilar: ia
aplicado_a: stack-ia
fecha_verificacion: 2026-09-27
fecha: 2026-09-27
publicado: 2026-09-23
duracion: 26:34
podcast: "Fazt (YouTube)"
fuente: "[[conocimiento/Fuentes/Fazt|Fazt]]"
origen: "extraído por el asistente de la transcripción ASR de YouTube (pista `es`, 956 fragmentos) + metadatos yt-dlp + verificación web de cada herramienta citada (2026-09-27)"
nivel_confianza: B
enlace: https://www.youtube.com/watch?v=tR632IiOxaY
enlaces_alt:
  - https://fazt.dev/contenido/herramientas-ia-que-uso-para-programar
  - https://fazt.dev/contenido/agentes-ia-programar-2026
  - https://herdr.dev/
  - https://pi.dev/
  - https://www.coderabbit.ai/
  - https://www.coderabbit.ai/blog/coderabbit-triage
  - https://www.coderabbit.ai/security
---

# 2026-09-23 Fazt — Mi Stack Real de IA para Programar: Agentes, Imágenes, Cloud y Más

> **Recorrido de 13 herramientas que Fazt usa a diario para desarrollar con IA en 2026, agrupadas en cuatro capas: agentes de código (Claude Code, Codex, OpenCode, Pi), orquestación/asistencia (Herdr, Hermes, Skills), planificación e imágenes (Notion/Linear, Higgsfield, Excalidraw) y despliegue/infraestructura (GitHub CLI, Railway, AWS/Azure, WezTerm).** Es una actualización directa de la tesis que la bóveda ya tenía indexada de este mismo canal ([[conocimiento/Notas/2026-08-29 Fazt - El Entorno de Desarrollo con IA que Nadie te Enseña|El Entorno de Desarrollo con IA]]): mismo autor, mismas herramientas centrales (Herdr, Hermes), un mes después, con matices nuevos (Pi, CodeRabbit, Higgsfield, Excalidraw).

## Contexto del contenido
- **Vídeo:** del canal **Fazt** (@FaztTech, Jesús Napa), publicado **2026-09-23**, duración **26:34**, **60.306 visualizaciones / 1.031 likes / 58 comentarios** (snapshot yt-dlp 2026-09-27, a 4 días de publicado). Categoría "Education". Tags oficiales: `herramientas IA`, `agentes IA`, `Claude Code`, `Codex`, `OpenCode`, `Herdr`, `Hermes`, `Higgsfield`, `Playwright CLI`, `Notion MCP`, `Linear`, `Excalidraw`, `GitHub CLI`, `Railway`, `AWS CLI`, `Azure CLI`, `WezTerm`, `Code Rabbit`.
- **Sin subtítulos manuales** → transcripción **ASR de YouTube** (pista `es`, auto-generada), conservada íntegra en `Transcripciones/`. ⚠️ El motor confunde de forma constante "Claude Code" → "Cloud Code", "Herdr" → "Herder/Hardar", "CodeRabbit" → "Code Rabbit", "Higgsfield" → "Hixfiel/Hickfield", "Excalidraw" → "Scalidrow/scalidrop.com", "Azure" → "Asure", "WezTerm" → "Westm/Wester". El caso más difícil de identificar fue un agente que el ASR transcribe como **"Pen"/"P.Ddef"**: se identificó como **[Pi](https://pi.dev/)** (de Mario Zechner) cruzando la descripción funcional del vídeo (agente sin MCP, sin plan mode, sin subagentes, "su dominio es .dev") con la cobertura web de Pi (confirmado: minimal terminal coding harness, sin soporte nativo a MCP/subagentes/plan mode "on purpose", extensible vía TypeScript, catálogo `pi.dev` con miles de paquetes).
- **Contenido patrocinado (00:39 → 02:47, ~2 min):** bloque de **CodeRabbit** con enlace de referido `coderabbit.link/fazt-001` (14 días gratis, sin tarjeta) en la descripción. Ver auditoría de claims abajo.
- **Fazt tiene 3 artículos-espejo en fazt.dev publicados en paralelo a este vídeo** (verificado 2026-09-27): [`herramientas-ia-que-uso-para-programar`](https://fazt.dev/contenido/herramientas-ia-que-uso-para-programar), [`agentes-ia-programar-2026`](https://fazt.dev/contenido/agentes-ia-programar-2026) y [`higgsfield-mcp-genera-assets-con-ia-para-tu-web`](https://fazt.dev/contenido/higgsfield-mcp-genera-assets-con-ia-para-tu-web) — el mismo patrón de negocio en capas que ya documentó la [[conocimiento/Fuentes/Fazt|ficha de Fuente]] (canal → asesorías → cursos).

## Las 13 herramientas (verificadas una por una, 2026-09-27)

### Capa 1 — Agentes de código (harness)
2. **Codex (OpenAI)** — Fazt no usa su harness de terminal, pero sí su suscripción ChatGPT (uso "ilimitado" ya incluido) desde otras herramientas (p. ej. Pi). Menciona el comando `/usage` con reseteo de límites tras inactividad.
4. **Pi** (pi.dev) — el "cuarto harness", poco usado por Fazt pero "buen proyecto": sin MCP, sin plan mode, sin subagentes por defecto (extensible vía plugins); funciona mejor con GPT que con modelos chinos según su experiencia personal. ✅ Verificado: Pi es de **Mario Zechner**, ahora bajo "Earendil", open source, catálogo de 5.000+ paquetes en pi.dev.

### Capa 2 — Orquestación y asistencia
5. **Herdr** (02:47) — orquestador/multiplexor de terminal para agentes (Claude Code, Codex, OpenCode…). ✅ Verificado: proyecto real y open source (Rust), **herdr.dev** / `github.com/herdrdev/herdr`, "the runtime your coding agents live on" — sesiones persistentes (detach/reattach), detección automática de estado (idle/working/blocked/done), navegación con mouse, workspaces ("spaces"), mensajería entre agentes, plugins. Coincide con lo que ya describía la nota de agosto de este mismo canal, ahora con más detalle (mouse, spaces, plugins, atajos).
6. **Hermes** (10:25) — asistente de IA de propósito general (Nous Research, open source): contesta correos (vía Himalaya CLI), ejecuta programas, se apoya en herramientas de consola en vez de reimplementarlas. Fazt lo usa desde terminal (dentro de Herdr), no desde su app de escritorio. **Ya evaluado y descartado por la bóveda** como orquestador propio — ver "Mi interpretación" abajo.
7. **Skills** (12:04) — no es una herramienta sino un formato: markdown con contexto + comandos de consola que un agente puede ejecutar. Ejemplo dado: **Playwright CLI** (Microsoft) para testing con navegador real, instalable vía **Skills.sh** (catálogo de skills para agentes) en Hermes/Claude Code/Codex por igual.

### Capa 3 — Planificación e imágenes
8. **Notion + Linear** (13:38) — gestores de tareas con MCP oficial: el agente puede crear/mover/actualizar tareas directamente. Demo en vivo: Claude Code genera una planificación completa de un "todo app" en Notion en 45 segundos vía MCP. Advertencia propia de recursos: multiproyecto en paralelo consume RAM/almacenamiento de forma no trivial.
9. **Higgsfield** (17:45) — generación de imágenes/vídeo; usado junto a los skills **Impecable** y **`/design`** de Claude Code para generar propuestas de rediseño de landing pages. **Explícitamente de pago** ("no es una plataforma gratuita"), valor declarado: agrega muchos proveedores de generación bajo un mismo CLI/MCP.
10. **Excalidraw** (19:45) — diagramas (secuencia, JWT + refresh tokens como demo) vía MCP. ⚠️ Fazt aclara que **creía que era gratis y ya no lo es**: "está en beta para quienes tienen la suscripción activa", desde "$6 o así". ✅ Verificado parcialmente: el **servidor MCP de Excalidraw es open source y gratuito**; lo que factura es **Excalidraw+** (colaboración/cloud), con planes reales desde **$6/mes (anual) o $7/mes (mensual)** — el rango que menciona Fazt es consistente con esa cifra pública, aunque no se pudo confirmar independientemente que el plan MCP-con-IA específico use ese mismo precio (nivel B).

### Capa 4 — Despliegue e infraestructura
11. **GitHub CLI** (21:49) — operación de repos/PRs delegada al agente vía `gh`.
12. **Railway** (22:24) — nube preferida de Fazt para desplegar; destaca su CLI + "skills" + agentes de nube propios (deploy sin instalar nada localmente); lo posiciona como alternativa fuerte a Vercel.
13. **AWS / Azure** (23:13) — AWS CLI para escalar cuando el proyecto crece (Amplify, Docker→ECS); Azure (`az` CLI) principalmente para proyectos de clientes que ya usan el ecosistema Microsoft.
14. **WezTerm** (24:29) — terminal que usa para administrar todo lo anterior: multiplataforma (Windows/Linux/Mac, a diferencia de Kitty o Ghostty), multitabs (a diferencia de Alacritty). ✅ Verificado: WezTerm es de **Wez Furlong** ("GPU-accelerated cross-platform terminal emulator and multiplexer written by @wez", repo `wezterm/wezterm`), consistente con "mantenido principalmente por una sola persona" (nivel B — no se confirmó en exclusiva que sea el único mantenedor activo hoy). Fazt recomienda la versión **Nightly** sobre la Stable por los fixes más recientes.

## ⚠️ Sección patrocinada / intencionalidad (verificado 2026-09-27)
- **Sponsor confirmado: CodeRabbit** (00:39–02:47). Claims del bloque, verificados independientemente:
  - "La app más instalada en los marketplace de GitHub y GitLab, con más de un millón de PRs revisados cada semana" → ✅ dirección correcta pero cifra desactualizada/imprecisa: fuentes independientes (Sacra, abril 2026) dan **2M+ repositorios conectados y 13M+ PRs revisados en total** (no "por semana"); sí se confirma que CodeRabbit es **#1 en instalaciones en GitHub Marketplace** entre apps de IA.
  - **"CodeRabbit Triage"** → ✅ real, lanzado el **15 de septiembre de 2026** (confirmado por Futurum Group): prioriza PRs con puntuación P0–P3 y evidencia inspeccionable.
  - **"Chain Stack"** (ASR) → el producto real se llama **"Change Stack"** (convierte un diff grande en algo revisable capa por capa) — confirmado como parte del plan Team de CodeRabbit.
  - **"CodeRabbit Security"** → ✅ real: escaneo a nivel de repositorio (no solo el PR), detecta SQLi/XSS/secretos hardcoded/deserialización insegura, con "Deep Scan" y tracking de CVEs.
  - "Prueba gratuita de 14 días, sin tarjeta" → consistente con la landing pública de CodeRabbit.
  - **Lectura:** el bloque patrocinado es fundamentalmente correcto en sus hechos verificables (Triage y Security son productos reales y recientes), con una única cifra ("por semana") que no se pudo confirmar tal cual — tratar como redondeo de marketing, no como error grave.
- **Fazt vende asesorías y cursos propios** (fazt.dev): igual que en los dos vídeos anteriores indexados, cierra remitiendo a `fazt.dev` para "asesorías personalizadas" y menciona cursos propios de Pi y de DeepSeek/modelos locales. Su recomendación de Railway, Herdr, Pi, etc. no tiene patrocinio detectado (a diferencia de Hostinger en el vídeo de agosto) — son preferencias declaradas de uso diario, no anuncios.

## Estrategias y acciones aplicables
- [ ] **Excalidraw MCP** como alternativa/complemento a Higgsfield para diagramas técnicos en propuestas de agencia (más barato: ~$6-7/mes vs. Higgsfield que es explícitamente más caro).
- [ ] **GitHub CLI** ya está en uso en el flujo de la bóveda (`gh`); sin acción nueva.

## Mi interpretación / crítica
- **Convergencia y contraste con la nota de agosto de Fazt:** este vídeo confirma que **Herdr sigue siendo la pieza central** del stack de Fazt un mes después ([[conocimiento/Notas/2026-08-29 Fazt - El Entorno de Desarrollo con IA que Nadie te Enseña|nota de agosto]]), con más detalle operativo (mouse, spaces, plugins). Refuerza la señal de que Herdr es una apuesta estable del canal, no una moda de un solo vídeo.
- **Honestidad del canal:** Fazt marca explícitamente cuando algo dejó de ser gratis (Excalidraw MCP) y cuando algo es caro por diseño (Higgsfield, Claude Max) — mismo patrón de transparencia que ya se documentó en la Fuente. Sigue sin presentar ninguna herramienta como "solución mágica"; el tono es de catálogo personal con pros/contras, no de venta.
- **Limite de la ficha:** es un recorrido amplio (13 herramientas en 26 min), no una guía paso a paso de ninguna — a diferencia del vídeo de agosto (que sí desarrollaba una tesis única: VPS + agentes 24/7), aquí cada herramienta recibe 1-4 minutos. El valor real es de descubrimiento/mapa, no de tutorial operativo.

## Conexiones
- [[conocimiento/Fuentes/Fazt|Fazt (fuente)]] — 3.er vídeo indexado del canal.
- [[conocimiento/Notas/2026-08-29 Fazt - El Entorno de Desarrollo con IA que Nadie te Enseña|Fazt — El Entorno de Desarrollo con IA]] (agosto 2026) — mismo canal, Herdr/Hermes ya presentes, tesis del VPS 24/7.
- [[conocimiento/Notas/2026-08-28 Fazt - APM + Node.js - Métricas, transacciones y alertas en tiempo real|Fazt — APM + Node.js]] (agosto 2026) — tercera pieza del mismo canal en la bóveda.

## Preguntas abiertas
- ¿Vale la pena probar Herdr en la práctica frente a la convención `zellij` + `opencode serve` ya documentada, o el ahorro de fricción no justifica migrar un stack que ya funciona?
- ¿El plan de pago exacto de Excalidraw MCP-con-IA coincide con el de Excalidraw+ general ($6-7/mes), o es un tier distinto sin publicar? No se pudo verificar el precio exacto del propio MCP más allá del general de Excalidraw+.
- ¿Railway es una alternativa real de deploy para algún proyecto concreto de la agencia, o el VPS Bluehost ya decidido cubre el caso de uso principal?
