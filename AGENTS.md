# AGENTS.md — how an agent uses this brain

The knowledge is in Spanish; questions can be asked in Spanish or English (the search matches word roots).

1. **Search before reading.** `python3 tools/buscar.py "<question>"` returns the 3 notes most likely to answer it, with
   their summary (~1 kB). Do not open files at random.
2. **Open the first result and stop as soon as it answers.** Open the second only if the first does not.
3. **Cite where the answer came from:** the note path; for a quote, the pair's `cita`, `enlace` and `marca_tiempo` in
   `dataset/pares.jsonl`.
4. **Respect the grade of each pair** (`verificacion`): `verbatim` can be quoted, `fuente-primaria` stated with its
   link, `transcripcion` only paraphrased, `nota-propia` only as the author's opinion.
5. **When no note answers, say so.** This brain does not fill gaps with general knowledge.
6. **Generated files are not edited:** `conocimiento/`, `dataset/`, `indice.json` and `INDICE.md` are regenerated from
   the source vault. Before handing anything over, `python3 tools/revisar.py` must pass.
