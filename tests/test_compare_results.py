"""Tests for evals/compare_results.py."""

import json

from evals.compare_results import load_run, metric_rows, rank_changes


def run(ranks: dict[str, int | None], r1: float) -> dict:
    return {
        "metrics": {"recall@1": r1, "n_questions": len(ranks), "by_course": {"pns": {"recall@1": r1}}},
        "per_question": [{"id": q, "type": "concept", "rank": r} for q, r in ranks.items()],
    }


def test_rank_changes_lists_only_changed_questions() -> None:
    old = run({"pns-001": 1, "pns-002": 3, "pns-003": None}, 0.3)
    new = run({"pns-001": 1, "pns-002": 1, "pns-003": 4}, 0.6)
    assert rank_changes(old, new) == [("pns-002", "concept", 3, 1), ("pns-003", "concept", None, 4)]


def test_metric_rows_skip_counts() -> None:
    rows = metric_rows(run({"a": 1}, 0.3), run({"a": 1}, 0.6))
    assert ("all", "recall@1", 0.3, 0.6) in rows and ("pns", "recall@1", 0.3, 0.6) in rows
    assert all(key != "n_questions" for _, key, _, _ in rows)


def test_load_run_picks_latest_file_for_a_config(tmp_path) -> None:
    for stamp, r1 in [("2026-01-01_000000", 0.1), ("2026-01-02_000000", 0.2)]:
        (tmp_path / f"{stamp}_exp.json").write_text(json.dumps(run({"a": 1}, r1)))
    assert load_run("exp", tmp_path)["metrics"]["recall@1"] == 0.2
