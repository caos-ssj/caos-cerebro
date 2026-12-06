#!/usr/bin/env python3
"""revisar.py — quality gate of the brain: exits 1 if anything a reader or an agent relies on is broken.

Checks:
  1. every note has frontmatter with tipo, estado, fecha, dominio and resumen (the summary is what the search finds);
  2. every [[wikilink]] points to a note that exists in this repo;
  3. nothing that looks like a secret, an e-mail or the owner's private vault;
  4. every dataset pair is complete, unique, points to an existing note, and quotes at most CITA_MAX words;
  5. `indice.json` and `INDICE.md` match what `tools/manifiesto.py` would generate today.

    python3 tools/revisar.py
"""
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import manifiesto  # noqa: E402

CITA_MAX = 40
AJENAS = {".git", ".venv", ".pytest_cache", "__pycache__"}  # no son del repo
CAMPOS = ("tipo", "estado", "fecha", "dominio", "resumen")
CAMPOS_PAR = ("id", "pregunta", "respuesta", "nota", "verificacion")
ENLACE = re.compile(r"!?\[\[([^\]|#\\]+?)(?:#[^\]|\\]*)?(?:\\?\|[^\]]*)?\]\]")
PROHIBIDO = [
    (re.compile(r"\b(?:sk-|ghp_|gho_|github_pat_|glpat-|xoxb-|AKIA)[A-Za-z0-9_-]{16,}\b"), "API key"),
    (re.compile(r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b"), "Telegram bot token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}\b"), "e-mail"),
    (re.compile(r"Proyecto_caos-Privado"), "private vault"),
]


def notas() -> list[pathlib.Path]:
    return sorted((RAIZ / "conocimiento").rglob("*.md"))


def main() -> int:
    fallos: list[str] = []
    existentes = {p.relative_to(RAIZ).with_suffix("").as_posix() for p in notas()}

    for p in notas():
        rel = p.relative_to(RAIZ).as_posix()
        texto = p.read_text(encoding="utf-8")
        fm = manifiesto._frontmatter(texto)
        faltan = [c for c in CAMPOS if not fm.get(c, "").strip().strip('"')]
        if faltan:
            fallos.append(f"{rel}: frontmatter without {', '.join(faltan)}")
        for m in ENLACE.finditer(texto):
            if m.group(1).strip().removesuffix(".md") not in existentes:
                fallos.append(f"{rel}: broken link [[{m.group(1)}]]")

    textos = [p for p in RAIZ.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".jsonl", ".py"}
              and not set(p.relative_to(RAIZ).parts) & AJENAS and p.name != "revisar.py"]
    for p in textos:
        t = p.read_text(encoding="utf-8")
        for rx, etiqueta in PROHIBIDO:
            coincidencias = rx.finditer(t)
            if any(etiqueta != "e-mail" or m.group().lower() != "braynerssj26@gmail.com"
                   for m in coincidencias):
                fallos.append(f"{p.relative_to(RAIZ)}: looks like {etiqueta}")

    vistos: set[str] = set()
    for nombre in ("pares.jsonl", "pares-propios.jsonl"):
        for n, linea in enumerate((RAIZ / "dataset" / nombre).read_text(encoding="utf-8").splitlines(), 1):
            if not linea.strip():
                continue
            par = json.loads(linea)
            dónde = f"dataset/{nombre}:{n}"
            faltan = [c for c in CAMPOS_PAR if not par.get(c)]
            if faltan:
                fallos.append(f"{dónde}: pair without {', '.join(faltan)}")
            if par.get("id") in vistos:
                fallos.append(f"{dónde}: duplicated id {par.get('id')}")
            vistos.add(par.get("id"))
            if par.get("nota") and par["nota"] not in existentes:
                fallos.append(f"{dónde}: note not found {par['nota']}")
            if par.get("cita") and len(par["cita"].split()) > CITA_MAX + 1:  # +1: the «[…]» of a trimmed quote
                fallos.append(f"{dónde}: quote longer than {CITA_MAX} words")

    md, js = manifiesto.construir(RAIZ)
    for nombre, esperado in ((manifiesto.NOMBRE_MD, md), (manifiesto.NOMBRE_JSON, js)):
        p = RAIZ / nombre
        if not p.exists() or p.read_text(encoding="utf-8") != esperado:
            fallos.append(f"{nombre} is stale: run `python3 tools/manifiesto.py`")

    for f in fallos:
        print(f"  ✗ {f}")
    pares = len(vistos)
    print(f"  {'✗' if fallos else '✓'} {len(notas())} notes · {pares} pairs · {len(fallos)} problems")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
