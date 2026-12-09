from evals.sample_chunks import sample


def chunk(source: str, page: int, text: str = "x" * 300) -> dict:
    return {"id": f"{source}#p{page}", "source": source, "page": page, "pages": [page], "text": text}


CHUNKS = [chunk("a/L1", p) for p in range(1, 6)] + [chunk("a/L2", 1), chunk("a/L2", 2, "short"), chunk("b/L1", 1)]


def test_spreads_across_files_before_repeating() -> None:
    picked = sample(CHUNKS, 2, "a", 250, seed=0)
    assert {c["source"] for c in picked} == {"a/L1", "a/L2"}


def test_skips_short_chunks_and_other_folders() -> None:
    picked = sample(CHUNKS, 100, "a", 250, seed=0)
    assert len(picked) == 6 and all(c["source"].startswith("a/") for c in picked)


def test_same_seed_same_sample() -> None:
    assert sample(CHUNKS, 4, None, 250, seed=3) == sample(CHUNKS, 4, None, 250, seed=3)
