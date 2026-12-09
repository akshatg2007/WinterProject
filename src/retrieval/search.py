"""Search entry point: query -> top-k chunks. Later: BM25, hybrid (RRF), reranking.

YOU WRITE THIS (core piece). Method and k come from config["retrieval"].
"""

from typing import Any


class Retriever:
    """Holds what a search needs (model, index, chunks by id) so it loads only once.

    Both run_evals.py and the MCP server use this, so they search the same way.
    """

    def __init__(self, config: dict[str, Any]) -> None:
        """Load the embedding model, the index from paths.index_dir, and the chunks
        from paths.chunks (as a dict: chunk id -> chunk)."""
        raise NotImplementedError

    def search(self, query: str, k: int | None = None) -> list[dict[str, Any]]:
        """Return the top-k chunks for query, best first.

        Each result is the chunk dict (id, text, source, page, pages) plus a "score".
        k defaults to config["retrieval"]["k"].
        """
        raise NotImplementedError
