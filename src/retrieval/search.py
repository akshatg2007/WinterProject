"""Search entry point: query -> top-k chunks. Later: BM25, hybrid (RRF), reranking.

Method and k come from config["retrieval"]. Both run_evals.py and the MCP server use
Retriever, so they search exactly the same way.
"""

import json
from pathlib import Path
from typing import Any

from src.retrieval.embed import embed_texts, load_model
from src.retrieval.rerank import load_reranker, rerank
from src.retrieval.store import load_index, search_index

METHODS = {"vector"}


def load_chunks(path: Path) -> list[dict[str, Any]]:
    """Read a chunks JSONL file."""
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


class Retriever:
    """Loads the model, index and chunks once; then answers queries."""

    def __init__(self, config: dict[str, Any]) -> None:
        self.method = config["retrieval"]["method"]
        if self.method not in METHODS:
            raise ValueError(f"Unknown retrieval method {self.method!r}; available: {sorted(METHODS)}")
        self.default_k = config["retrieval"]["k"]
        self.query_prefix = config["embedding"].get("query_prefix", "")
        self.model = load_model(config["embedding"]["model"])
        self.index, self.chunk_ids = load_index(Path(config["paths"]["index_dir"]))
        chunks = {c["id"]: c for c in load_chunks(Path(config["paths"]["chunks"]))}
        missing = [cid for cid in self.chunk_ids if cid not in chunks]
        if missing:
            raise ValueError(
                f"{len(missing)} indexed chunks are not in {config['paths']['chunks']} "
                "(chunks changed since the index was built?): rebuild the index"
            )
        self.chunks = chunks

        rerank_config = config["retrieval"].get("rerank") or {}
        self.reranker = load_reranker(rerank_config["model"]) if rerank_config.get("enabled") else None
        self.rerank_candidates = rerank_config.get("candidates", 0)

    def search(self, query: str, k: int | None = None) -> list[dict[str, Any]]:
        """Top-k chunks for query, best first; each is the chunk dict plus "score".

        With reranking on, dense search fetches max(k, candidates) chunks and the
        cross-encoder picks the top k; "score" is then the cross-encoder score.
        """
        k = k or self.default_k
        n_dense = max(k, self.rerank_candidates) if self.reranker else k
        query_vector = embed_texts(self.model, [self.query_prefix + query])[0]
        hits = search_index(self.index, query_vector, n_dense)
        results = [{**self.chunks[self.chunk_ids[row]], "score": score} for row, score in hits]
        if self.reranker:
            results = rerank(self.reranker, query, results, k)
        return results
