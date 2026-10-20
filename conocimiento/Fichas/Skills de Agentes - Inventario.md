---
tipo: ficha
estado: activo
tags: [tema/automatizacion, agentes, skills, opencode]
fecha: 2026-10-13
dominio: automatizacion
resumen: "Las skills que ven Claude Code y opencode: uso medido (snapshot 2026-10-13), las 7 propias de CAOS, los arreglos del día, las pruebas de disparo en opencode y lo que decide el usuario."
---

# Ficha — Skills de agentes (inventario)

> Qué skills ven Claude Code y opencode, cuánto se usan y cuáles son propias de CAOS. Las cifras de uso son un
> **snapshot del 2026-10-13**; las de disparo salen de `~/repos/caos-cerebro/tools/eval-skills.py` y se
> re-miden cuando se toca una skill.

## Cómo se midió (2026-10-13)
- **Claude Code:** invocaciones de la herramienta `Skill` en 90 sesiones de `~/.claude/projects/` (septiembre y
  octubre de 2026).
- **opencode:** llamadas a la herramienta `skill` en 111 sesiones de `~/.local/share/opencode/opencode.db`
  (2026-09-25 → 2026-10-12).
- Solo cuenta la carga explícita; si un agente leyó un `SKILL.md` directamente, no aparece.

## Skills propias de CAOS (canónicas en `~/.agents/skills/`, enlace en `~/.claude/skills/`)
| Skill | Para qué | Quién la usa | Usos hasta 2026-10-13 (Claude / opencode) |
|---|---|---|---|
| `caos-agente-redactor` | escribir en la bóveda | `go-boveda` (Nova) | 3 / 7 |
| `caos-agente-codigo` | código e infraestructura de los repos | `claude-stack` (Kira) | 0 / 3 |
| `caos-agente-qa` | pruebas y verificar entregas | `qa-tester` (Lía) | 0 / 0 |
| `caos-modelos-locales` | elegir modelo de Ollama | todos | 1 / 1 |
| `caos-contenido` (nueva) | ganchos, guiones, historias, descripciones; puerta del concepto aprobado | `redactor` (Teo), Desktop | — |
| `caos-propuestas` (nueva) | Upwork/Workana y propuestas locales; precio del canon y evidencia del día | Desktop, `claude-stack` | — |
| `caos-investigacion` (nueva) | investigar para decidir; grados A/B/C y entrega en el chat antes de guardar | todos | — |

## Skills de terceros y de Claude Desktop
| Skill | Usos (Claude / opencode) | Veredicto |
|---|---|---|
| `impeccable` | 13 / 0 | la más usada; 4 copias por arnés, la de `~/.agents` no la carga nadie |
| `webapp-testing` | 2 / 2 | útil para verificar demos |
| `writing-for-agents` | 0 / 1 | se usa para escribir skills |
| `convert-documents-to-markdown` | 0 / 1 | se solapa con `pdf`/`docx` |
| `find-skills` | 0 / 1 | instala skills de catálogos externos; candidata a quitar |
| `context-engineering` | 0 / 0 | genérica; la bóveda ya tiene router + índice máquina; candidata a quitar |
| `mcp-builder`, `skill-creator` | 0 / 0 | sin uso; `skill-creator` está duplicada |
| `docx`, `xlsx`, `pdf`, `pptx` (sincronizadas) | 3 / 2 | útiles en los dos arneses |
| `built-in-browser`, `chrome-browser`, `computer-use`, `docs`, `google-workspace`, `morning`, `import-memory`, `deep-research` | — | dependen de herramientas de Claude Desktop: **ocultas en opencode** desde el 2026-10-13 |
| 10 skills de `<config-opencode>/skills/` (backtest-runner, upwork-proposal-writer, qa-test-generator, quant-*…) | 0 / 0 | opencode no las carga (sin frontmatter); contenido anterior al pivote |

## Arreglos del 2026-10-13
- Rutas: `caos-agente-codigo` y `caos-agente-qa` apuntaban a `~/repos/crypto-bot` (no existe); el repo es
  `~/proyectos/crypto-bot`. `n8n-studio` bueno: el de `caos-stack` (`<repo-n8n>` es un resto del 2026-09-24).
