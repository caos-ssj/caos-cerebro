---
tipo: ficha
estado: activo
tags: [mcp, automatizacion, fichas, opencode]
dominio: automatizacion
resumen: "Ficha técnica del perfil Automatizador de IA. Estado real verificado el 2026-09-29: MCP obsidian ✅, telegram ✅ (dúplex vía `<repo-bridge>`) y weknora ✅ (nuevo, E2E probado); trading pendiente…"
fecha: 2026-09-22
---

# Ficha - MCP (Model Context Protocol)

> Ficha técnica del perfil Automatizador de IA. Estado real verificado el 2026-09-29: MCP **obsidian** ✅, **telegram** ✅ (dúplex vía `<repo-bridge>`) y **weknora** ✅ (nuevo, E2E probado); **trading pendiente** (Modo Jarvis - Arquitectura).

## Qué es
Protocolo estándar que conecta modelos/agentes de IA (opencode) con herramientas y datos
externos (APIs, bases de datos, servicios). El agente expone "tools" que la IA puede invocar.

## Estado real de conexión (snapshot 2026-09-29)
| MCP | Config | Estado |
|---|---|---|
| obsidian | `<config-opencode>/opencode.jsonc` (tipo local) | ✅ registrado y usado en sesión; dio timeout en alguna sesión → usar filesystem / reiniciar opencode |
| telegram | `<config-opencode>/opencode.jsonc` (tipo local, `mcp-telegram`, token en secrets) | ✅ token + chat.id + envío OK (dúplex real vía `<repo-bridge>` systemd); bot @CaosSsjbot |
| weknora | `<config-opencode>/opencode.jsonc` (tipo local, wrapper `~/.local/bin/weknora-mcp`, key en secrets) | ✅ 2026-09-29: 31 tools listadas, E2E `hybrid_search` con recuperación real → WeKnora - RAG |
| whatsapp | config global (tipo remote, :8765) | ⚪ deshabilitado (sin server detrás) |
| trading (helius/jupiter) | — | 🔴 pendiente (revisar cuentas en M2) |

## Config en opencode (`opencode.jsonc`)
```jsonc
"mcp": {
  "obsidian": {
    "type": "local",
    "command": ["/usr/bin/node", ".../obsidian-mcp/build/main.js", "<ruta-boveda>"],
    "enabled": true
  }
}
"experimental": { "mcp_timeout": 60000 }
```
> Nota real: `list-available-vaults` del MCP obsidian dio timeout (60s) en sesión; los use
> directos por filesystem funcionan. Vigilar al añadir MCPs nuevos.

## Buenas prácticas en esta bóveda
- Secretos solo en `.env` del repo o gestor; nunca en la bóveda.
- `DRY_RUN=true` como política en integraciones de trading.

## Notas relacionadas