# CLAUDE.md

## Project
A study assistant over my course notes and slides, exposed as an **MCP server**.
The goal is to learn **context engineering** and **evals**: improve what the model sees, one change at a time, and measure whether each change helped.

Full plan and week-by-week schedule: `Winter AI Project.md` (read it when you need the bigger picture).

## Learning mode (important)
This is a learning project. I want to understand the system, not just have it working.
- **You write all the code**, including the core pieces (retrieval pipeline, eval metrics, MCP tools). I make the decisions.
- **Bring me the decisions:** when there are real alternatives (an algorithm, a model, a trade-off), lay out the options with a recommendation and let me choose. Don't ask about things with an obvious default.
- Explain what each core piece does and why, briefly, so I understand the system.
- When you suggest a technique, briefly explain *why* it should help and how we'll measure it.
- Use LaTeX for any math.

## Stack
- Python 3.11+, managed with `uv` (or venv + pip)
- MCP: official Python SDK / FastMCP
- Embeddings: small local model (sentence-transformers) or an API
- Vector store: FAISS or Chroma
- Keyword search: BM25 (`rank_bm25`)
- LLM for generation and judging: API free tiers (Gemini / Groq / OpenRouter). Keys go in `.env`, never committed.
- Machine: Windows laptop, RTX 2050 with 4 GB VRAM, 16 GB RAM. Prefer WSL2. Don't plan around running large local models.

## Planned layout
```
data/raw/          # original notes and slides (not committed if large)
data/processed/    # extracted text and chunks
src/ingest/        # loading and chunking
src/retrieval/     # embeddings, vector store, hybrid search, reranking
src/server/        # MCP server (tools, resources, prompts)
evals/questions.jsonl   # eval set: question, expected answer, source chunk ids
evals/run_evals.py      # runs metrics and writes results
results/           # one results file per experiment
```

## Evals: the core habit
- **Change one thing at a time**, rerun the evals, compare with the previous run.
- **Retrieval metric:** recall@k, plus MRR if useful.
- **Answer quality:** faithfulness, correctness and relevance, graded by an LLM-as-judge with a fixed rubric.
- Log every experiment to `results/` with: config, date, metrics, short notes.
- Never claim an improvement without an eval run that shows it.

## Conventions
- Keep configs (chunk size, k, model names) in one config file, not hard-coded.
- Small, readable functions with type hints. No heavy frameworks (LangChain etc.) unless I decide to add one.
- Commit after each working step with a clear message.

## Commands
(Fill in as the project grows.)
- Extract text from data/raw + data/transcribed into data/processed: `python -m src.ingest.extract`
- Chunk data/processed into chunks.jsonl: `python -m src.ingest.chunk --config <name>`
- Run tests: `pytest`
- Build + check the eval set (edit `evals/questions.md`): `python evals/build_questions.py`
- Check an existing questions JSONL: `python evals/check_questions.py [--questions <file>]`
- Find pages that mention terms (for eval sources): `python evals/find_sources.py <terms...> [--in <folder>] [--chunks <file>]`
- Sample chunks to draft questions from: `python evals/sample_chunks.py --in <folder> --n 20 [--seed 1]`
- Build the vector index (after chunking): `python -m src.retrieval.build --config <name>`
- Run evals: `python evals/run_evals.py --config <name> --notes "..."`
- Compare two runs (config names or result files): `python evals/compare_results.py <old> <new>`
- Pool unlabelled top-ranked pages for label review: `python evals/pool_candidates.py [--depth 3]` (writes `evals/pool/candidates.md`)
- Start MCP server: `python -m src.server`
- Inspect server: `npx @modelcontextprotocol/inspector`

## Current status
Week 1: baseline RAG and eval set. (Update this line each week.)
- Data processing done: all courses (OSN, Science, PnS) extract to `data/processed/` as one `.txt` per lecture with `[page N]` markers.
  PnS lectures 5–24 come from transcriptions in `data/transcribed/pns/` (lectures 7–8 include the handwritten notes), which override the raw PDFs.
- Chunking done: `src/ingest/chunk.py` (strategies `page` and `fixed`, per-folder `overrides` in the config) writes `data/processed/chunks.jsonl`.
  Baseline: `page` for slides, `fixed` 800/100 for `osn/book/`. Experiment `fixed_all`: `fixed` for slides too.
  Eval sources are page labels (`<source>#p<page>`); a chunk is a hit if its `pages` covers a labelled page.
- Eval set drafted: 60 questions in `evals/questions.md` (20 per course; OSN/Science drafted from sampled chunks, need review).
- Eval set built (`evals/questions.jsonl`); textbook moved to `osn/book/`.
- Dense retrieval (MiniLM + FAISS) and retrieval evals done. First runs: baseline R@1 0.56 / MRR 0.69 / R@10 0.98; fixed_all R@1 0.65 / MRR 0.76 (but its chunks span 2-3 slides; compare at equal `avg_chars@k`). Decision: keep baseline as the base.
- `rerank` (ms-marco cross-encoder over dense top 20): 14 better / 13 worse, R@1 flat: no gain, kept off. fixed_all retrieves ~16% less text than baseline at better R@1, so **fixed_all is the new base**.
- `bge_small` (fixed_all + bge-small): 12 better / 11 worse, MRR equal (Science better, OSN/PnS worse): tie, **keep MiniLM**.
- All runs put the right lecture first 83% of the time and differ only on the page: labels likely too narrow.
- Labels expanded by pooling: 275 candidate pages read, 38 added to 22 questions (`evals/pool/added_labels.md`).
- Expanded labels, R@1 / MRR / chars@5: baseline 0.69 / 0.78 / 3397, fixed_all 0.76 / 0.85 / 2863, rerank 0.69 / 0.81, bge_small 0.78 / 0.86 (10 better / 8 worse vs fixed_all: tie, **keep MiniLM**). fixed_all confirmed as base.
- Hybrid search added (`method: bm25 | hybrid`; BM25 + RRF, `retrieval.hybrid` in config). Configs `bm25` (diagnostic) and `hybrid` differ from fixed_all only in method.
- `bm25` alone: R@1 0.50 / MRR 0.66 (4 misses). `hybrid`: R@1 0.67 / MRR 0.78, 4 better / 10 worse vs fixed_all (PnS formula questions hurt most): **worse, keep vector**.
