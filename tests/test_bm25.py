from src.retrieval.bm25 import BM25Index, tokenize


def test_tokenize_lowercases_and_drops_punctuation() -> None:
    assert tokenize("The TLB caches page-table entries (PTEs)!") == [
        "the", "tlb", "caches", "page", "table", "entries", "ptes",
    ]
    assert tokenize("$P(A \\mid B)$ = 0.5") == ["p", "a", "mid", "b", "0", "5"]


TEXTS = [
    "the scheduler picks the next process to run",
    "the tlb caches translations from virtual to physical addresses",
    "bayes theorem relates conditional probabilities",
    "a page table maps virtual pages to physical frames",
]


def test_exact_rare_term_ranks_first() -> None:
    index = BM25Index(TEXTS)
    assert index.search("what does the TLB do", 2)[0][0] == 1


def test_rows_without_shared_words_are_left_out() -> None:
    index = BM25Index(TEXTS)
    hits = index.search("bayes", 10)
    assert [row for row, _ in hits] == [2]


def test_empty_query_and_zero_k() -> None:
    index = BM25Index(TEXTS)
    assert index.search("?!", 5) == []
    assert index.search("tlb", 0) == []


def test_scores_are_descending() -> None:
    hits = BM25Index(TEXTS).search("virtual physical page table", 4)
    scores = [s for _, s in hits]
    assert scores == sorted(scores, reverse=True)
    assert hits[0][0] == 3
