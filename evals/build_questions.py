"""Build the eval set (JSONL) from a Markdown file, then check it.

Usage:
    python evals/build_questions.py                      # evals/questions.md -> evals/questions.jsonl
    python evals/build_questions.py --input evals/other.md --output evals/other.jsonl

Write questions in Markdown, so LaTeX renders in a preview (VS Code: Ctrl+Shift+V)
and needs no escaping. Each question is a block that starts with a "## <id>" heading:

    ## pns-006 · formula
    **Question:** How do you get the pdf of $Y = g(X)$ when $g$ is monotone?

    **Answer:** $f_Y(y) = f_X(h(y)) \\left|\\frac{dh}{dy}(y)\\right|$ where $h = g^{-1}$.
    Answers can span several lines.

    **Sources:** pns/PnS_Lecture_8#p39, pns/PnS_Lecture_8#p40

- The type after "·" is optional (definition, concept, formula, multi-slide,
  handwritten, unanswerable, ...).
- "**Sources:** none" marks a question the notes can't answer.
- A "# ..." heading ends the current question and is ignored, so you can group
  questions under "# PnS", "# OSN", etc. Text before the first "##" is ignored too.

After writing the JSONL it runs the same checks as evals/check_questions.py.
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from evals.check_questions import check_questions, known_labels, load_jsonl, summarize  # noqa: E402
from src.config import load_config  # noqa: E402

HEADING = re.compile(r"^##\s+(\S+)(?:\s*[·|-]\s*(.+?))?\s*$")
FIELD = re.compile(r"^\*\*(Question|Answer|Sources):\*\*\s*(.*)$")
KEYS = {"Question": "question", "Answer": "expected_answer", "Sources": "sources"}


def parse_markdown(text: str) -> tuple[list[dict], list[str]]:
    """Return (questions, errors). Each question has the eval-set fields."""
    blocks: list[tuple[int, str, str | None, list[str]]] = []
    current: tuple[int, str, str | None, list[str]] | None = None
    for number, line in enumerate(text.splitlines(), start=1):
        heading = HEADING.match(line)
        if heading:
            current = (number, heading.group(1), heading.group(2), [])
            blocks.append(current)
        elif line.startswith("# "):
            current = None
        elif current is not None:
            current[3].append(line)

    questions, errors = [], []
    for line_number, qid, qtype, lines in blocks:
        fields: dict[str, list[str]] = {}
        field = None
        for line in lines:
            match = FIELD.match(line)
            if match:
                field = KEYS[match.group(1)]
                fields[field] = [match.group(2)]
            elif field is not None:
                fields[field].append(line)
            elif line.strip():
                errors.append(f"{qid} (line {line_number}): text before **Question:** - {line.strip()[:40]!r}")
        missing = [name for name, key in KEYS.items() if key not in fields]
        if missing:
            errors.append(f"{qid} (line {line_number}): missing " + ", ".join(f"**{m}:**" for m in missing))
            continue
        get = lambda key: "\n".join(fields[key]).strip()  # noqa: E731
        sources = get("sources")
        record = {
            "id": qid,
            "question": get("question"),
            "expected_answer": get("expected_answer"),
            "source_chunk_ids": [] if sources.lower() in {"", "none"} else [s.strip() for s in sources.split(",") if s.strip()],
        }
        if qtype:
            record["type"] = qtype.strip()
        questions.append(record)
    return questions, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input", type=Path, default=Path("evals/questions.md"))
    parser.add_argument("--output", type=Path, help="default: the input path with .jsonl")
    parser.add_argument("--config", default="baseline", help="config to read the chunks path from")
    args = parser.parse_args()
    output = args.output or args.input.with_suffix(".jsonl")

    questions, errors = parse_markdown(args.input.read_text(encoding="utf-8"))
    if errors:
        print(f"Could not parse {args.input}:")
        print("\n".join(f"  - {e}" for e in errors))
        sys.exit(1)
    output.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions), encoding="utf-8")
    print(f"Wrote {len(questions)} questions to {output}\n")

    chunks_path = Path(load_config(args.config)["paths"]["chunks"])
    chunk_ids = None
    if chunks_path.exists():
        chunk_ids = known_labels(load_jsonl(chunks_path)[0])
    else:
        print(f"warning: {chunks_path} not found, so chunk ids were not checked. "
              "Run: python -m src.ingest.chunk --config baseline\n")
    problems = check_questions(questions, chunk_ids)
    print(summarize(questions))
    if problems:
        print(f"\n{len(problems)} problem(s):")
        print("\n".join(f"  - {p}" for p in problems))
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
