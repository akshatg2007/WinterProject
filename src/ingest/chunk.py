"""Chunking: split extracted text into chunks with stable ids and source metadata.

Usage: python -m src.ingest.chunk --config baseline

Input: data/processed/**/*.txt, one file per lecture, with "[page N]" or
"[slide N]" markers (see src/ingest/extract.py).
Output: one JSON object per line in config["paths"]["chunks"].

Chunk record (a dict):
    id      stable across runs, unique across all files.
            strategy page:  "pns/PnS_Lecture_8#p32"   (source + page number)
            strategy fixed: "pns/PnS_Lecture_8#c0007" (source + chunk index)
    text    the chunk text (what gets embedded and shown to the LLM)
    source  file path relative to processed_dir, without suffix, e.g. "pns/PnS_Lecture_8"
    page    page/slide number the chunk starts on (int)
    pages   every page/slide number the chunk covers, e.g. [15, 16] for a window
            that crosses a slide boundary. Eval labels are pages ("<source>#p16"),
            and a retrieved chunk counts as a hit if it covers a labelled page, so
            the same eval set works for every strategy.

Strategies (config["chunking"]["strategy"]):
    page   one chunk per page/slide. Slides are short and self-contained, so a
           page is already a natural unit of meaning, and it is easy to cite.
    fixed  a sliding window of chunk_size characters over the whole document,
           with chunk_overlap characters shared between neighbours. Windows can
           span page boundaries, so content split across slides stays together.

Per-folder settings: config["chunking"]["overrides"] maps a folder (relative to
processed_dir) to settings that replace the defaults for files under it, e.g.
    overrides:
      osn/book: {strategy: fixed, chunk_size: 800, chunk_overlap: 100}
Folder names are matched without regard to case; the longest matching folder wins.
"""

import argparse
import json
import re
from pathlib import Path
from typing import Any

from src.config import load_config

# A line that is exactly "[page 12]" or "[slide 3]".
MARKER = re.compile(r"^\[(?:page|slide) (\d+)\]\s*$", re.MULTILINE)


def split_pages(text: str) -> list[tuple[int, str]]:
    """Return (page number, page text) pairs, in order, with the markers removed.

    Text before the first marker is dropped: in the transcriptions it is a file
    header ("# PnS Lecture 8" plus a note about the transcription), not lecture
    content. A document with no markers at all (e.g. plain notes) is one page.
    """
    matches = list(MARKER.finditer(text))
    if not matches:
        return [(1, text.strip())]
    pages = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        pages.append((int(match.group(1)), text[match.end():end].strip()))
    return pages


def page_title(page_text: str) -> str:
    """First non-empty line of a page, without a leading Markdown '#'. Slides start with their title."""
    for line in page_text.splitlines():
        if line.strip():
            return line.strip().lstrip("#").strip()
    return ""


def make_chunk(
    chunk_id: str, text: str, source: str, pages: list[int], title: str, chunking: dict[str, Any]
) -> dict[str, Any]:
    if chunking["prepend_title"] and title:
        # Extra context for the embedding: which lecture and slide this text is from.
        text = f"{source} | {title}\n{text}"
    return {"id": chunk_id, "text": text, "source": source, "page": pages[0], "pages": pages}


def chunk_by_page(pages: list[tuple[int, str]], source: str, chunking: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        make_chunk(f"{source}#p{number}", text, source, [number], page_title(text), chunking)
        for number, text in pages
        if text
    ]


def chunk_fixed(pages: list[tuple[int, str]], source: str, chunking: dict[str, Any]) -> list[dict[str, Any]]:
    size, overlap = chunking["chunk_size"], chunking["chunk_overlap"]

    # Join the pages into one string and remember where each page starts and
    # ends in it, so every window can be traced back to the pages it covers.
    full, spans, titles = "", [], {}
    for number, text in pages:
        if not text:
            continue
        if full:
            full += "\n\n"
        spans.append((len(full), len(full) + len(text), number))
        titles[number] = page_title(text)
        full += text

    def pages_between(first: int, last: int) -> list[int]:
        """Page numbers whose text overlaps full[first:last]."""
        return [number for start, end, number in spans if start < last and end > first]

    chunks: list[dict[str, Any]] = []
    start = 0
    while start < len(full):
        end = min(start + size, len(full))
        if end < len(full):
            # End at a space rather than mid-word, unless that would make the chunk tiny.
            space = full.rfind(" ", start, end)
            newline = full.rfind("\n", start, end)
            cut = max(space, newline)
            if cut > start + size // 2:
                end = cut
        window = full[start:end]
        piece = window.strip()
        if piece:
            first_char = start + len(window) - len(window.lstrip())
            last_char = start + len(window.rstrip())
            covered = pages_between(first_char, last_char)
            chunk_id = f"{source}#c{len(chunks):04d}"
            chunks.append(make_chunk(chunk_id, piece, source, covered, titles[covered[0]], chunking))
        if end >= len(full):
            break
        # Step back by `overlap` characters, then back to the start of that word,
        # so neighbouring chunks share at least `overlap` characters.
        next_start = end - overlap
        while next_start > start + 1 and not full[next_start - 1].isspace():
            next_start -= 1
        start = max(next_start, start + 1)  # always move forward
    return chunks


STRATEGIES = {"page": chunk_by_page, "fixed": chunk_fixed}


def chunk_document(text: str, source: str, chunking: dict[str, Any]) -> list[dict[str, Any]]:
    """Split one extracted document into chunk records.

    text: contents of one processed .txt file.
    source: the file's path relative to processed_dir, without suffix.
    chunking: the config["chunking"] section.
    """
    strategy = STRATEGIES.get(chunking["strategy"])
    if strategy is None:
        raise ValueError(f"Unknown chunking strategy {chunking['strategy']!r}. Use one of {sorted(STRATEGIES)}")
    chunks = strategy(split_pages(text), source, chunking)
    # Very short chunks (title or divider slides) carry little meaning but can still match a query.
    return [chunk for chunk in chunks if len(chunk["text"]) >= chunking["min_chars"]]


def settings_for(source: str, chunking: dict[str, Any]) -> dict[str, Any]:
    """The chunking settings for one file: the defaults, updated by the longest matching override."""
    settings = {k: v for k, v in chunking.items() if k != "overrides"}
    matches = [
        folder for folder in chunking.get("overrides") or {}
        if (source.lower() + "/").startswith(folder.strip("/").lower() + "/")
    ]
    if matches:
        settings.update(chunking["overrides"][max(matches, key=len)])
    return settings


def chunk_all(processed_dir: Path, out_path: Path, chunking: dict[str, Any]) -> int:
    """Chunk every .txt under processed_dir, write JSONL to out_path, return the chunk count.

    chunking is the config["chunking"] section, including any per-folder overrides.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with out_path.open("w", encoding="utf-8") as out:
        for path in sorted(processed_dir.rglob("*.txt")):
            source = path.relative_to(processed_dir).with_suffix("").as_posix()
            settings = settings_for(source, chunking)
            for chunk in chunk_document(path.read_text(encoding="utf-8"), source, settings):
                out.write(json.dumps(chunk, ensure_ascii=False) + "\n")
                count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Chunk data/processed into a JSONL file")
    parser.add_argument("--config", default="baseline", help="name of configs/<name>.yaml")
    args = parser.parse_args()
    config = load_config(args.config)
    paths = config["paths"]
    count = chunk_all(Path(paths["processed_dir"]), Path(paths["chunks"]), config["chunking"])
    print(f"Wrote {count} chunks to {paths['chunks']}")


if __name__ == "__main__":
    main()
