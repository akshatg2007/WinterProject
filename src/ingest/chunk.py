"""Chunking: split extracted text into chunks with stable ids and source metadata.

YOU WRITE THIS (core piece).

Things to decide:
- Chunk record shape, e.g. {"id", "text", "source", "page"}. Ids must be stable
  across runs, because evals/questions.jsonl refers to them.
- Fixed-size chunking first (size + overlap from the config), heading-based later.
- Where chunks are saved (e.g. data/processed/chunks.jsonl).
"""
