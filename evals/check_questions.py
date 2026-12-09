"""Check an eval question file and show how its questions are spread out.

Usage:
    python evals/check_questions.py                       # paths from configs/baseline.yaml
    python evals/check_questions.py --questions evals/questions.draft.jsonl
    python evals/check_questions.py --config <name> --chunks data/processed/chunks.jsonl

Each line of the questions file is one JSON object:
    id                 unique, e.g. "q001"
    question           the question, in your own words
    expected_answer    the answer you'd accept (used by the LLM judge later)
    source_chunk_ids   pages that contain the answer, as "<source>#p<page>", e.g.
                       "pns/PnS_Lecture_8#p16" ([] = not answerable from the notes).
                       These match page-strategy chunk ids, and also chunks from any
                       other strategy that cover that page.
    type               optional label, e.g. definition | concept | formula | multi-slide |
                       handwritten | unanswerable (used to break metrics down later)

Checks: valid JSON, required fields present and non-empty, unique ids, and that
every source label is a page some chunk covers (or an exact chunk id) (skipped with a warning if the
chunks file isn't there yet). Exits with status 1 if any check fails.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import load_config  # noqa: E402

REQUIRED = ("id", "question", "expected_answer", "source_chunk_ids")


def load_jsonl(path: Path) -> tuple[list[dict], list[str]]:
    """Return (records, errors). Blank lines are skipped."""
    records, errors = [], []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as e:
            errors.append(f"line {number}: not valid JSON ({e.msg})")
    return records, errors


def known_labels(chunks: list[dict]) -> set[str]:
    """Every valid source label: exact chunk ids plus "<source>#p<page>" for each page a chunk covers."""
    labels = set()
    for chunk in chunks:
        labels.add(chunk["id"])
        for page in chunk.get("pages", [chunk["page"]]):
            labels.add(f"{chunk['source']}#p{page}")
    return labels


def check_questions(questions: list[dict], chunk_ids: set[str] | None) -> list[str]:
    """Return a list of problems. chunk_ids=None skips the chunk-id check."""
    errors = []
    seen: Counter[str] = Counter(q.get("id", "") for q in questions)
    for dup in sorted(i for i, n in seen.items() if n > 1 and i):
        errors.append(f"{dup}: id used {seen[dup]} times")
    for index, q in enumerate(questions, start=1):
        name = q.get("id") or f"question #{index}"
        for field in REQUIRED:
            if field not in q:
                errors.append(f"{name}: missing field '{field}'")
        for field in ("id", "question", "expected_answer"):
            if field in q and not str(q[field]).strip():
                errors.append(f"{name}: '{field}' is empty")
        sources = q.get("source_chunk_ids", [])
        if not isinstance(sources, list):
            errors.append(f"{name}: source_chunk_ids must be a list")
            continue
        if chunk_ids is not None:
            for chunk_id in sources:
                if chunk_id not in chunk_ids:
                    errors.append(f"{name}: '{chunk_id}' is not a page any chunk covers")
    return errors


def summarize(questions: list[dict]) -> str:
    """Counts by course, lecture and type, so gaps in coverage are easy to see."""
    courses: Counter[str] = Counter()
    lectures: Counter[str] = Counter()
    for q in questions:
        sources = {cid.split("#")[0] for cid in q.get("source_chunk_ids", [])}
        for source in sources:
            lectures[source] += 1
        for course in {s.split("/")[0] for s in sources}:
            courses[course] += 1
    types = Counter(q.get("type", "(no type)") for q in questions)
    unanswerable = sum(1 for q in questions if q.get("source_chunk_ids") == [])
    multi = sum(1 for q in questions if len(q.get("source_chunk_ids", [])) > 1)

    lines = [f"{len(questions)} questions ({unanswerable} unanswerable, {multi} with more than one source chunk)"]
    lines.append("By course:  " + ", ".join(f"{c} {n}" for c, n in sorted(courses.items())))
    lines.append("By type:    " + ", ".join(f"{t} {n}" for t, n in sorted(types.items())))
    lines.append("By lecture:")
    lines += [f"  {source}: {n}" for source, n in sorted(lectures.items())]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", default="baseline", help="config to read default paths from")
    parser.add_argument("--questions", type=Path, help="questions file (default: paths.questions)")
    parser.add_argument("--chunks", type=Path, help="chunks file (default: paths.chunks)")
    args = parser.parse_args()
    paths = load_config(args.config)["paths"]
    questions_path = args.questions or Path(paths["questions"])
    chunks_path = args.chunks or Path(paths["chunks"])

    questions, errors = load_jsonl(questions_path)
    chunk_ids = None
    if chunks_path.exists():
        chunks, chunk_errors = load_jsonl(chunks_path)
        errors += [f"{chunks_path}: {e}" for e in chunk_errors]
        chunk_ids = known_labels(chunks)
    else:
        print(f"warning: {chunks_path} not found, so chunk ids were not checked. "
              "Run: python -m src.ingest.chunk --config baseline")
    errors += check_questions(questions, chunk_ids)

    print(summarize(questions))
    if errors:
        print(f"\n{len(errors)} problem(s):")
        print("\n".join(f"  - {e}" for e in errors))
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
