"""Search entry point: query -> top-k chunks.

Methods (config["retrieval"]["method"]):
- vector: dense search (embedding model + FAISS)
- bm25:   keyword search
- hybrid: both, each fetching `hybrid.candidates` chunks, merged with Reciprocal Rank Fusion
Optional cross-encoder reranking (retrieval.rerank) then reorders the top candidates.

Both run_evals.py and the MCP server use Retriever, so they search exactly the same way.
"""

import json
from pathlib import Path
from typing import Any

from src.retrieval.bm25 import BM25Index
from src.retrieval.embed import embed_texts, load_model
from src.retrieval.fusion import DEFAULT_C, reciprocal_rank_fusion
from src.retrieval.rerank import load_reranker, rerank
from src.retrieval.store import load_index, search_index

METHODS = {"vector", "bm25", "hybrid"}


def load_chunks(path: Path) -> list[dict[str, Any]]:
    """Read a chunks JSONL file."""
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


class Retriever:
    """Loads the model, indexes and chunks once; then answers queries."""

    def __init__(self, config: dict[str, Any]) -> None:
        retrieval = config["retrieval"]
        self.method = retrieval["method"]
        if self.method not in METHODS:
            raise ValueError(f"Unknown retrieval method {self.method!r}; available: {sorted(METHODS)}")
        self.default_k = retrieval["k"]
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

        hybrid = retrieval.get("hybrid") or {}
        self.hybrid_candidates = hybrid.get("candidates", 50)
        self.rrf_c = hybrid.get("rrf_c", DEFAULT_C)
        # BM25 rows follow the FAISS rows, so both searches name chunks the same way.
        self.bm25 = (
            BM25Index([chunks[cid]["text"] for cid in self.chunk_ids])
            if self.method in {"bm25", "hybrid"}
            else None
        )

        rerank_config = retrieval.get("rerank") or {}
        self.reranker = load_reranker(rerank_config["model"]) if rerank_config.get("enabled") else None
        self.rerank_candidates = rerank_config.get("candidates", 0)

    def search(self, query: str, k: int | None = None) -> list[dict[str, Any]]:
        """Top-k chunks for query, best first; each is the chunk dict plus "score".

        "score" is the cosine (vector), the BM25 score (bm25) or the RRF score (hybrid);
        hybrid results also carry "vector_rank" and "bm25_rank" (None if not fetched).
        With reranking on, max(k, candidates) chunks are fetched and the cross-encoder
        picks the top k; "score" is then the cross-encoder score.
        """
        k = k or self.default_k
        n = max(k, self.rerank_candidates) if self.reranker else k
        if self.method == "vector":
            results = self._vector(query, n)
        elif self.method == "bm25":
            results = self._bm25(query, n)
        else:
            results = self._hybrid(query, n)
        if self.reranker:
            results = rerank(self.reranker, query, results, k)
        return results

    def _vector(self, query: str, n: int) -> list[dict[str, Any]]:
        return self._as_chunks(self._vector_rows(query, n))

    def _bm25(self, query: str, n: int) -> list[dict[str, Any]]:
        assert self.bm25 is not None
        return self._as_chunks(self.bm25.search(query, n))

    def _hybrid(self, query: str, n: int) -> list[dict[str, Any]]:
        depth = max(n, self.hybrid_candidates)
        vector_rows = [row for row, _ in self._vector_rows(query, depth)]
        assert self.bm25 is not None
        bm25_rows = [row for row, _ in self.bm25.search(query, depth)]
        fused = reciprocal_rank_fusion([vector_rows, bm25_rows], c=self.rrf_c)[:n]
        vector_rank = {row: i for i, row in enumerate(vector_rows, start=1)}
        bm25_rank = {row: i for i, row in enumerate(bm25_rows, start=1)}
        return [
            {
                **self.chunks[self.chunk_ids[row]],
                "score": score,
                "vector_rank": vector_rank.get(row),
                "bm25_rank": bm25_rank.get(row),
            }
            for row, score in fused
        ]

    def _vector_rows(self, query: str, n: int) -> list[tuple[int, float]]:
        query_vector = embed_texts(self.model, [self.query_prefix + query])[0]
        return search_index(self.index, query_vector, n)

    def _as_chunks(self, hits: list[tuple[int, float]]) -> list[dict[str, Any]]:
        return [{**self.chunks[self.chunk_ids[row]], "score": score} for row, score in hits]
