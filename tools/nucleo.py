#!/usr/bin/env python3
"""nucleo.py — the brain's core: the functions the CLI, the MCP server and the HTTP API share.

Standard library only. Three operations, all read-only:
  · buscar_notas(pregunta, n)        the notes most likely to answer a question (the same ranking as buscar.py)
  · leer_nota(ruta)                  the full text of one note, only inside conocimiento/
  · buscar_pares(pregunta, nota, n)  the dataset's question → answer pairs closest to a question, with provenance

    python3 tools/nucleo.py "¿cómo vender sin presionar?"     # quick check: notes and pairs as JSON
"""
from __future__ import annotations

import json
import pathlib
import sys
from functools import lru_cache

RAIZ = pathlib.Path(__file__).resolve().parents[1]
CONOCIMIENTO = RAIZ / "conocimiento"
PARES = (RAIZ / "dataset" / "pares.jsonl", RAIZ / "dataset" / "pares-propios.jsonl")
sys.path.insert(0, str(RAIZ / "tools"))
import buscar  # noqa: E402  (the agents' search: same ranking everywhere)

N_MAX = 10


class RutaNoValida(ValueError):
    """The path is outside conocimiento/, is not a note, or does not exist."""


def _mtime(*rutas: pathlib.Path) -> float:
    return max(p.stat().st_mtime for p in rutas if p.exists())


@lru_cache(maxsize=4)
def _indice(_marca: float) -> list[dict]:
    return buscar.cargar(RAIZ)


@lru_cache(maxsize=4)
def _pares(_marca: float) -> list[dict]:
    filas = []
    for p in PARES:
        if p.exists():
            filas += [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    for f in filas:
        f["_raices"] = buscar.raíces(" ".join([f.get("pregunta", ""), f.get("respuesta", ""), " ".join(f.get("temas", []))]))
    return filas


def _limite(n: int) -> int:
    return max(1, min(int(n), N_MAX))


def buscar_notas(pregunta: str, n: int = 3) -> list[dict]:
    """The n notes most likely to answer the question, best first, with the summary that says what each answers."""
    registros = _indice(_mtime(RAIZ / buscar.MANIFIESTO))
    return [{"ruta": r["ruta"], "titulo": r["titulo"], "estado": r["estado"], "resumen": r["resumen"], "puntos": p}
            for r, p in buscar.rank(pregunta, registros)[:_limite(n)]]


def _resolver(ruta: str) -> pathlib.Path:
    limpia = ruta.strip().lstrip("/")
    if not limpia.endswith(".md"):
        limpia += ".md"
    destino = (RAIZ / limpia).resolve()
    if CONOCIMIENTO.resolve() not in destino.parents or not destino.is_file():
        raise RutaNoValida(f"no note at {ruta!r}: paths must be inside conocimiento/ and come from buscar_notas")
    return destino


def leer_nota(ruta: str) -> dict:
    """Full text of a note found with buscar_notas (path relative to the repo, with or without .md)."""
    p = _resolver(ruta)
    texto = p.read_text(encoding="utf-8")
    titulo = next((l[2:].strip() for l in texto.splitlines() if l.startswith("# ")), p.stem)
    return {"ruta": p.relative_to(RAIZ).as_posix(), "titulo": titulo, "texto": texto}


def buscar_pares(pregunta: str = "", nota: str = "", n: int = 5) -> list[dict]:
    """Dataset pairs closest to the question (shared word roots), optionally only those citing one note."""
    filas = _pares(_mtime(*PARES))
    if nota:
        objetivo = nota.strip().removesuffix(".md")
        filas = [f for f in filas if f.get("nota") == objetivo]
    q = buscar.raíces(pregunta)
    puntuadas = sorted(((len(q & f["_raices"]), f) for f in filas), key=lambda x: (-x[0], x[1]["id"]))
    elegidas = [f for p, f in puntuadas if p or not q][:_limite(n)]
    return [{k: v for k, v in f.items() if not k.startswith("_")} for f in elegidas]


def info() -> dict:
    """What this brain holds and how well its search did the last time the eval ran."""
    resultado = RAIZ / "evals" / "resultado.json"
    m = json.loads(resultado.read_text(encoding="utf-8")) if resultado.exists() else {}
    return {"notas": len(_indice(_mtime(RAIZ / buscar.MANIFIESTO))), "pares": len(_pares(_mtime(*PARES))),
            "eval": {k: m.get(k) for k in ("fecha", "consultas", "indice")} if m else None}


if __name__ == "__main__":
    pregunta = " ".join(sys.argv[1:]) or "¿cómo vender sin presionar?"
    print(json.dumps({"notas": buscar_notas(pregunta), "pares": buscar_pares(pregunta, n=2)}, ensure_ascii=False, indent=1))
