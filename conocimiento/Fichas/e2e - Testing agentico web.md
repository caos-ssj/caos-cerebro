---
tipo: ficha
estado: activo
tags: [e2e, testing, qa, playwright, fichas]
dominio: automatizacion
resumen: "Framework E2E agéntico (tester-army, TS, Apache-2.0): probado 2026-10-12 contra clinica-panel local — login + triaje verde, replay 18.2k→2.4k tokens; Ollama local no sirve como driver."
fecha: 2026-10-12
---

# Ficha - e2e (testing agéntico web)

> Ficha técnica del perfil Automatizador de IA. **Evaluado, no instalado en el stack**: piloto
> 2026-10-12 en `/tmp` (nada en repos). Repo: `tester-army/e2e` (9.5k stars, Apache-2.0, pre-1.0).
> Lo usarían: Clínica v1 (paneles) + portafolio-web.

## Qué es
Framework E2E donde un agente (`agent.act` en lenguaje natural) maneja la app y el resultado se
comprueba con locators + `agent.assert` en el mismo test. Paquetes: `e2e` (SDK/runner/CLI) +
`@e2e-dev/web` (Playwright: Chromium/Firefox/WebKit) + `@e2e-dev/mobile` (no aplica: sin app
móvil) + `@e2e-dev/decision` (no probado). Un paso `agent` verificado por un `assert` posterior
graba sus acciones y la siguiente pasada **lo repite sin llamadas al modelo** hasta que la app
cambie (replay). Requiere Node ≥24.8 (22.22.3+ en 22); verificado con Node v22.23.3.

## Estado real (piloto 2026-10-12, `/tmp/e2e-pilot` + `/tmp/e2e-panel`, sensible borrado)
- `npx e2e init --yes` → `<EMAIL>` + `@e2e-dev/<EMAIL>`, 54 paquetes, `node_modules` 87 MB.
- Test sin IA contra página dummy: verde en 1.66 s, $0, sin key.
- Test con agente vía **freellmapi** (`gemini-3.5-flash-lite`, pool free existente, 215 modelos,
  misma key de `opencode.jsonc` por endpoint OpenAI-compatible) contra **clinica-panel real en
  local** (`app.py` + `demo-clinica.py`, 7 pacientes ficticios, sin n8n/Telegram → cero efectos):
  login con clave + `Camila Restrepo` en el triaje, **verde a la primera**.
- Números: 1ª pasada 18.2k tokens · 4 calls · 10.3 s (miss); 2ª pasada 2.4k tokens · 1 call ·
  5.5 s (**1 replayed**). El `assert`/judge sigue llamando al modelo; lo cacheado es el `act`.
- **Ollama `llama3.2:3b` como driver: no viable** (colgado >120 s sin salida; el agente exige
  tool-calls + imágenes y ese modelo es solo texto).
- Telemetría off con `E2E_TELEMETRY_DISABLED=1` (por defecto manda a `eu.i.posthog.com`, solo
  conteos, nunca contenido).
- Los fallos intermedios fueron de redacción, no del framework: el judge es literal
  (`ASSERTION_INCONCLUSIVE` si el assert dice "confirma la cita" y la pantalla dice "Cita para
  Ana"). Regla: asserts observables ("el estado muestra X").

## Cómo se usa (receta para repetir)
1. Panel demo en local, nunca contra VPS ni base real: `DATA_DIR=/tmp/...` (+ `CLINICAS_DIR`,
   `VERTICALES_DIR`, `PANEL_SECRET` ≥32 chars, `PANEL_PASS_DEMO` de `app.py hash`,
   `PANEL_PORT=8090`) → `demo-clinica.py demo` → `app.py`. El script se niega a correr sin
   "tmp" en `DATA_DIR`.
2. Proyecto e2e aparte con `openai-compatible` → `http://localhost:3001/v1` (freellmapi:
   `caos up freellmapi` antes, `caos down freellmapi` después) y
   `E2E_TELEMETRY_DISABLED=1`.
3. Un goal por `agent.act`, `params` para datos, `trace/video` en `retain-on-failure`.
4. Repetir hasta verde; la 2ª pasada valida el replay.

## Límites decididos
- Solo `@e2e-dev/web`. Nada de móvil, hosted (`kernel/smol/limrun/EAS` — rompen la inversión
  congelada) ni migrar los 177 pytest (esto cubre frontend: panel de recepción, formulario,
  portafolio-web).
- RAM: suma navegador Playwright + modelo; bajo demanda o en CI, nunca siempre-on (portátil
  13 GB, todo apagado es el estado normal).
- Huecos (no probado): executor `@e2e-dev/decision` con modelo local como `textModel`; CI con
  reporter `@e2e-dev/github`; panel de Domicilios (despacho).

## Notas relacionadas
