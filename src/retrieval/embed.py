"""Embeddings: turn chunk texts and queries into vectors.

YOU WRITE THIS (core piece). Model name comes from config["embedding"]["model"].
"""

import numpy as np
from sentence_transformers import SentenceTransformer


def load_model(name: str) -> SentenceTransformer:
    """Load the embedding model (downloads it the first time, then it's cached)."""
    raise NotImplementedError


def embed_texts(model: SentenceTransformer, texts: list[str], batch_size: int = 64) -> np.ndarray:
    """Embed texts as a (len(texts), dim) float32 array of L2-normalized rows.

    Normalized rows make the dot product equal cosine similarity, so the index can use
    plain inner-product search. Hint: model.encode(...) has a normalize_embeddings flag.
    """
    raise NotImplementedError
