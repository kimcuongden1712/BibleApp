"""Build a traceable chapter draft from bb.pages.jsonl; never infer verse text.

The observed source has uppercase book/chapter headings with an optional colon.
Verse numbers are collected as candidates only: text extraction does not retain
the typography needed to separate every verse, section heading and note safely.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re


PARSER_VERSION = "0.1.1"
HEADING_RE = re.compile(r"\s*(.+?)\s+([1-9]\d{0,2})\s*(:?)\s*\Z")
VERSE_RE = re.compile(r"(?<![\w:])([1-9]\d{0,2})([ \t]*)(?=[^\W\d_]|[“‘\"●])")
HANGUL_RE = re.compile(r"[\u1100-\u11ff\u3130-\u318f\uac00-\ud7af]")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def heading(text: str) -> tuple[str, int, bool] | None:
    match = HEADING_RE.fullmatch(text)
    if match and match[1].isupper() and any(c.isalpha() for c in match[1]):
        return match[1], int(match[2]), bool(match[3])
    return None


def dump_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def verify_source_lines(rows: list[dict], books: list[dict], unassigned: list[dict]) -> dict:
    """Reconstruct every source line independently from the proposed output."""
    original = {(r["page"], r["line"]): r["text"] for r in rows}
    reconstructed: dict[tuple[int, int], str] = {}

    def put(page: int, line: int, text: str) -> None:
        key = (page, line)
        if key in reconstructed:
            raise ValueError(f"Source line assigned more than once: {key}")
        reconstructed[key] = text

    for row in unassigned:
        put(row["page"], row["line"], row["text"])
    chapter_ids = set()
    for book in books:
        for title in book["title_occurrences"]:
            put(title["page"], title["line"], title["text"])
        for chapter in book["chapters"]:
            if chapter["id"] in chapter_ids:
                raise ValueError(f"Duplicate chapter ID: {chapter['id']}")
            chapter_ids.add(chapter["id"])
            row = chapter["source_heading"]
            put(row["page"], row["line"], row["text"])
            for block in chapter["blocks"]:
                lines = block["text"].split("\n")
                if len(lines) != block["line_end"] - block["line_start"] + 1:
                    raise ValueError("Body block line range does not match its text.")
                for number, text in enumerate(lines, block["line_start"]):
                    put(block["page"], number, text)
            for marker in chapter["verse_candidates"]:
                text = original[(marker["page"], marker["line"])]
                token = text[marker["column_start"] - 1:marker["column_after_marker"] - 1]
                if token.strip() != marker["label"]:
                    raise ValueError("Verse candidate does not point to its source marker.")
    if reconstructed != original:
        raise ValueError("Exact source-line reconstruction failed.")
    return {"every_source_line_reconstructed_exactly": True,
            "source_line_count_including_blank_lines": len(original),
            "unique_chapter_ids": len(chapter_ids), "candidate_source_positions_valid": True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("output/bible/bb.pages.jsonl"))
    parser.add_argument("--output", type=Path, default=Path("output/bible"))
    args = parser.parse_args()
    source = args.input.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    pages = [json.loads(line) for line in source.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not pages or [p["page"] for p in pages] != list(range(1, len(pages) + 1)):
        raise ValueError("Input page IDs must be complete, unique and ordered from 1.")
    if any(p["char_count"] != len(p["text"]) for p in pages):
        raise ValueError("Input char_count does not match page text.")

    rows = [
        {"page": page["page"], "line": number, "text": text}
        for page in pages
        for number, text in enumerate(page["text"].splitlines(), 1)
    ]
    detected = {i: value for i, row in enumerate(rows) if (value := heading(row["text"]))}
    if not detected:
        raise ValueError("No headings matching the observed source pattern were found.")

    # A standalone book title is recognized only immediately before that book's
    # chapter 1, allowing blank lines. It is retained separately, never discarded.
    book_title_indices: set[int] = set()
    next_nonblank: int | None = None
    for i in range(len(rows) - 1, -1, -1):
        if not rows[i]["text"].strip():
            continue
        if next_nonblank in detected:
            name, number, _ = detected[next_nonblank]
            if number == 1 and rows[i]["text"].strip() == name:
                book_title_indices.add(i)
        next_nonblank = i

    books: list[dict] = []
    by_name: dict[str, dict] = {}
    current: dict | None = None
    unassigned: list[dict] = []
    counts: Counter = Counter()
    exceptions: list[dict] = []
    reading = [
        "BẢN THẢO ĐỌC — CHƯA HIỆU ĐÍNH TOÀN BỘ VỚI PDF",
        "Giữ nguyên chữ, khoảng trắng bất thường, tiêu đề, ký hiệu và phần nhiều ngôn ngữ.",
        "Nhãn sách/chương được nhận diện từ nguồn; ranh giới câu/chú thích chưa được duyệt.",
        "Các dòng [TRANG PDF ...] và ===== ... ===== là nhãn truy vết được thêm vào.",
        "",
    ]
    reading_page: int | None = None

    for i, row in enumerate(rows):
        text = row["text"]
        if text.strip():
            counts["source_nonblank_lines"] += 1
        else:
            counts["source_blank_lines"] += 1
        if i in book_title_indices:
            name = text.strip()
            # The same title will be attached when its chapter heading is met.
            counts["standalone_book_title_lines"] += 1
            continue
        if i in detected:
            name, number, colon = detected[i]
            if name not in by_name:
                book = {"id": f"source-book-{len(books) + 1:03d}", "name": name,
                        "title_occurrences": [], "chapters": []}
                by_name[name] = book
                books.append(book)
            book = by_name[name]
            current = {
                "id": f"{book['id']}-chapter-{number}", "number": number,
                "status": "chapter_draft_unproofread",
                "source_heading": dict(row), "source_pages": [row["page"]],
                "blocks": [], "verse_candidates": [],
                "verse_status": "candidates_only_not_verified_verse_boundaries",
                "notes_status": "section_headings_and_notes_not_separated_from_body",
            }
            book["chapters"].append(current)
            counts["chapter_heading_lines"] += 1
            if not colon:
                exceptions.append({"type": "heading_without_colon", "severity": "info",
                                   "book": name, "chapter": number, "page": row["page"],
                                   "line": row["line"], "action": "preserved_observed_source_variant"})
            reading.extend(["", f"===== {name} {number} ====="])
            reading_page = None
            continue
        if current is None:
            unassigned.append(dict(row))
            if text.strip():
                counts["unassigned_nonblank_lines"] += 1
        else:
            if text.strip():
                counts["body_nonblank_lines"] += 1
            if row["page"] not in current["source_pages"]:
                current["source_pages"].append(row["page"])
            blocks = current["blocks"]
            if blocks and blocks[-1]["page"] == row["page"] and blocks[-1]["line_end"] + 1 == row["line"]:
                blocks[-1]["text"] += "\n" + text
                blocks[-1]["line_end"] = row["line"]
            else:
                blocks.append({"page": row["page"], "line_start": row["line"],
                               "line_end": row["line"], "text": text})
            for match in VERSE_RE.finditer(text):
                current["verse_candidates"].append({
                    "label": match[1], "page": row["page"], "line": row["line"],
                    "column_start": match.start() + 1, "column_after_marker": match.end() + 1,
                    "marker_style": "spaced" if match[2] else "attached",
                })
        if reading_page != row["page"]:
            reading.append(f"[TRANG PDF {row['page']:04d}]")
            reading_page = row["page"]
        reading.append(text)

    for i in sorted(book_title_indices):
        by_name[rows[i]["text"].strip()]["title_occurrences"].append(dict(rows[i]))

    candidate_count = 0
    chapters_with_sequence_issue = 0
    for book in books:
        numbers = [c["number"] for c in book["chapters"]]
        if numbers != list(range(1, max(numbers) + 1)):
            exceptions.append({"type": "chapter_sequence_requires_review", "severity": "review",
                               "book": book["name"], "observed_numbers": numbers})
        for chapter in book["chapters"]:
            labels = [int(c["label"]) for c in chapter["verse_candidates"]]
            candidate_count += len(labels)
            sequential = bool(labels) and labels == list(range(1, max(labels) + 1))
            chapter["candidate_numbers_contiguous_from_one"] = sequential
            if not sequential:
                chapters_with_sequence_issue += 1
                expected = 1
                transitions = []
                for marker in chapter["verse_candidates"]:
                    value = int(marker["label"])
                    if value != expected:
                        transitions.append({"expected_after_previous_candidate": expected,
                                            "observed": value, "page": marker["page"],
                                            "line": marker["line"]})
                    expected = value + 1
                exceptions.append({"type": "verse_candidate_sequence_requires_review", "severity": "review",
                                   "book": book["name"], "chapter": chapter["number"],
                                   "candidate_count": len(labels), "transitions": transitions})

    counts["unassigned_nonblank_lines"] += 0
    accounted = sum(counts[k] for k in ("standalone_book_title_lines", "chapter_heading_lines",
                                      "body_nonblank_lines", "unassigned_nonblank_lines"))
    if accounted != counts["source_nonblank_lines"]:
        raise ValueError("Nonblank source-line accounting failed.")
    if counts["unassigned_nonblank_lines"]:
        exceptions.append({"type": "unassigned_nonblank_source_lines", "severity": "review",
                           "count": counts["unassigned_nonblank_lines"]})
    hangul_pages = [p["page"] for p in pages if HANGUL_RE.search(p["text"])]
    limitations = [
        "Draft only: no full comparison with PDF and no verified translation identity.",
        "Verse candidates record number positions, not verified verse text or verse counts.",
        "Contiguous candidate numbers do not prove correct boundaries or completeness.",
        "Section headings, explanatory material and footnotes remain in body blocks pending review.",
        "Original wording, unusual spacing, hyphens, bullets and Korean text are not corrected or removed.",
        "Source line and column references address extracted text; visual coordinates are not available.",
        "No external canon, chapter count or verse count is used to add, remove or repair content.",
    ]
    source_info = {"pages_file": source.name, "pages_sha256": sha256(source), "page_count": len(pages)}
    raw_manifest = source.with_name("bb.manifest.json")
    if raw_manifest.exists():
        manifest = json.loads(raw_manifest.read_text(encoding="utf-8"))
        expected_pages_hash = manifest.get("files", {}).get("pages", {}).get("sha256")
        if expected_pages_hash and expected_pages_hash != source_info["pages_sha256"]:
            raise ValueError("Input JSONL checksum does not match the extraction manifest.")
        source_info["source_pdf_sha256"] = manifest.get("source_sha256")
    verification = verify_source_lines(rows, books, unassigned)
    structured = {"schema_version": "0.1", "parser_version": PARSER_VERSION,
                  "status": "draft_not_release_ready", "source": source_info,
                  "limitations": limitations, "unassigned_blocks": unassigned, "books": books}
    structured_path = output / "bb.structured.json"
    reading_path = output / "bb.reading.txt"
    dump_json(structured_path, structured)
    reading_path.write_text("\n".join(reading) + "\n", encoding="utf-8")
    report = {
        "status": "draft_requires_content_review", "release_ready": False,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "parser_version": PARSER_VERSION, "script_sha256": sha256(Path(__file__)),
        "source": source_info,
        "verification": verification,
        "summary": {"books_observed": len(books), "chapter_headings_observed": len(detected),
                    "verse_number_candidates": candidate_count, "verified_verses": 0,
                    "chapters_with_candidate_sequence_issue": chapters_with_sequence_issue,
                    "hangul_pages": hangul_pages, "all_nonblank_source_lines_accounted_for": True,
                    "line_accounting": dict(counts)},
        "book_summary": [{"name": b["name"], "chapter_count": len(b["chapters"]),
                          "first_page": b["chapters"][0]["source_heading"]["page"],
                          "last_page": b["chapters"][-1]["source_pages"][-1]} for b in books],
        "exceptions": exceptions, "limitations": limitations,
        "files": {p.name: {"size_bytes": p.stat().st_size, "sha256": sha256(p)}
                  for p in (structured_path, reading_path)},
    }
    report_path = output / "bb.structure-report.json"
    dump_json(report_path, report)
    print(json.dumps({"summary": report["summary"], "report": str(report_path)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
