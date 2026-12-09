"""Run evals for one config and write a results file.

Usage: python evals/run_evals.py --config baseline
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config  # noqa: E402


def load_questions(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_results(config: dict, metrics: dict, notes: str) -> Path:
    results_dir = Path(config["paths"]["results_dir"])
    results_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out = results_dir / f"{stamp}_{config['name']}.json"
    record = {"date": stamp, "config": config, "metrics": metrics, "notes": notes}
    out.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="name of configs/<name>.yaml")
    parser.add_argument("--notes", default="", help="short note about this experiment")
    args = parser.parse_args()

    config = load_config(args.config)
    questions = load_questions(Path(config["paths"]["questions"]))
    print(f"Loaded {len(questions)} questions for config '{config['name']}'")

    # TODO (you): retrieval evals.
    # 1. retriever = Retriever(config); ks = config["evals"]["recall_ks"]
    # 2. Skip unanswerable questions (empty source_chunk_ids) for retrieval metrics.
    # 3. For each answerable question: retrieve max(ks) chunks, then
    #    first_hit_rank(results, q["source_chunk_ids"]).
    # 4. metrics = {"recall@1": ..., ..., "mrr": ..., "n_questions": ...}
    # 5. Also keep a per-question list (id, rank, top retrieved chunk ids) and save it
    #    with the results: the misses tell you what to try next.
    metrics: dict = {}

    out = write_results(config, metrics, args.notes)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
