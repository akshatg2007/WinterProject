from evals.find_sources import search

CHUNKS = [
    {"id": "osn/L12#p3", "source": "osn/L12", "page": 3, "pages": [3], "text": "The TLB caches page table entries. TLB hit, TLB miss."},
    {"id": "osn/book/Ch19#c0004", "source": "osn/book/Ch19", "page": 5, "pages": [5, 6], "text": "A TLB is part of the MMU; on a miss the page table is walked."},
    {"id": "osn/L5#p2", "source": "osn/L5", "page": 2, "pages": [2], "text": "Round robin scheduling."},
]


def test_all_terms_must_match_and_pages_are_listed() -> None:
    labels = [label for label, _, _ in search(CHUNKS, ["tlb", "Page Table"])]
    assert labels == ["osn/L12#p3", "osn/book/Ch19#p5", "osn/book/Ch19#p6"]


def test_search_can_be_limited_to_a_folder() -> None:
    labels = [label for label, _, _ in search(CHUNKS, ["TLB"], within="OSN/book")]
    assert labels == ["osn/book/Ch19#p5", "osn/book/Ch19#p6"]
