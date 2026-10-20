---
tipo: ficha
estado: activo
tags: [n8n, automatizacion, fichas, flujos]
dominio: automatizacion
resumen: "Ficha técnica del perfil Automatizador de IA. Instalado y en producción local desde 2026-09-24: 2.8.4 self-host en `~/repos/caos-stack/n8n-studio` (npm, Node 20, puerto 5678, servicio `n8n.service`).…"
fecha: 2026-09-24
---

# Ficha - n8n (automatización de flujos)

> Ficha técnica del perfil Automatizador de IA. **Instalado y en producción local** desde
> 2026-09-24: **2.8.4 self-host** en `~/repos/caos-stack/n8n-studio` (npm, Node 20, puerto 5678, servicio `n8n.service`). Workflow de
> referencia: Workflow Lead-Capture v1.

## Qué es
Plataforma de automatización de flujos (workflows) de código abierto, orientada a la
integración de servicios (HTTP/webhook + 400+ apps + lógica de nodos). Usado para
empaquetar servicios de automatización como casos de uso comercial.

## Estado real (2026-09-24)
- n8n **2.8.4** self-host vía npm (Node 20) → puerto 5678, editor + `/healthz` OK.
- Workflow **Lead Capture v1** activo: webhook → CRM SQLite → ntfy → **Telegram** (@CaosSsjbot). WhatsApp (Meta) queda en histórico hasta tener credenciales reales del cliente.
- **Nodo WhatsApp** nativo (`n8n-nodes-base.whatsApp` v1.1) necesita credencial presente
  para publicar/activar; con placeholder el nodo falla (OAuthException 190) y `onError:
  continue` mantiene el workflow en `success`.
- Community node evaluado: `n8n-nodes-pixtex` (diagramas de workflow) → su árbol compila
  `isolated-vm` (nativo) y **falla sin toolchain de build** en esta máquina; en su lugar se
  generó un diagrama SVG propio desde el JSON real.

## Despliegue (dónde corre: cliente / propio)
- **Modelo agencia (default):** el stack vive en la **máquina del cliente**; tú consultas y
  mantienes. Licencia Sustainable Use lo permite sin Enterprise. → Agencia - Stack Gratuito Free-first 2026.
- **Local/demo actual:** npm. **⚠️ Ojo 2026:** `npm install` de n8n se **depreca desde n8n 3.0**
  (~oct 2026); la vía soportada pasa a **Docker**: `curl -fsSL https://get.n8n.io | sh`
  (instala binario/compuesto con Docker; habilita además el **AI Assistant**). Estable visible:
  2.37.x (Folders, Agents, agent harness preview).
- Caddy/HTTPS: reverse-proxy del editor con Caddy; tuneleado saliente con **Cloudflare Tunnel**
  si el webhook debe ser público sin abrir puertos.
- **Features 2026 relevantes:** Folders · Agents (2.34+) · **agent harness** (2.37+, preview) ·
  **MCP**: se pueden crear/pivotar workflows desde MCP server oficial → encaja con el
  roadmap M4 (extender al "Modo Jarvis" → Modo Jarvis - Arquitectura).

## Conceptos clave
| Concepto | Descripción |
|---|---|
| Workflow | Grafo de nodos: Trigger → acciones → salida |
| Trigger | Disparador: webhook, cron, evento |
| Nodo | Paso de lógica/integración |
| Credencial | Token/API key de cada servicio (nunca exponer) |
| Execution | Ejecución de un workflow (datos de entrada/salida) |
| `onError: continue` | Si el nodo falla, sustituye el item por el de error (¡pierde payload!) |

## Lecciones verificadas (2.8.4)
1. PATCH `/rest/workflows/{id}` edita; activar con `POST /rest/workflows/{id}/activate` + `versionId`.
2. Nodo sin credencial → no se puede publicar/activar ("Missing required credential").
3. Webhook de producción en 2.x se registra con el **id del workflow** como prefijo de path.
4. Body de texto plano en nodo HTTP: `contentType:'raw'` (V3 solo `keypair|json`).
5. En caso de fallo encadenado, ordenar los canales **baratos/confiables primero** (ntfy antes
   de Telegram/WhatsApp) para no perder payload.

## Cómo se documenta en la bóveda
Usar la plantilla **Nota Workflow n8n**: disparador, nodos, credenciales (sin secretos),
prueba real ejecutada y caso de uso Upwork.

## Notas relacionadas