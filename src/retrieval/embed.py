"""Embeddings: turn chunk texts and queries into vectors.

Model name comes from config["embedding"]["model"]. Vectors are L2-normalized, so a dot
product between two of them is their cosine similarity.
"""

import numpy as np
from sentence_transformers import SentenceTransformer


def load_model(name: str) -> SentenceTransformer:
    """Load the embedding model (downloaded the first time, then cached).

    Uses the GPU if PyTorch can see one, else the CPU.
    """
    return SentenceTransformer(name)


def embed_texts(
    model: SentenceTransformer,
    texts: list[str],
    batch_size: int = 64,
    show_progress: bool = False,
) -> np.ndarray:
    """Embed texts as a (len(texts), dim) float32 array of L2-normalized rows."""
    vectors = model.encode(
        texts,
        batch_size=batch_size,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=show_progress,
    )
    return np.asarray(vectors, dtype=np.float32)
