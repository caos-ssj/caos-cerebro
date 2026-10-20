#!/usr/bin/env python3
"""evaluar.py — does the search find the note that answers each question, and how much does it read?

Queries come from `evals/consultas.jsonl`: one per verified pair of the dataset (the pair's question → the note that
pair cites). The questions were written when each pair was created, not tuned to the search index.

Two ways to rank the notes are compared, and in both the agent opens the top results in order and stops at the right
one (that is what it reads into its context):
  · index — `tools/buscar.py` over `indice.json` (one row per note with a one-line summary of the question it answers);
            the tool loads only the index.
  · full-text scan — score every note by its whole text; the tool has to load the whole corpus on every question.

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

    idx = {"hit1": 0, "hit3": 0, "bytes": 0, "s": 0.0}
    txt = {"hit1": 0, "hit3": 0, "bytes": 0, "s": 0.0}
    fallos = []
    for c in consultas:
        t0 = time.perf_counter()
        top = [r["ruta"] for r, _ in buscar.rank(c["pregunta"], buscar.cargar(RAIZ))[:3]]
        idx["s"] += time.perf_counter() - t0
        esperada = c["nota"] if c["nota"].endswith(".md") else c["nota"] + ".md"
        idx["hit1"] += top[:1] == [esperada]
        idx["hit3"] += esperada in top
        for ruta in top:  # abre en orden y para al acertar
            idx["bytes"] += tamaño[ruta]
            if ruta == esperada:
                break
        if esperada not in top:
            fallos.append({"id": c["id"], "pregunta": c["pregunta"], "esperada": esperada, "top": top})
        t0 = time.perf_counter()
        textos_ahora = {r["ruta"]: buscar.raíces((RAIZ / r["ruta"]).read_text(encoding="utf-8")) for r in registros}
        top_txt = rank_texto_completo(c["pregunta"], textos_ahora)[:3]
        txt["s"] += time.perf_counter() - t0
        txt["hit1"] += top_txt[:1] == [esperada]
        txt["hit3"] += esperada in top_txt
        for ruta in top_txt:
            txt["bytes"] += tamaño[ruta]
            if ruta == esperada:
                break

    n = len(consultas)
    return {
        "fecha": datetime.date.today().isoformat(),
        "consultas": n,
        "notas": len(registros),
        "corpus_kb": round(corpus / 1024, 1),
        "indice_kb": round((RAIZ / buscar.MANIFIESTO).stat().st_size / 1024, 1),
        "indice": {"hit1": idx["hit1"], "hit3": idx["hit3"],
                   "kb_por_consulta": round(idx["bytes"] / n / 1024, 1),
                   "tokens_por_consulta": round(idx["bytes"] / n / 4),
                   "ms_por_consulta": round(1000 * idx["s"] / n, 1)},
        "texto_completo": {"hit1": txt["hit1"], "hit3": txt["hit3"],
                           "kb_por_consulta": round(txt["bytes"] / n / 1024, 1),
                           "tokens_por_consulta": round(txt["bytes"] / n / 4),
                           "ms_por_consulta": round(1000 * txt["s"] / n, 1)},
        "fallos": fallos,
    }


def tabla(m: dict) -> str:
    n, i, t = m["consultas"], m["indice"], m["texto_completo"]
    pct = lambda x: f"{x}/{n} ({100 * x / n:.0f} %)"  # noqa: E731
    return "\n".join([
        f"Measured {m['fecha']} on {n} questions over {m['notas']} notes ({m['corpus_kb']} kB of Markdown).",
        "",
        "| Ranking | Right note first (hit@1) | Right note in top 3 (hit@3) | Agent reads per question | "
        "Tool loads per question | Time |",
        "|---|---|---|---|---|---|",
        f"| Index search (`buscar.py`) | {pct(i['hit1'])} | {pct(i['hit3'])} | "
        f"{i['kb_por_consulta']} kB (~{i['tokens_por_consulta']:,} tokens) | {m['indice_kb']} kB | "
        f"{i['ms_por_consulta']} ms |",
        f"| Full-text scan | {pct(t['hit1'])} | {pct(t['hit3'])} | "
        f"{t['kb_por_consulta']} kB (~{t['tokens_por_consulta']:,} tokens) | {m['corpus_kb']} kB | "
        f"{t['ms_por_consulta']} ms |",
    ])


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
