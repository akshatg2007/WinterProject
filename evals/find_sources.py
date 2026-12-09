"""Find every page that mentions some terms, to complete a question's **Sources:**.

Usage:
    python evals/find_sources.py "page table" TLB
    python evals/find_sources.py "page table" --in osn/book --limit 20
    python evals/find_sources.py semaphore --chunks data/processed/chunks.jsonl

Each argument is a term (quote multi-word phrases). A chunk matches when it contains
every term (case-insensitive); results are ranked by how often the terms occur and
grouped by page, so the printed labels can go straight into **Sources:**.

Use it to find *extra* places an answer appears, not to decide which questions to ask:
if questions only make it into the eval set because keyword search finds their
answers, the eval set ends up favouring keyword search (BM25) over embeddings.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config  # noqa: E402


def search(chunks: list[dict], terms: list[str], within: str | None = None) -> list[tuple[str, int, str]]:
    """Return (page label, score, snippet) for matching pages, best first, one entry per page."""
    terms_lower = [t.lower() for t in terms]
    best: dict[str, tuple[int, str]] = {}
    for chunk in chunks:
        if within and not (chunk["source"].lower() + "/").startswith(within.strip("/").lower() + "/"):
            continue
        text = chunk["text"].lower()
        if not all(t in text for t in terms_lower):
            continue
        score = sum(text.count(t) for t in terms_lower)
        snippet = make_snippet(chunk["text"], terms_lower[0])
        for page in chunk.get("pages", [chunk["page"]]):
            label = f"{chunk['source']}#p{page}"
            if label not in best or score > best[label][0]:
                best[label] = (score, snippet)
    return sorted(((label, s, snip) for label, (s, snip) in best.items()), key=lambda x: (-x[1], x[0]))


def make_snippet(text: str, term: str, width: int = 90) -> str:
    """A one-line excerpt around the first occurrence of term."""
    flat = " ".join(text.split())
    at = max(flat.lower().find(term), 0)
    start = max(at - width // 2, 0)
    return ("..." if start else "") + flat[start:start + width] + ("..." if start + width < len(flat) else "")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("terms", nargs="+", help="terms that must all appear (quote phrases)")
    parser.add_argument("--in", dest="within", help="only search under this folder, e.g. osn/book")
    parser.add_argument("--limit", type=int, default=15, help="pages to show (default 15)")
    parser.add_argument("--config", default="baseline", help="config to read the chunks path from")
    parser.add_argument("--chunks", type=Path, help="chunks file (default: paths.chunks)")
    args = parser.parse_args()
    path = args.chunks or Path(load_config(args.config)["paths"]["chunks"])
    chunks = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    results = search(chunks, args.terms, args.within)
    print(f"{len(results)} pages match {' + '.join(repr(t) for t in args.terms)}"
          + (f" in {args.within}" if args.within else ""))
    for label, score, snippet in results[: args.limit]:
        print(f"  {label}  ({score})  {snippet}")
    if len(results) > args.limit:
        print(f"  ... {len(results) - args.limit} more (use --limit)")


if __name__ == "__main__":
    main()
