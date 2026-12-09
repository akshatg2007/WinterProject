"""Tests for evals/pool_candidates.py."""

from evals.pool_candidates import candidate_pages, page_text


def run(name: str, chunks_file: str, retrieved: list[str]) -> dict:
    return {
        "config": {"name": name, "paths": {"chunks": chunks_file}},
        "per_question": [{"id": "q1", "labels": ["s#p2"], "retrieved": [{"id": r} for r in retrieved]}],
    }


CHUNKS = {
    "a.jsonl": {"s#p2": {"source": "s", "pages": [2]}, "s#p5": {"source": "s", "pages": [5]},
                "t#p1": {"source": "t", "pages": [1]}, "s#p9": {"source": "s", "pages": [9]}},
    "b.jsonl": {"s#c1": {"source": "s", "pages": [5, 6]}, "s#c2": {"source": "s", "pages": [1, 2]}},
}


def test_pools_unlabelled_pages_of_non_hits_across_runs() -> None:
    runs = {
        "base": run("base", "a.jsonl", ["s#p5", "s#p2", "t#p1", "s#p9"]),  # s#p9 beyond depth
        "fixed": run("fixed", "b.jsonl", ["s#c1", "s#c2"]),  # s#c2 is a hit (covers p2)
    }
    found = candidate_pages(runs, CHUNKS, depth=3)
    assert found == {"q1": {"s#p5": ["base", "fixed"], "s#p6": ["fixed"], "t#p1": ["base"]}}


def test_page_text_reads_the_marked_page(tmp_path) -> None:
    (tmp_path / "pns").mkdir()
    (tmp_path / "pns" / "L1.txt").write_text("[page 1]\nfirst\n[page 2]\nsecond\n", encoding="utf-8")
    assert page_text(tmp_path, "pns/L1#p2", {}) == "second"
    assert page_text(tmp_path, "pns/L1#p7", {}) == "(page not found)"
