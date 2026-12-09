# Winter Study Assistant

A study assistant over my course notes and slides, exposed as an MCP server.
Built to learn context engineering and evals. See `Winter AI Project.md` for the plan.

## Setup

```bash
uv sync
cp .env.example .env   # then add API keys
```

## Usage

```bash
uv run python -m src.ingest.extract          # data/raw -> data/processed
uv run python evals/run_evals.py --config baseline
uv run python -m src.server                  # MCP server (Week 3)
uv run pytest
```

## Layout

```
configs/           # one YAML per experiment
data/raw/          # original notes and slides (not committed)
data/transcribed/  # transcriptions of image-only PDFs (committed)
data/processed/    # extracted text and chunks (not committed)
src/ingest/        # extraction and chunking
src/retrieval/     # embeddings, vector store, search
src/server/        # MCP server
evals/             # eval questions, metrics, runner
results/           # one results file per experiment
tests/
```
