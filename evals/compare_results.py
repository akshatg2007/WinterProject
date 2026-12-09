"""Compare two eval runs: metrics side by side and per-question rank changes.

Usage: python evals/compare_results.py fixed_all bge_small
Each argument is a config name (its latest results file is used) or a results file path.
"""

import argparse
import json
from pathlib import Path
from typing import Any

RESULTS_DIR = Path("results")
MISS = 10**6  # sorts a miss below every real rank


def load_run(name_or_path: str, results_dir: Path = RESULTS_DIR) -> dict[str, Any]:
    """Load a results file by path, or the latest one for a config name."""
    path = Path(name_or_path)
    if not path.is_file():
        matches = sorted(results_dir.glob(f"*_{name_or_path}.json"))
        if not matches:
            raise FileNotFoundError(f"No results for {name_or_path!r} in {results_dir}")
        path = matches[-1]  # file names start with the date, so the last is the latest
    run = json.loads(path.read_text(encoding="utf-8"))
    run["_path"] = str(path)
    return run


def rank_changes(old: dict, new: dict) -> list[tuple[str, str, int | None, int | None]]:
    """(id, type, old rank, new rank) for every question whose rank changed."""
    new_ranks = {r["id"]: r["rank"] for r in new["per_question"]}
    return [
        (r["id"], r["type"], r["rank"], new_ranks[r["id"]])
        for r in old["per_question"]
        if r["id"] in new_ranks and r["rank"] != new_ranks[r["id"]]
    ]


def metric_rows(old: dict, new: dict) -> list[tuple[str, str, float, float]]:
    """(group, metric, old, new) for overall and per-course metrics both runs have."""
    groups = [("all", old["metrics"], new["metrics"])] + [
        (course, m, new["metrics"]["by_course"].get(course, {}))
        for course, m in old["metrics"]["by_course"].items()
    ]
    rows = []
    for group, a, b in groups:
        for key, value in a.items():
            if key in b and isinstance(value, (int, float)) and key != "n_questions":
                rows.append((group, key, value, b[key]))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two eval runs.")
    parser.add_argument("old", help="config name or results file (the reference run)")
    parser.add_argument("new", help="config name or results file (the experiment)")
    args = parser.parse_args()
    old, new = load_run(args.old), load_run(args.new)
    print(f"old: {old['_path']}  ({old.get('notes', '')})")
    print(f"new: {new['_path']}  ({new.get('notes', '')})\n")

    print(f"{'':6}{'metric':14}{'old':>9}{'new':>9}{'change':>9}")
    for group, key, a, b in metric_rows(old, new):
        if key.startswith("avg_chars@") and key not in ("avg_chars@5",):
            continue
        fmt = "{:9.0f}" if key.startswith("avg_chars") else "{:9.2f}"
        print(f"{group:6}{key:14}" + fmt.format(a) + fmt.format(b) + fmt.format(b - a).replace(" -", "-"))

    changes = rank_changes(old, new)
    better = sum((n or MISS) < (o or MISS) for _, _, o, n in changes)
    print(f"\nRank changes ({better} better, {len(changes) - better} worse):")
    for qid, qtype, o, n in changes:
        arrow = "better" if (n or MISS) < (o or MISS) else "worse"
        print(f"  {qid:9}{qtype:13}{str(o or 'miss'):>5} -> {str(n or 'miss'):<5} {arrow}")


if __name__ == "__main__":
    main()
