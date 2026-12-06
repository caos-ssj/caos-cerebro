# caos-cerebro · [English](README.md) · [Español](README.es.md)

AI QA & Agent Evaluation Engineer — part of Proyecto CAOS (personal projects and demos, not client deployments).

A public knowledge base with search and MCP access.

## Links

[Portfolio](https://yqx.dnx.mybluehost.me/portfolio/) · [Email](mailto:braynerssj26@gmail.com) · [WhatsApp](https://wa.me/573219253256) · [LinkedIn](https://www.linkedin.com/in/brayner-jaime/) · [GitLab](https://gitlab.com/braynerssj26/caos-cerebro)

Project memory kept in plain files, outside any model, so an agent or a web chat can pick up the work whichever model
it runs. This repo is its public knowledge base, in Spanish: **83 notes** (technical cards on n8n, MCP, RAG and
agent prompts; notes and syntheses on AI businesses, selling and habits, from 25 sources), **199 question → answer
pairs** with their provenance, and the search tool an agent runs *before* opening any file.

Built by [Brayner Jaime](https://yqx.dnx.mybluehost.me/portfolio) as the working memory of the coding agents of
caos automation studio; this repo is the public product of that brain, without the workshop around it.

## How it is used
1. **The brain stores** verified knowledge in Markdown, with no dependency on one tool or provider.
2. **Free models produce volume:** research, experiments and sessions. What they write is saved as a draft,
   marked with the model that wrote it and `revision: pendiente`.
3. **A paid model reviews** what was saved, approves or corrects it, and records what was wrong so it can become a rule
   or a gap.

The author runs this on a private vault; the marks started on 2026-11-05 and the notes in this repo do not carry them. The
retrieval below is measured.

## Why the search exists
An agent that has to find something in a folder of notes reads files until it finds it, and pays for every file in
context. Here every note carries a one-line `resumen:` that says **which question the note answers**.
`tools/manifiesto.py` turns those summaries into `indice.json`, and `tools/buscar.py` ranks the notes with that index
plus BM25 over the full text, in a few milliseconds, so the agent opens one note instead of the corpus.

## Quickstart
Python 3.10+. The search, index, eval and quality gate use only the standard library; the MCP server and the
HTTP API need `make venv`.

```bash
git clone https://gitlab.com/braynerssj26/caos-cerebro.git && cd caos-cerebro
python3 tools/buscar.py "¿cómo vender sin presionar?"   # top 3 notes with their summary
make eval                                                # reproduces the table below
make check                                               # quality gate: exits 1 if anything is broken
```

## Measured
Every question of the dataset is asked to the search, and the answer counts only if the note that pair cites comes
back. The table is written by `tools/evaluar.py`; nothing here is typed by hand.

<!-- eval:inicio -->
Measured 2026-11-10 on 188 questions over 83 notes (601.2 kB of Markdown).

| Ranking | Right note first (hit@1) | Right note in top 3 (hit@3) | Agent reads per question | Tool loads | Time per question |
|---|---|---|---|---|---|
| **Hybrid: BM25 + summary index** (default) | 167/188 (89 %) | 186/188 (99 %) | 15.1 kB (~3,864 tokens) | 601.2 kB, once | 5.3 ms |
| Summary index only | 95/188 (51 %) | 151/188 (80 %) | 17.9 kB (~4,571 tokens) | 64.6 kB | 5.2 ms |
| Full-text word overlap | 126/188 (67 %) | 166/188 (88 %) | 20.1 kB (~5,137 tokens) | 601.2 kB, every question | 92.8 ms |
<!-- eval:fin -->

**What it says:** ranking by the one-line summaries alone keeps the tool light, but on these questions it finds the
right note first only half the time. Adding BM25 over each note's full text fixed most of the misses, so the hybrid is
the default here. The same change made the private working vault's own retrieval tests worse (19/20 first-hit on its
regression set instead of 20/20, and 14/16 in the top 3 on its paraphrased set instead of 16/16), so that vault keeps
the summary-only mode: each collection uses the mode its own eval proves better. The weight between the two signals was picked on these same questions; values from 0.5 to 2 score
within three questions of each other.

## What is inside
| Path | What it holds |
|---|---|
| `conocimiento/Fichas/` | Technical cards: n8n, JavaScript for n8n, MCP, WeKnora (RAG), agent system prompts, agent skills, agentic e2e testing |
| `conocimiento/Notas/` | One note per video, podcast or article: context, key ideas with timestamps, short verified quotes, critique, what applies |
| `conocimiento/Apuntes/` | Shorter notes from sources without a kept transcript |
| `conocimiento/Fuentes/` | One card per author or channel |
| `conocimiento/Sintesis/` | One synthesis per theme (axis), built once a theme has enough pairs from two or more sources |
| `conocimiento/Criterio/` | The author's own positions on the same themes, labeled as opinion |
| `dataset/pares.jsonl` | 188 verified pairs: question, answer, the note, anchor, timestamp, quote (≤ 40 words), video link, grade |
| `dataset/pares-propios.jsonl` | 11 pairs answered by the author (opinion, first person) |
| `indice.json` · `INDICE.md` | The machine index, generated by `tools/manifiesto.py` |
| `tools/` | `buscar.py` (search) · `manifiesto.py` (index) · `evaluar.py` (retrieval eval) · `revisar.py` (quality gate) · `nucleo.py` (shared core) · `servidor_mcp.py` (MCP server) · `api.py` (HTTP API) |
| `tests/` | pytest: the core, the API and the MCP server (in-process and over stdio) |

**Provenance grades** (`verificacion` in each pair) decide how a pair can be used:

| Grade | What backs it | Public use |
|---|---|---|
| `verbatim` | The source said it, literally, at a findable minute | quote, with link and minute |
| `fuente-primaria` | Confirmed in the official source | state it, with the link |
| `transcripcion` | In the transcript, without a clean passage | paraphrase, marked as such |
| `nota-propia` | The author's own criterion | first person only |

## Using it from an agent (MCP)
`tools/servidor_mcp.py` exposes three read-only tools over stdio: `buscar_notas` (the notes that answer a question),
`leer_nota` (one note in full, only inside `conocimiento/`) and `buscar_pares` (verified Q&A pairs with provenance).
The server's instructions tell the agent the same rules as [`AGENTS.md`](AGENTS.md): search first, open the first note,
stop when it answers, cite it, and say so when the brain has no answer.

```bash
make venv                                    # .venv with the MCP SDK, FastAPI and pytest (requirements.txt)
claude mcp add caos-cerebro -- "$PWD/.venv/bin/python" "$PWD/tools/servidor_mcp.py"     # Claude Code
```
Claude Desktop (`claude_desktop_config.json`) and opencode (`opencode.json`), with absolute paths:
```json
{ "mcpServers": { "caos-cerebro": { "command": "/path/to/caos-cerebro/.venv/bin/python",
                                    "args": ["/path/to/caos-cerebro/tools/servidor_mcp.py"] } } }
```
```json
{ "mcp": { "caos-cerebro": { "type": "local", "enabled": true,
           "command": ["/path/to/caos-cerebro/.venv/bin/python", "/path/to/caos-cerebro/tools/servidor_mcp.py"] } } }
```

## HTTP API
For apps that are not agents (a chatbot, a dashboard, a script). Same core, read-only, bound to `127.0.0.1`:
```bash
make api                                     # http://127.0.0.1:8770/docs
curl 'http://127.0.0.1:8770/search?q=vender%20sin%20presionar&n=3'
```
`GET /search?q=&n=` · `GET /note?ruta=` · `GET /pairs?q=&nota=&n=` · `GET /health`

The CLI, the MCP server and the API share one core (`tools/nucleo.py`), and a test checks that it ranks exactly like
the search the eval measures: `make test` (23 tests, including one that launches the MCP server over stdio like an agent).

## How this repo is made
It is generated from a private Obsidian vault by an export script that keeps only the knowledge, rewrites links to the
published notes, drops list items that point to internal notes, trims quotes to 40 words, redacts e-mails and personal
paths, and aborts if anything looks like a secret. **Full transcripts are not included**: they are third-party
content, so every pair links to the video and the minute instead. Do not edit `conocimiento/`, `dataset/`,
`indice.json` or `INDICE.md` by hand: they are regenerated.

## Limits
- The content is in Spanish (code and docs in English).
- The eval questions were written together with the pairs, so they often name the author; they are a regression test,
  not an adversarial benchmark.
- Notes summarize their sources as of their dates; figures from a source are the source's claims, marked as such.

## License
Code under the [MIT License](LICENSE); the author's knowledge content under [CC BY 4.0](LICENSE-CONTENT.md). Quotes
from third-party sources remain their authors' and are included only as short, attributed quotations.

---

*Personal project; test data; not a client deployment.*
