"""Collect candidate source pages for review ("pooling").

The page labels in the eval set may be too narrow: other pages can answer a question
too, and then a retriever that ranks them first is wrongly counted as missing. This
script takes the latest results file of every config, finds each question's top-N
retrieved chunks that are NOT hits, and lists the pages they cover with their text, so
a person can decide which pages really answer the question and add them as sources.

Pooling across several different retrievers keeps this fair: a page is a candidate if
any of them found it, not just the one being tested.

Usage: python evals/pool_candidates.py [--depth 3] [--out evals/pool/candidates.md]
"""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from evals.metrics import is_hit  # noqa: E402
from src.ingest.chunk import split_pages  # noqa: E402

MAX_PAGE_CHARS = 1500


def latest_runs(results_dir: Path) -> dict[str, dict[str, Any]]:
    """Latest results file per config name (file names start with the date)."""
    runs: dict[str, dict[str, Any]] = {}
    for path in sorted(results_dir.glob("*.json")):
        run = json.loads(path.read_text(encoding="utf-8"))
        if "per_question" in run:
            runs[run["config"]["name"]] = run
    return runs


def load_chunk_pages(path: Path) -> dict[str, dict[str, Any]]:
    """chunk id -> {source, pages} for one chunks file."""
    out = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                c = json.loads(line)
                out[c["id"]] = {"source": c["source"], "pages": c["pages"]}
    return out


def candidate_pages(
    runs: dict[str, dict[str, Any]],
    chunks_by_file: dict[str, dict[str, dict[str, Any]]],
    depth: int,
) -> dict[str, dict[str, list[str]]]:
    """question id -> {page label: [configs that ranked it in their top depth]}.

    Only pages of non-hit chunks are listed, and never a page that is already a label.
    """
    found: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    for name, run in runs.items():
        chunk_info = chunks_by_file[run["config"]["paths"]["chunks"]]
        for record in run["per_question"]:
            labels = set(record["labels"])
            for retrieved in record["retrieved"][:depth]:
                info = chunk_info.get(retrieved["id"])
                if info is None or any(is_hit(info, label) for label in labels):
                    continue
                for page in info["pages"]:
                    label = f"{info['source']}#p{page}"
                    if label not in labels:
                        found[record["id"]][label].add(name)
    return {qid: {label: sorted(cfgs) for label, cfgs in sorted(pages.items())}
            for qid, pages in found.items()}


def page_text(processed_dir: Path, label: str, cache: dict[str, dict[int, str]]) -> str:
    """Text of the page a label points to, from data/processed/<source>.txt."""
    source, _, page = label.rpartition("#p")
    if source not in cache:
        path = processed_dir / f"{source}.txt"
        cache[source] = dict(split_pages(path.read_text(encoding="utf-8"))) if path.exists() else {}
    text = cache[source].get(int(page), "(page not found)")
    return text if len(text) <= MAX_PAGE_CHARS else text[:MAX_PAGE_CHARS] + " [...]"


def render(questions: list[dict], candidates: dict[str, dict[str, list[str]]], processed_dir: Path) -> str:
    cache: dict[str, dict[int, str]] = {}
    lines = ["# Candidate source pages", "",
             "For each question: pages that some retriever ranked in its top results but that",
             "are not labelled. Mark the ones that really answer the question.", ""]
    for q in questions:
        if q["id"] not in candidates:
            continue
        lines += [f"## {q['id']} · {q['type']}", f"**Question:** {q['question']}", "",
                  f"**Answer:** {q['expected_answer']}", "",
                  f"**Current sources:** {', '.join(q['source_chunk_ids'])}", ""]
        for label, configs in candidates[q["id"]].items():
            lines += [f"### {label}  (found by: {', '.join(configs)})", "",
                      "```", page_text(processed_dir, label, cache), "```", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect candidate source pages for review.")
    parser.add_argument("--depth", type=int, default=3, help="top-N results per run to pool")
    parser.add_argument("--results", default="results")
    parser.add_argument("--questions", default="evals/questions.jsonl")
    parser.add_argument("--processed", default="data/processed")
    parser.add_argument("--out", default="evals/pool/candidates.md")
    args = parser.parse_args()

    runs = latest_runs(Path(args.results))
    chunk_files = {run["config"]["paths"]["chunks"] for run in runs.values()}
    chunks_by_file = {f: load_chunk_pages(Path(f)) for f in chunk_files}
    candidates = candidate_pages(runs, chunks_by_file, args.depth)

    with open(args.questions, encoding="utf-8") as f:
        questions = [json.loads(line) for line in f if line.strip()]
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(questions, candidates, Path(args.processed)), encoding="utf-8")
    n_pages = sum(len(p) for p in candidates.values())
    print(f"Pooled runs: {', '.join(sorted(runs))}")
    print(f"{n_pages} candidate pages for {len(candidates)} questions -> {out}")


if __name__ == "__main__":
    main()
