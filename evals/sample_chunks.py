"""Print a random, evenly spread sample of chunks to write eval questions from.

Usage:
    python evals/sample_chunks.py --in science --n 15
    python evals/sample_chunks.py --in osn/book --n 8 --min-chars 400 --seed 2

Picks at most one chunk per file until every file has one, then a second per file, and
so on, so the sample covers as many lectures/chapters as possible. Chunks shorter than
--min-chars (title and divider slides) are skipped. The same --seed gives the same sample.

Write a question that the chunk answers: its page is then the question's source by
construction. Use evals/find_sources.py to add other pages with the same answer.
"""

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config  # noqa: E402


def sample(chunks: list[dict], n: int, within: str | None, min_chars: int, seed: int,
           exclude: list[str] | None = None) -> list[dict]:
    """Up to n chunks, spread across files: one per file per round, files in random order."""
    rng = random.Random(seed)
    by_source: dict[str, list[dict]] = defaultdict(list)
    for chunk in chunks:
        source = chunk["source"].lower()
        if within and not (source + "/").startswith(within.strip("/").lower() + "/"):
            continue
        if any(word.lower() in source for word in exclude or []):
            continue
        if len(chunk["text"]) >= min_chars:
            by_source[chunk["source"]].append(chunk)
    for group in by_source.values():
        rng.shuffle(group)
    sources = sorted(by_source)
    rng.shuffle(sources)
    picked: list[dict] = []
    for round_ in range(max((len(g) for g in by_source.values()), default=0)):
        for source in sources:
            if len(picked) == n:
                return picked
            if round_ < len(by_source[source]):
                picked.append(by_source[source][round_])
    return picked


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--in", dest="within", help="only sample under this folder, e.g. science")
    parser.add_argument("--n", type=int, default=10)
    parser.add_argument("--min-chars", type=int, default=250)
    parser.add_argument("--exclude", nargs="*", default=[], help="skip files whose path contains any of these")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--config", default="baseline")
    parser.add_argument("--chunks", type=Path, help="chunks file (default: paths.chunks)")
    args = parser.parse_args()
    path = args.chunks or Path(load_config(args.config)["paths"]["chunks"])
    chunks = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    for chunk in sample(chunks, args.n, args.within, args.min_chars, args.seed, args.exclude):
        pages = ", ".join(f"{chunk['source']}#p{p}" for p in chunk.get("pages", [chunk["page"]]))
        print(f"===== {pages}\n{chunk['text']}\n")


if __name__ == "__main__":
    main()