- `caos-agente-codigo`: regla de servicios bajo demanda (`caos up`/`caos down`).
- `caos-agente-redactor`: análisis al chat antes de escribir la ficha, pendientes como `#id` del tablón, precios
  solo del canon.
- Teo: su `AGENTS.md` (`~/proposals/…`) apunta a `caos-contenido` como fuente única.
- opencode: `permission.skill` oculta las 8 skills que solo funcionan en Claude Desktop (unos 1.400 tokens por
  sesión). Copia de la config previa: `<config-opencode>/opencode.jsonc.bak-2026-10-13`.
- `caos copia` incluye ahora `~/.agents` (las skills propias) y `~/proyectos` (crypto-bot).

## Pruebas de disparo en opencode (2026-10-13, modelo `openai/auto` de freellmapi)
| Ronda | Cambio | Skill correcta cargada |
|---|---|---|
| 1 | descripciones «Usar al…» | 1 / 4 |
| 2 | descripciones con la palabra clave delante («Propuestas…», «Investigar…») | 4 / 8 |
| 3 | + tabla «tarea → skill» en las instrucciones siempre cargadas (`evals/skills-tabla-propuesta.md`) | 7 / 8, y 3 / 4 al repetirlo con `eval-skills.py` (`evals/skills-2026-10-13.json`) |

**Lectura:** la tabla en las instrucciones es lo que más sube el disparo. Pero con el modelo gratis, aun con la
skill cargada, se sigue la forma y no la disciplina: el guion inventó «el 70 % de los pedidos se pierden», la
propuesta no abrió el canon y volvió a cotizar $800 en español, y la investigación puso grado A a una página que
no cargó. Propuestas, contenido que se publica e investigación para decidir van por el carril de producción
(Claude u opencode Go), y la revisión del orquestador usa las búsquedas literales que cada skill trae al final.

Lo que destaparon las pruebas, ya corregido en las skills:
- `caos-contenido` citaba `GANCHOS.md` sin ruta y el agente lo buscó dentro de la skill.
- Con `caos-propuestas` cargada, el modelo gratis inventó «90 %» y «80 %» de mejora, cotizó $800 (no es una
  fila del canon), escribió «instantly» y enlazó `github.com/caos-ssj` (404), porque la skill lo nombraba para
  prohibirlo. Ahora la skill da la **lista cerrada** de cifras y enlaces citables y una búsqueda literal final.
- Un agente sin skill se inventó URLs de competidores; `caos-investigacion` exige ahora URLs salidas de una
  búsqueda y marca «no verificado» lo que no cargó.

## Decidido por el usuario (2026-10-13)
- Tabla «tarea → skill» en el `AGENTS.md` de la bóveda (§Skills de tarea), la misma que dio 7/8 en la ronda 3.
- Un CRM del cliente como destino simple es **Starter** (`02-Perfiles/Upwork - Perfil 2026` §Niveles).
- Las 10 skills viejas de opencode, a la **Papelera** (recuperables hasta que se vacíe).
- Plantillas de `~/proposals/…` alineadas con el canon; `validar-propuestas.py` lee el canon y
  rechaza los importes de «Superados» (probado: las plantillas viejas fallan con $1,600 y $2,400). Copias previas en
  `~/proposals/…` y `validar-propuestas.py.bak-2026-10-13`.

## Abierto (decide el usuario)
- «Running now» y «30/30» de las plantillas 1 y 2 son del 2026-09-24: comprobarlos el día del envío.
- `qwen2.5:7b` y `qwen3.5:4b-64k` están instalados y fuera de la tabla de `caos-modelos-locales`.
- Quitar `find-skills` y `context-engineering`.
- `caos copia` no ha corrido nunca: falta `restic` (`sudo apt install restic`) y el USB `CAOS-COPIA`.

## Notas relacionadas
- [[conocimiento/Fichas/Agentes - System Prompts|Agentes - System Prompts]] ·
  Agentes - Perfiles y Reparto ·
  Catálogos - n8n y Skills 2026 ·
  Precios - Canon
