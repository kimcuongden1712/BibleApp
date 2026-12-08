"""Package the source-linked, unreviewed Bible fixture for debug builds only.

Python 3.10+ standard library. The Android asset preserves the input JSON bytes;
the companion manifest describes development provenance, never release approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
STATUS = "prototype_only_unreviewed"
FORBIDDEN_KEYS = {"password", "passwd", "secret", "token", "api_key", "apikey", "credential", "credentials"}


class FixtureError(ValueError):
    """The debug sample does not satisfy the declared development contract."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise FixtureError(message)


def _integer(value: Any) -> bool:
    return type(value) is int and value > 0


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and "\x00" not in value


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        _require(key not in result, f"Duplicate JSON property: {key}")
        result[key] = value
    return result


def load_json(raw: bytes) -> dict[str, Any]:
    try:
        result = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise FixtureError("Fixture must be valid UTF-8 JSON") from error
    _require(isinstance(result, dict), "Fixture root must be an object")
    return result


def _check_sensitive_keys(value: Any) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            _require(str(key).casefold() not in FORBIDDEN_KEYS, "Credential fields are forbidden in the sample asset")
            _check_sensitive_keys(child)
    elif isinstance(value, list):
        for child in value:
            _check_sensitive_keys(child)


def _pages(value: Any, page_count: int, location: str) -> set[int]:
    _require(isinstance(value, list) and bool(value), f"{location}: sourcePages must be non-empty")
    _require(all(_integer(page) and page <= page_count for page in value), f"{location}: invalid source page")
    _require(len(value) == len(set(value)), f"{location}: duplicate source page")
    return set(value)


def validate_fixture(data: dict[str, Any], extraction_manifest: dict[str, Any]) -> dict[str, int]:
    """Check structure/provenance only; this does not proofread or license text."""
    _check_sensitive_keys(data)
    source = data.get("source")
    _require(isinstance(source, dict), "Source metadata is required")
    _require(source.get("status") == STATUS, "Only the explicitly unreviewed debug fixture is accepted")
    digest = source.get("sha256")
    _require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest) is not None, "Invalid source PDF SHA-256")
    _require(digest == extraction_manifest.get("source_sha256"), "Source PDF SHA-256 differs from extraction manifest")
    page_count = source.get("pageCount")
    _require(_integer(page_count), "Invalid source pageCount")
    _require(page_count == extraction_manifest.get("page_count"), "Source page count differs from extraction manifest")
    _require(_text(source.get("file")), "Source filename is required")

    books = data.get("books")
    chapters = data.get("chapters")
    _require(isinstance(books, list) and bool(books), "books must be a non-empty array")
    _require(isinstance(chapters, list) and bool(chapters), "chapters must be a non-empty array")
    book_map: dict[str, dict[str, Any]] = {}
    for book in books:
        _require(isinstance(book, dict), "Book must be an object")
        book_id = book.get("id")
        _require(_text(book_id), "Book id is required")
        _require(book_id not in book_map, "Duplicate book id")
        _require(_text(book.get("name")) and _integer(book.get("chapters")), "Invalid book name/chapter count")
        book_map[book_id] = book

    chapter_keys: set[tuple[str, int]] = set()
    verse_keys: set[tuple[str, int, int]] = set()
    for chapter in chapters:
        _require(isinstance(chapter, dict), "Chapter must be an object")
        book_id, number = chapter.get("bookId"), chapter.get("chapter")
        _require(isinstance(book_id, str) and book_id in book_map, "Chapter references unknown book")
        _require(_integer(number) and number <= book_map[book_id]["chapters"], "Invalid chapter number")
        _require(chapter.get("bookName") == book_map[book_id]["name"], "Chapter bookName differs from catalog")
        _require(chapter.get("status") == STATUS, "Chapter must retain its unreviewed debug status")
        _require(_text(chapter.get("title")), "Chapter title is required")
        chapter_key = (book_id, number)
        _require(chapter_key not in chapter_keys, "Duplicate book/chapter reference")
        chapter_keys.add(chapter_key)
        chapter_pages = _pages(chapter.get("sourcePages"), page_count, f"{book_id}:{number}")
        verses = chapter.get("verses")
        _require(isinstance(verses, list) and bool(verses), "Chapter verses must be non-empty")
        numbers: set[int] = set()
        for verse in verses:
            _require(isinstance(verse, dict), "Verse must be an object")
            verse_number = verse.get("number")
            _require(_integer(verse_number), "Verse number must be a positive integer")
            key = (book_id, number, verse_number)
            _require(key not in verse_keys, "Duplicate book/chapter/verse reference")
            verse_keys.add(key)
            numbers.add(verse_number)
            _require(_text(verse.get("text")), "Verse text must be a non-empty string")
            pages = _pages(verse.get("sourcePages"), page_count, f"{book_id}:{number}:{verse_number}")
            _require(pages <= chapter_pages, "Verse source pages are absent from chapter provenance")

        sections = chapter.get("sections", [])
        _require(isinstance(sections, list), "sections must be an array")
        for section in sections:
            _require(isinstance(section, dict) and _text(section.get("title")), "Invalid section heading")
            anchors = [section[field] for field in ("beforeVerse", "withinVerse") if field in section]
            _require(len(anchors) == 1 and _integer(anchors[0]) and anchors[0] in numbers, "Invalid section verse anchor")
            if "sourcePage" in section:
                _require(_integer(section["sourcePage"]) and section["sourcePage"] in chapter_pages, "Section source page is absent from chapter provenance")
            if "sourceLine" in section:
                _require(_integer(section["sourceLine"]), "Invalid section source line")

    _require(source.get("sampleChapterCount") == len(chapter_keys), "Declared sample chapter count differs from content")
    _require(source.get("sampleVerseCount") == len(verse_keys), "Declared sample verse count differs from content")
    return {"books": len(book_map), "chapters": len(chapter_keys), "verses": len(verse_keys)}


