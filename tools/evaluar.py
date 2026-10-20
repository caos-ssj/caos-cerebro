#!/usr/bin/env python3
"""evaluar.py — does the search find the note that answers each question, and how much does it read?

Queries come from `evals/consultas.jsonl`: one per verified pair of the dataset (the pair's question → the note that
pair cites). The questions were written when each pair was created, not tuned to the search index.

Three ways to rank the notes are compared; in all of them the agent opens the top results in order and stops at the
right one (that is what it reads into its context):
  · hybrid (default) — `tools/buscar.py`: BM25 over each note's full text plus the overlap with its summary.
  · summary index — the same tool in mode «resumen»: only `indice.json`, one row per note with the question it answers.
  · full-text overlap — shared word roots with each note's whole text, re-reading the corpus on every question.

    python3 tools/evaluar.py            # prints the table, writes evals/resultado.json and the README block
    python3 tools/evaluar.py --fallos   # also lists the questions the index misses
"""
import argparse
import datetime
import time
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import buscar  # noqa: E402  (the same search the agents use)

CONSULTAS = RAIZ / "evals" / "consultas.jsonl"
RESULTADO = RAIZ / "evals" / "resultado.json"
README = RAIZ / "README.md"
MARCA = re.compile(r"(<!-- eval:inicio -->\n).*?(<!-- eval:fin -->)", re.S)


def rank_texto_completo(consulta: str, textos: dict[str, set[str]]) -> list[str]:
    q = buscar.raíces(consulta)
    filas = [(len(q & r), ruta) for ruta, r in textos.items() if q & r]
    filas.sort(key=lambda f: (-f[0], len(f[1]), f[1]))
    return [ruta for _, ruta in filas]


def medir() -> dict:
    registros = buscar.cargar(RAIZ)
    consultas = [json.loads(l) for l in CONSULTAS.read_text(encoding="utf-8").splitlines() if l.strip()]
    tamaño = {r["ruta"]: (RAIZ / r["ruta"]).stat().st_size for r in registros}
    corpus = sum(tamaño.values())

    def texto_completo(q: str) -> list[str]:  # relee el corpus en cada pregunta: es lo que cuesta este método
        textos = {r["ruta"]: buscar.raíces((RAIZ / r["ruta"]).read_text(encoding="utf-8")) for r in registros}
        return rank_texto_completo(q, textos)

    métodos = {
        "hibrido": lambda q: [r["ruta"] for r, _ in buscar.rank(q, registros, "hibrido", RAIZ)],
        "indice": lambda q: [r["ruta"] for r, _ in buscar.rank(q, registros, "resumen", RAIZ)],
        "texto_completo": texto_completo,
    }
    salida = {"fecha": datetime.date.today().isoformat(), "consultas": len(consultas), "notas": len(registros),
              "corpus_kb": round(corpus / 1024, 1), "indice_kb": round((RAIZ / buscar.MANIFIESTO).stat().st_size / 1024, 1),
              "modo_por_defecto": buscar.MODO}
    fallos = []
    for nombre, ordenar in métodos.items():
        m = {"hit1": 0, "hit3": 0, "bytes": 0, "s": 0.0}
        for c in consultas:
            t0 = time.perf_counter()
            top = ordenar(c["pregunta"])[:3]
            m["s"] += time.perf_counter() - t0
            esperada = c["nota"] if c["nota"].endswith(".md") else c["nota"] + ".md"
            m["hit1"] += top[:1] == [esperada]
            m["hit3"] += esperada in top
            for ruta in top:  # abre en orden y para al acertar
                m["bytes"] += tamaño[ruta]
                if ruta == esperada:
                    break
            if nombre == buscar.MODO and esperada not in top:
                fallos.append({"id": c["id"], "pregunta": c["pregunta"], "esperada": esperada, "top": top})
        n = len(consultas)
        salida[nombre] = {"hit1": m["hit1"], "hit3": m["hit3"], "kb_por_consulta": round(m["bytes"] / n / 1024, 1),
                          "tokens_por_consulta": round(m["bytes"] / n / 4), "ms_por_consulta": round(1000 * m["s"] / n, 1)}
    salida["fallos"] = fallos
    return salida


def tabla(m: dict) -> str:
    n = m["consultas"]
    pct = lambda x: f"{x}/{n} ({100 * x / n:.0f} %)"  # noqa: E731
    filas = [("hibrido", "**Hybrid: BM25 + summary index** (default)", f"{m['corpus_kb']} kB, once"),
             ("indice", "Summary index only", f"{m['indice_kb']} kB"),
             ("texto_completo", "Full-text word overlap", f"{m['corpus_kb']} kB, every question")]
    líneas = [f"Measured {m['fecha']} on {n} questions over {m['notas']} notes ({m['corpus_kb']} kB of Markdown).", "",
              "| Ranking | Right note first (hit@1) | Right note in top 3 (hit@3) | Agent reads per question | "
              "Tool loads | Time per question |", "|---|---|---|---|---|---|"]
    for clave, nombre, carga in filas:
        x = m[clave]
        líneas.append(f"| {nombre} | {pct(x['hit1'])} | {pct(x['hit3'])} | {x['kb_por_consulta']} kB "
                      f"(~{x['tokens_por_consulta']:,} tokens) | {carga} | {x['ms_por_consulta']} ms |")
    return "\n".join(líneas)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fallos", action="store_true", help="list the questions the index misses")
    a = ap.parse_args()
    m = medir()
    print(tabla(m))
    if a.fallos:
        for f in m["fallos"]:
            print(f"\n{f['id']}: {f['pregunta']}\n  expected {f['esperada']}\n  got      {f['top']}")
    RESULTADO.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if README.exists():
        texto = README.read_text(encoding="utf-8")
        nuevo = MARCA.sub(lambda x: x.group(1) + tabla(m) + "\n" + x.group(2), texto)
        if nuevo != texto:
            README.write_text(nuevo, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
