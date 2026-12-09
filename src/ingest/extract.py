"""Convert PDFs, slides and text notes in data/raw/ to plain text in data/processed/.

Usage: python -m src.ingest.extract [--raw data/raw data/transcribed] [--out data/processed]

Source folders are processed in order. data/transcribed/ holds transcriptions of
image-only PDFs (committed to git); a transcription overrides a raw file with the
same relative path and name, e.g. data/transcribed/pns/PnS_Lecture_6.md replaces
data/raw/pns/PnS Lecture 6.pdf. Names are matched loosely (case, spaces, hyphens
and underscores are ignored).

Output names use underscores instead of spaces ("PnS Lecture 6.pdf" -> "PnS_Lecture_6.txt").
When a file is written, any other .txt in the same output folder that is the same
document under a differently formatted name (e.g. a leftover "PnS Lecture 6.txt") is
deleted, so each document has exactly one output file.

Each source file becomes one .txt file. Page/slide boundaries are kept as
markers like "[page 3]" or "[slide 7]" so chunks can cite where they came from.
Subfolders are preserved (e.g. data/raw/os/lec01.pdf -> data/processed/os/lec01.txt).
"""

import argparse
import re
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


# A page with fewer characters than this probably has no text layer (scanned or image-only).
MIN_PAGE_CHARS = 30


def empty_page_count(extracted: str) -> tuple[int, int]:
    """Return (pages with almost no text, total pages) for extract_pdf output."""
    pages = re.split(r"^\[page \d+\]$", extracted, flags=re.MULTILINE)[1:]
    return sum(len(page.strip()) < MIN_PAGE_CHARS for page in pages), len(pages)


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


def match_key(relative: Path) -> str:
    """Name used to pair a transcription with its raw file: 'PnS Lecture 6.pdf' ~ 'pns/PnS_Lecture_6.md'."""
    key = relative.with_suffix("").as_posix().lower()
    for ch in " -":
        key = key.replace(ch, "_")
    return key


def output_path(out_dir: Path, relative: Path) -> Path:
    """Output .txt path for a source file, with spaces in folder and file names replaced by '_'."""
    parts = [part.replace(" ", "_") for part in relative.with_suffix(".txt").parts]
    return out_dir.joinpath(*parts)


def remove_duplicate_outputs(dest: Path) -> None:
    """Delete other outputs in dest's folder that are the same document under another name."""
    key = match_key(Path(dest.name))
    for other in dest.parent.glob("*.txt"):
        if other.name != dest.name and match_key(Path(other.name)) == key:
            other.unlink()
            print(f"removed duplicate: {other}")


def extract_all(raw_dirs: list[Path], out_dir: Path) -> None:
    # match key -> (output path, source file that wrote it)
    written: dict[str, tuple[Path, Path]] = {}
    for raw_dir in raw_dirs:
        if raw_dir.is_dir():
            extract_dir(raw_dir, out_dir, written)
        else:
            print(f"skip (missing folder): {raw_dir}")


def extract_dir(raw_dir: Path, out_dir: Path, written: dict[str, tuple[Path, Path]]) -> None:
    files = [p for p in sorted(raw_dir.rglob("*")) if p.is_file()]
    for src in files:
        extractor = EXTRACTORS.get(src.suffix.lower())
        if extractor is None:
            if src.name != ".gitkeep":
                print(f"skip (unsupported): {src}")
            continue
        relative = src.relative_to(raw_dir)
        key = match_key(relative)
        if key in written:
            dest, previous = written[key]
            note = f" (overrides {previous})"
        else:
            dest, note = output_path(out_dir, relative), ""
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = extractor(src)
            dest.write_text(text, encoding="utf-8")
            remove_duplicate_outputs(dest)
            written[key] = (dest, src)
            print(f"ok: {src} -> {dest}{note}")
            if extractor is extract_pdf:
                empty, total = empty_page_count(text)
                if total and empty / total > 0.5:
                    print(f"  warning: {empty}/{total} pages have almost no text. "
                          "The PDF may be scanned; it needs a transcription in data/transcribed/.")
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
