"""Vector store: build, save and load the index (FAISS), and search it.

YOU WRITE THIS (core piece). Index location comes from config["paths"]["index_dir"].
"""

from pathlib import Path

import faiss
import numpy as np


def build_index(vectors: np.ndarray) -> faiss.Index:
    """Build an exact inner-product index (faiss.IndexFlatIP) holding these vectors.

    Row i of the index is row i of vectors, so it must line up with the chunk-id list.
    """
    raise NotImplementedError


def save_index(index: faiss.Index, chunk_ids: list[str], index_dir: Path) -> None:
    """Save the index and the row -> chunk id list (e.g. index.faiss + chunk_ids.json)."""
    raise NotImplementedError


def load_index(index_dir: Path) -> tuple[faiss.Index, list[str]]:
    """Load what save_index wrote."""
    raise NotImplementedError


def search_index(index: faiss.Index, query_vector: np.ndarray, k: int) -> list[tuple[int, float]]:
    """Return the top-k (row, score) pairs, best first.

    query_vector is one normalized vector of shape (dim,); FAISS wants shape (1, dim).
    """
    raise NotImplementedError