def package_sample(source_path: Path, extraction_manifest_path: Path, output_dir: Path) -> dict[str, Any]:
    """Write only to an Android src/debug/assets directory, never release/main."""
    output_dir = output_dir.resolve()
    _require(output_dir.parts[-3:] == ("src", "debug", "assets"), "Sample output must be src/debug/assets; release/main packaging is forbidden")
    source_raw = source_path.read_bytes()
    data = load_json(source_raw)
    extraction = load_json(extraction_manifest_path.read_bytes())
    counts = validate_fixture(data, extraction)
    asset_sha = hashlib.sha256(source_raw).hexdigest()
    manifest = {
        "schema_version": "1.0",
        "purpose": "debug_only_unreviewed_sample",
        "content_status": STATUS,
        "release_ready": False,
        "asset": "bible_sample.json",
        "asset_sha256": asset_sha,
        "source_fixture_sha256": asset_sha,
        "source_pdf_sha256": data["source"]["sha256"],
        "source_page_count": data["source"]["pageCount"],
        "counts": counts,
        "generator": "scripts/android/prepare_sample_content.py",
        "limitations": ["Development fixture only; not proofread or licensed for publication by this packaging step.", "Content bytes, headings and page provenance are preserved; no scripture wording is normalized."],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "bible_sample.json").write_bytes(source_raw)
    (output_dir / "bible_sample.manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "design/prototype-data.json")
    parser.add_argument("--extraction-manifest", type=Path, default=ROOT / "output/bible/bb.manifest.json")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "app/src/debug/assets")
    args = parser.parse_args()
    try:
        result = package_sample(args.source, args.extraction_manifest, args.output_dir)
    except (FixtureError, OSError) as error:
        parser.exit(1, f"Sample packaging failed: {error}\n")
    print(json.dumps({"status": "debug_fixture_packaged", "counts": result["counts"], "asset_sha256": result["asset_sha256"], "release_ready": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
