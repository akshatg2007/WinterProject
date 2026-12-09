"""Build the vector index for a config: embed every chunk and save the index.

Usage: python -m src.retrieval.build --config baseline
Rerun it whenever the chunks or the embedding model change.
"""

import argparse
import json
import time
from pathlib import Path

from src.config import load_config
from src.retrieval.embed import embed_texts, load_model
from src.retrieval.store import build_index, save_index


def load_chunks(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", required=True, help="name of configs/<name>.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    chunks = load_chunks(Path(config["paths"]["chunks"]))
    print(f"Embedding {len(chunks)} chunks with {config['embedding']['model']}")

    start = time.perf_counter()
    model = load_model(config["embedding"]["model"])
    vectors = embed_texts(model, [c["text"] for c in chunks])
    index = build_index(vectors)
    index_dir = Path(config["paths"]["index_dir"])
    save_index(index, [c["id"] for c in chunks], index_dir)
    print(f"Saved {index.ntotal} vectors (dim {vectors.shape[1]}) to {index_dir} "
          f"in {time.perf_counter() - start:.1f}s")


if __name__ == "__main__":
    main()
