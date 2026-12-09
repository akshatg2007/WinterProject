"""Run evals for one config and write a results file.

Usage: python evals/run_evals.py --config baseline [--notes "what changed"]

Retrieval evals: for every answerable question, retrieve max(recall_ks) chunks and find
the rank of the first chunk that covers a labelled page. Reports recall@k for each k and
MRR, overall and per course, plus a per-question list (the misses show what to fix next).
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from evals.metrics import first_hit_rank, mrr, recall_at_k  # noqa: E402
from src.config import load_config  # noqa: E402
from src.retrieval.search import Retriever  # noqa: E402


def load_questions(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def course_of(question: dict) -> str:
    """Course prefix of a question id: "osn-003" -> "osn"."""
    return question["id"].split("-")[0]


def summarize(records: list[dict], ks: list[int]) -> dict[str, float]:
    """recall@k and avg_chars@k for each k, MRR and the question count.

    avg_chars@k is the mean total length of the top-k chunks: how much text a hit costs.
    Bigger chunks hit more easily, so compare recall between chunkings at similar chars.
    """
    ranks = [r["rank"] for r in records]
    metrics: dict[str, float] = {f"recall@{k}": recall_at_k(ranks, k) for k in ks}
    metrics["mrr"] = mrr(ranks)
    for k in ks:
        totals = [sum(c["chars"] for c in r["retrieved"][:k]) for r in records]
        metrics[f"avg_chars@{k}"] = sum(totals) / len(totals) if totals else 0.0
    metrics["n_questions"] = len(records)
    return metrics


RANK_FIELDS = ("vector_rank", "bm25_rank")  # set by hybrid search


def retrieved_entry(result: dict[str, Any]) -> dict[str, Any]:
    """What a results file keeps about one retrieved chunk."""
    entry = {"id": result["id"], "score": round(result["score"], 4), "chars": len(result["text"])}
    entry.update({f: result[f] for f in RANK_FIELDS if f in result})
    return entry


def run_retrieval_evals(
    retriever: Any, questions: list[dict], ks: list[int]
) -> tuple[dict[str, Any], list[dict]]:
    """Return (metrics, per-question records). Unanswerable questions are skipped."""
    answerable = [q for q in questions if q["source_chunk_ids"]]
    records = []
    for q in answerable:
        results = retriever.search(q["question"], k=max(ks))
        rank = first_hit_rank(results, q["source_chunk_ids"])
        records.append({
            "id": q["id"],
            "type": q["type"],
            "rank": rank,
            "labels": q["source_chunk_ids"],
            "retrieved": [retrieved_entry(r) for r in results],
        })

    metrics: dict[str, Any] = summarize(records, ks)
    metrics["by_course"] = {
        course: summarize([r for r in records if r["id"].startswith(course + "-")], ks)
        for course in sorted({course_of(q) for q in answerable})
    }
    return metrics, records


def write_results(config: dict, metrics: dict, per_question: list[dict], notes: str) -> Path:
    results_dir = Path(config["paths"]["results_dir"])
    results_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out = results_dir / f"{stamp}_{config['name']}.json"
    record = {
        "date": stamp,
        "config": config,
        "notes": notes,
        "metrics": metrics,
        "per_question": per_question,
    }
    out.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return out


def print_report(metrics: dict, records: list[dict], ks: list[int]) -> None:
    k_mid = 5 if 5 in ks else max(ks)
    header = "".join(f"{'R@' + str(k):>8}" for k in ks) + f"{'MRR':>8}{'chars@' + str(k_mid):>10}{'n':>5}"
    print(f"{'':10}{header}")

    def row(name: str, m: dict) -> str:
        cells = "".join(f"{m[f'recall@{k}']:8.2f}" for k in ks)
        return f"{name:10}{cells}{m['mrr']:8.2f}{m[f'avg_chars@{k_mid}']:10.0f}{m['n_questions']:5d}"

    print(row("all", metrics))
    for course, m in metrics["by_course"].items():
        print(row(course, m))
    misses = [r["id"] for r in records if r["rank"] is None]
    print(f"\nMissed in top {max(ks)} ({len(misses)}): {', '.join(misses) or 'none'}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run retrieval evals for one config.")
    parser.add_argument("--config", required=True, help="name of configs/<name>.yaml")
    parser.add_argument("--notes", default="", help="short note about this experiment")
    args = parser.parse_args()

    config = load_config(args.config)
    questions = load_questions(Path(config["paths"]["questions"]))
    ks = sorted(config["evals"]["recall_ks"])
    print(f"Loaded {len(questions)} questions for config '{config['name']}'")

    retriever = Retriever(config)
    metrics, records = run_retrieval_evals(retriever, questions, ks)
    print_report(metrics, records, ks)

    out = write_results(config, metrics, records, args.notes)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
