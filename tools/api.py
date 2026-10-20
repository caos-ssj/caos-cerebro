#!/usr/bin/env python3
"""api.py — the brain over HTTP (FastAPI), for apps that are not agents: a chatbot, a dashboard, a script.

Same core as the CLI and the MCP server (tools/nucleo.py); read-only. Binds to 127.0.0.1 by default.

    .venv/bin/python tools/api.py                 # http://127.0.0.1:8770/docs
    curl 'http://127.0.0.1:8770/search?q=vender%20sin%20presionar'
"""
from __future__ import annotations

import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fastapi import FastAPI, HTTPException, Query  # noqa: E402

import nucleo  # noqa: E402

app = FastAPI(
    title="caos-cerebro",
    description="Search a Spanish-language knowledge base built for AI agents: notes, Q&A pairs with provenance.",
    version="1.1.0",
)


@app.get("/health")
def health() -> dict:
    """What the brain holds and its last eval."""
    return {"ok": True, **nucleo.info()}


@app.get("/search")
def search(q: str = Query(min_length=2, description="The question"), n: int = Query(3, ge=1, le=nucleo.N_MAX)) -> list[dict]:
    """The notes most likely to answer the question, best first."""
    return nucleo.buscar_notas(q, n)


@app.get("/note")
def note(ruta: str = Query(description="A path returned by /search")) -> dict:
    """One note in full."""
    try:
        return nucleo.leer_nota(ruta)
    except nucleo.RutaNoValida as e:
        raise HTTPException(status_code=404, detail=str(e)) from e


@app.get("/pairs")
def pairs(q: str = Query("", description="The question"), nota: str = Query("", description="Only pairs citing this note"),
          n: int = Query(5, ge=1, le=nucleo.N_MAX)) -> list[dict]:
    """Verified question → answer pairs close to the question, with provenance."""
    return nucleo.buscar_pares(q, nota, n)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=os.environ.get("CEREBRO_HOST", "127.0.0.1"), port=int(os.environ.get("CEREBRO_PORT", "8770")))
