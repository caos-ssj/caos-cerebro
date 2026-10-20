---
tipo: ficha
estado: activo
tags: [weknora, rag, fichas, mcp, opencode]
dominio: automatizacion
resumen: "Ficha técnica del perfil Automatizador de IA. Instalado y en producción local desde 2026-09-28/29: v0.8.2 docker-compose en `~/repos/weknora` (app `:8080`, UI `:8090`). Proyecto: WeKnora - RAG."
fecha: 2026-09-29
---

# Ficha - WeKnora (plataforma RAG + agentes)

> Ficha técnica del perfil Automatizador de IA. **Instalado y en producción local** desde
> 2026-09-28/29: **v0.8.2** docker-compose en `~/repos/weknora` (app `:8080`, UI `:8090`).
> Proyecto: WeKnora - RAG.

## Qué es
Framework open source de Tencent (Go, ~17k stars, Apache 2.0) que convierte documentos
heterogéneos en conocimiento consultable: pipeline RAG (parseo → chunks → embeddings
→ búsqueda híbrida) + **agentes conversacionales** (ReAct con herramientas MCP/skills/web
search) + Wiki generada por agentes con grafo de conocimiento. Multi-workspace con RBAC.

## Estado real (2026-09-29)
- **Stack:** `WeKnora-app` (:8080) + `WeKnora-frontend` (:8090) + PostgreSQL **ParadeDB**
  (buscador vector+keyword que no requiere Qdrant separado) + Redis + docreader (gRPC 50051).
- **Modelos:** todo local **Ollama** — QA `qwen3.5:4b-64k`, embeddings `nomic-embed-text:latest` ($0).
- **Actualizado 2026-10-06:** el modelo de QA pasó a **`llama3.2:3b`** (misma fila de `models`, id `461408e4…`, renombrada; `context_window` 4096, que es el contexto real que usa Ollama porque WeKnora no envía `num_ctx`; `supports_vision` false). Motivo: `qwen3.5:4b-64k` ocupaba 5,6 GB y congelaba el portátil. WeKnora pasa a **bajo demanda** (`caos up weknora`). Calidad de respuesta con llama **sin medir todavía**.
- **API key** de tenant generada por la API oficial y guardada en
  `<config-opencode>/secrets/weknora.apikey` (600). El servidor devuelve la key **cifrada**
  (`enc:v1:` AES-256-GCM con `SYSTEM_AES_KEY`); a desatención: se descifra ejecutando en el host.
- **MCP server 1.1.1** (páquete conforme al repo — `tencent-weknora-mcp`): 31 tools **verificadas**
  (lista real: hybrid_search, chat/agent_chat, wiki_search/read, ingest file/url/text, sesions,
  models, agents). Wrapper en `~/.local/bin/weknora-mcp`: llama al secreto por filesystem + ejecuta
  `uv run` del server del repo. Config global de opencode lo tiene activo.
- **Agente por rol «Bibliotecario RAG»** creado (2026-09-29, id `ba273b02-…`): ReAct,
  KB Test-qa, citas activas. E2E con respuesta real citada (chunk_id + kb_id embebidos).
- Capa visual: WeKnora web para asignar roles + **Herdr 0.9.3** para verlos ejecutarse (integración
  OpenCode v13, workspaces `boveda`/`proyectos`) → Stack Paralelo.
- **Búsqueda híbrida funciona con corpus inglés** (proxy de similitud esperable): query en
  castellano sobre KB en inglés devuelve chunks correctos.

## Foncción en el stack (distribución de funciones)
- **Vista web (:8090):** asignar/ver **agentes por rol** — cada uno con su (Gui) Secretos KB propia,
  herramientas MCP y system prompt. Es la capa de **reparto de funciones** visual del stack.
  **memoria/biblioteca** consultable por MCP desde cualquier panel.
- Plan de roles (solo los activos, "real siempre"): Bóveda-escritor (`glm-5.3`) ·
  Proyectos/código (Claude Pro) · **Bibliotecario RAG (WeKnora)** — trading/leads esperan sus MCP.

## Conceptos clave
| Concepto | Descripción |
|---|---|
| KB (knowledge base) | Colección de documentos + config de chunking/indexación |
| Agente builtin | 4: Quick Answer (RAG), ReAct (ReasoNING), Wiki Researcher, Data Analyst (DuckDB) |
| Agente custom | El que lleva KB(s) propia(s) + tools + system prompt (dado por la web UI en v0.8) |
| hybrid_search | Búsqueda vector+keyword (ParadeDB) con score; entrada de todo RAG |
| Tenant API key | Credencial vía `X-API-KEY`, escoped a tenant, cifrada en reposo |
| enc:v1: | Prefijo AES-256-GCM de secretos cifrados (`SYSTEM_AES_KEY`, 32 bytes) |
| Wiki mode | Agentes destilan documentos en páginas wiki enlazadas con grafo (perfil con vista web) |

## Riesgos y costes verificados
- RAM: todo el stack ~1.5-2 GB (13 GiB máquina con n8n/CRM/Kuma/opencode op — la ejecución
  aguantó sin tocar swap; métricas exactas cuando se mida).
- **ParadeDB**: imágenes grandes (docreader 5.7 GB) pero sin servicio externo de embeddings ($0).
- Zona horaria contenedores: TZ Asia/Shanghai por defecto del compose (fechas DB en +08) —
  las fechas de la API viven con ese offset; en notas usar **hora local** con fecha explícita.
- UTF-8 español OK (chunks con acentos/consultas correctas verificados).

## Lecciones verificadas (v0.8.2)
1. La route correcta es `/api/v1/knowledge-bases` (guion); `/knowledge_base` da 404.
2. Autenticación dual: JWT de la sesión web (`Authorization: Bearer`) y API key de tenant
   (`X-API-KEY`) — para MCP/automatizaciones usar **API key**, no JWT de sesión.
3. `POST /tenants/:id/api-keys` requiere JWT de Owner vigente; la clave solo debe usarse
   desde el servidor para conjurar la forma descifrada si hace falta.
4. El MCP server (stdio) necesita un ping inicial y responde tools/list; para no bloquear,
   **110 s timeout**: la primera hybrid_search genera embedding de la query vía Ollama
   (cold-start lento en la máquina, luego cachea).
5. **Agentes ReAct custom exigen configuración explícita**: crear sin `model_id` falla al
   chatear («chat model is not configured») y sin `rerank_model_id` igual («rerank model is
   not configured») — la UI/la API no los exigen al crear, sí al responder.
6. **La sesión de chat es de un uso a la vez**: segunda llamada `agent_chat` sobre la misma
   sesión con el pipeline en curso → **409 Conflict** (real, verificado).
7. El server MCP corta la conexión si el stdin se cierra antes de que acabe el canal SSE —
   capturar la respuesta exige mantener el pipe vivo (o el subproceso con `stdin abierto`).
8. ReAct local con `qwen3.5:4b` tarda minutos y la carga del portátil sube >50-100: para
   clientes, ReAct con modelo remote/cloud es la vía de operación normal (quick-answer
   sí va fluido en local).
5. El skill `weknora` CLI (cli/ del repo) y el MCP comparten el envelope JSON (agent-first).

## Cómo se documenta en la bóveda
Cambios de despliegue van a la nota de proyecto; conceptos/lecciones se pone en esta
ficha con fecha y necesito verificación real (nada te rajó: no hay cifras "de memoria").

## Notas relacionadas
  Modo Jarvis - Arquitectura · Stack Paralelo · [[conocimiento/Fichas/MCP|MCP (ficha)]] ·
  Roadmap Automatizador IA · 00-Indice-Maestro
