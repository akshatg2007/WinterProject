"""Convert PDFs, slides and text notes in data/raw/ to plain text in data/processed/.

Usage: python -m src.ingest.extract [--raw data/raw data/transcribed] [--out data/processed]

Source folders are processed in order. data/transcribed/ holds transcriptions of
image-only PDFs (committed to git); a transcription overrides a raw file with the
same relative path and name, e.g. data/transcribed/pns/PnS_Lecture_6.md replaces
data/raw/pns/PnS_Lecture_6.pdf.

Each source file becomes one .txt file. Page/slide boundaries are kept as
markers like "[page 3]" or "[slide 7]" so chunks can cite where they came from.
Subfolders are preserved (e.g. data/raw/os/lec01.pdf -> data/processed/os/lec01.txt).
"""

import argparse
from pathlib import Path

from pypdf import PdfReader
from pptx import Presentation


# Lines added by PDF editors, not part of the lecture content.
BOILERPLATE_LINES = {
    "Made with Xodo PDF Reader and Editor",
}


def remove_boilerplate(text: str) -> str:
    """Drop whole lines that are known editor watermarks."""
    lines = [line for line in text.splitlines() if line.strip() not in BOILERPLATE_LINES]
    return "\n".join(lines).strip()


def extract_pdf(path: Path) -> str:
    reader = PdfReader(path)
    parts = []
    for i, page in enumerate(reader.pages, start=1):
        text = remove_boilerplate(page.extract_text() or "")
        parts.append(f"[page {i}]\n{text}")
    return "\n\n".join(parts)


def extract_pptx(path: Path) -> str:
    prs = Presentation(path)
    parts = []
    for i, slide in enumerate(prs.slides, start=1):
        lines = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if text:
                    lines.append(text)
        if slide.has_notes_slide:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                lines.append(f"Notes: {notes}")
        parts.append(f"[slide {i}]\n" + "\n".join(lines))
    return "\n\n".join(parts)


def extract_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


EXTRACTORS = {
    ".pdf": extract_pdf,
    ".pptx": extract_pptx,
    ".txt": extract_text,
    ".md": extract_text,
}


def extract_all(raw_dirs: list[Path], out_dir: Path) -> None:
    written: dict[Path, Path] = {}
    for raw_dir in raw_dirs:
        if raw_dir.is_dir():
            extract_dir(raw_dir, out_dir, written)
        else:
            print(f"skip (missing folder): {raw_dir}")


def extract_dir(raw_dir: Path, out_dir: Path, written: dict[Path, Path]) -> None:
    files = [p for p in sorted(raw_dir.rglob("*")) if p.is_file()]
    for src in files:
        extractor = EXTRACTORS.get(src.suffix.lower())
        if extractor is None:
            if src.name != ".gitkeep":
                print(f"skip (unsupported): {src}")
            continue
        dest = out_dir / src.relative_to(raw_dir).with_suffix(".txt")
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            dest.write_text(extractor(src), encoding="utf-8")
            note = f" (overrides {written[dest]})" if dest in written else ""
            written[dest] = src
            print(f"ok: {src} -> {dest}{note}")
        except Exception as e:  # keep going if one file is broken
            print(f"FAILED: {src}: {e}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--raw", type=Path, nargs="+", default=[Path("data/raw"), Path("data/transcribed")]
    )
    parser.add_argument("--out", type=Path, default=Path("data/processed"))
    args = parser.parse_args()
    extract_all(args.raw, args.out)


if __name__ == "__main__":
    main()
