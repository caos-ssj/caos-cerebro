#!/usr/bin/env python3
"""servidor_mcp.py — the brain as an MCP server, so any agent (Claude, opencode, Cursor) can search it.

Three read-only tools over the same core as the CLI and the HTTP API (tools/nucleo.py). Runs over stdio:

    .venv/bin/python tools/servidor_mcp.py

Client setup is in the README (Claude Code, Claude Desktop, opencode).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcp.server.mcpserver import MCPServer  # noqa: E402
from mcp.types import ToolAnnotations  # noqa: E402

import nucleo  # noqa: E402

SOLO_LECTURA = ToolAnnotations(read_only_hint=True, open_world_hint=False)

servidor = MCPServer(
    name="caos-cerebro",
    instructions=(
        "A Spanish-language knowledge base. Search before reading: call buscar_notas with the question, then "
        "leer_nota on the first result, and stop as soon as it answers. Cite the note path. To quote a source, use a "
        "pair from buscar_pares whose verificacion is 'verbatim', with its enlace and marca_tiempo. 'nota-propia' "
        "pairs are the author's opinion. If no note answers, say so instead of filling the gap with general knowledge."
    ),
)


@servidor.tool(annotations=SOLO_LECTURA)
def buscar_notas(pregunta: str, n: int = 3) -> list[dict]:
    """Find the notes most likely to answer a question (best first). Each result has its path and a one-line
    summary of the question it answers. Ask in Spanish or English; n is 1–10."""
    return nucleo.buscar_notas(pregunta, n)


@servidor.tool(annotations=SOLO_LECTURA)
def leer_nota(ruta: str) -> dict:
    """Read one note in full. Use a path returned by buscar_notas (inside conocimiento/)."""
    return nucleo.leer_nota(ruta)


@servidor.tool(annotations=SOLO_LECTURA)
def buscar_pares(pregunta: str, nota: str = "", n: int = 5) -> list[dict]:
    """Find verified question → answer pairs close to a question, each with its note, timestamp, short quote, video
    link and grade (verbatim, fuente-primaria, transcripcion, nota-propia). Optionally only pairs citing one note."""
    return nucleo.buscar_pares(pregunta, nota, n)


if __name__ == "__main__":
    servidor.run("stdio")
