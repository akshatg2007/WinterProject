"""Vector store: build, save and load the FAISS index, and search it.

Index location comes from config["paths"]["index_dir"]. Row i of the index is the chunk
whose id is chunk_ids[i]; save_index and load_index keep the two together.
"""

import json
from pathlib import Path

import faiss
import numpy as np

INDEX_FILE = "index.faiss"
IDS_FILE = "chunk_ids.json"


def build_index(vectors: np.ndarray) -> faiss.Index:
    """Exact inner-product index (cosine similarity, since the vectors are normalized)."""
    vectors = np.ascontiguousarray(vectors, dtype=np.float32)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index


def save_index(index: faiss.Index, chunk_ids: list[str], index_dir: Path) -> None:
    """Write index.faiss and chunk_ids.json into index_dir."""
    if index.ntotal != len(chunk_ids):
        raise ValueError(f"Index has {index.ntotal} vectors but {len(chunk_ids)} chunk ids")
    index_dir.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(index_dir / INDEX_FILE))
    (index_dir / IDS_FILE).write_text(json.dumps(chunk_ids), encoding="utf-8")


def load_index(index_dir: Path) -> tuple[faiss.Index, list[str]]:
    """Load what save_index wrote."""
    index_path = index_dir / INDEX_FILE
    if not index_path.exists():
        raise FileNotFoundError(
            f"No index at {index_dir}. Build it: python -m src.retrieval.build --config <name>"
        )
    index = faiss.read_index(str(index_path))
    chunk_ids = json.loads((index_dir / IDS_FILE).read_text(encoding="utf-8"))
    if index.ntotal != len(chunk_ids):
        raise ValueError(f"{index_dir} is inconsistent: rebuild the index")
    return index, chunk_ids


def search_index(index: faiss.Index, query_vector: np.ndarray, k: int) -> list[tuple[int, float]]:
    """Top-k (row, score) pairs, best first. query_vector has shape (dim,)."""
    query = np.ascontiguousarray(query_vector.reshape(1, -1), dtype=np.float32)
    scores, rows = index.search(query, min(k, index.ntotal))
    # FAISS pads with row -1 when it finds fewer than k results.
    return [(int(r), float(s)) for r, s in zip(rows[0], scores[0]) if r != -1]
