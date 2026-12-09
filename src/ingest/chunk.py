"""Chunking: split extracted text into chunks with stable ids and source metadata.

YOU WRITE THIS (core piece). The function signatures below are what
tests/test_chunk.py calls; change them if you prefer a different design, and
update the tests to match.

Usage: python -m src.ingest.chunk --config baseline

Input: data/processed/**/*.txt, one file per lecture, with "[page N]" or
"[slide N]" markers (see src/ingest/extract.py).
Output: one JSON object per line in config["paths"]["chunks"].

Chunk record (a dict):
    id      stable across runs, unique across all files, e.g. "pns/PnS_Lecture_8#p32".
            evals/questions.jsonl refers to these, so changing the format
            invalidates the eval labels.
    text    the chunk text (what gets embedded)
    source  file path relative to processed_dir, without suffix, e.g. "pns/PnS_Lecture_8"
    page    page/slide number the chunk starts on (int)

Config: config["chunking"] (strategy, chunk_size, chunk_overlap, min_chars, prepend_title).
"""

import argparse
from pathlib import Path
from typing import Any

from src.config import load_config


def chunk_document(text: str, source: str, chunking: dict[str, Any]) -> list[dict[str, Any]]:
    """Split one extracted document into chunk records.

    text: contents of one processed .txt file.
    source: the file's path relative to processed_dir, without suffix.
    chunking: the config["chunking"] section.
    """
    raise NotImplementedError


def chunk_all(processed_dir: Path, out_path: Path, chunking: dict[str, Any]) -> int:
    """Chunk every .txt under processed_dir, write JSONL to out_path, return the chunk count."""
    raise NotImplementedError


def main() -> None:
    parser = argparse.ArgumentParser(description="Chunk data/processed into a JSONL file")
    parser.add_argument("--config", default="baseline", help="name of configs/<name>.yaml")
    args = parser.parse_args()
    config = load_config(args.config)
    paths = config["paths"]
    count = chunk_all(Path(paths["processed_dir"]), Path(paths["chunks"]), config["chunking"])
    print(f"Wrote {count} chunks to {paths['chunks']}")


if __name__ == "__main__":
    main()
