"""Derive a complete, source-reconstructable DEVELOPMENT corpus, not a release.

Python 3.10+ standard library. Source extracts remain immutable. Numeric gaps,
combined labels, unusual spacing and material not yet separated as headings are
retained. Observed marker identities and explicitly reviewed editorial corrections
are tracked separately; the original extracted files are never overwritten.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
import hashlib
import json
from pathlib import Path
import re
from typing import Any
from separate_headings import separate_source_headings

ROOT = Path(__file__).resolve().parents[2]
STATUS = "full_corpus_unreviewed"
PDF_SHA = "81c0c45531336d0693302433d520282a806c5cabffbfb2321619b3e04b5d52be"
PAGES_SHA = "2cb075fdececb152e58a430e7b8450a8a4645e10eae4e10feecea06e8c470763"
DEFAULT_CORRECTIONS = ROOT / "output/bible/editorial-corrections.json"
DEFAULT_TYPOGRAPHY = ROOT / "output/bible/pdf-typography.json"
VIETNAMESE_VOWELS = "aăâeêioôơuưyàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ"
SPLIT_SYLLABLE = re.compile(r"(?<!\w)(?:ngh|ch|gh|gi|kh|ng|nh|ph|qu|th|tr|[bcdđghklmnpqrstvx])[ \t]+["
                            + VIETNAMESE_VOWELS + r"][^\W\d_]*", re.UNICODE)
MARKER = re.compile(r'(?<![\w:])([1-9]\d{0,2}(?:-[1-9]\d{0,2})?)([ \t]*)(?=[^\W\d_]|[“‘"●(])')
# Exact raw lines, rather than a global replacement of words or digits.
SPACING = {
    (2294, 25): ("source-book-050", 3, "1 8", 18,
        "mực mà anh em th ấy trong chúng tôi. 1 8Vì tôi đã thư ờng nói điều nầy với anh em, bây gi ờ tôi "),
    (2318, 2): ("source-book-054", 5, "1 4", 14,
        "mách, xen vào chuy ện người khác, nói nh ững điều không đáng nói. 1 4Vì vậy, ta muốn những "),
}
EXCLUDED = {
    (164, 4, "13"): "màn dài khoảng 13 mét, rộng khoảng hai mét; cả mười một bức màn đều có kích cỡ như ",
    (696, 7, "3"): "(II Sử 36:11,12; Giê 52:1-3a) ",
    (767, 27, "666"): "13Số vàng mà vua Sa-lô-môn thu được hằng năm cân nặng khoảng hai mươi tấn(666 ta-lâng  ",
    (1954, 2, "43"): "(Mác 9:14-29; Lu-ca 9:37-43a) ",
    (2002, 15, "43"): "(Ma-thi-ơ 17:14-21; Lu-ca 9:37-43a) ",
    (2397, 23, "12"): "144000 người thuộc 12 bộ tộc được đóng ấn  ",
    (2400, 13, "5"): "Không được chết trong 5 tháng hoạn nạn  ",
}
EXPECTED_GAPS = {
    ("source-book-040", 17, 21), ("source-book-040", 18, 11), ("source-book-040", 23, 14),
    ("source-book-041", 7, 16), ("source-book-041", 9, 44), ("source-book-041", 9, 46),
    ("source-book-041", 11, 26), ("source-book-041", 15, 28), ("source-book-042", 17, 36),
    ("source-book-042", 23, 17), ("source-book-043", 5, 4), ("source-book-044", 8, 37),
    ("source-book-044", 15, 34), ("source-book-044", 24, 7), ("source-book-044", 28, 29),
}
EXPECTED_RANGES = {
    ("source-book-005", 13, 17, 18), ("source-book-007", 20, 27, 28),
    ("source-book-018", 39, 1, 2), ("source-book-019", 105, 5, 6),
}
LIMITATIONS = [
    "All observed books/chapters are included; complete extraction does not mean proofread, licensed or release-ready text.",
    "Verse boundaries are mechanically derived source markers, not independently approved scripture units.",
    "Source-font headings and prefix notes are separate display sections with exact source spans; unstyled inline notes and cross-references remain in scripture. This is not theological proofreading.",
    "Combined labels retain one shared text unit; missing source labels remain gaps, never filled from another edition.",
    "Raw source, line breaks, spelling, hyphens, punctuation and Korean text are preserved; approved spacing overlays are recorded separately with exact source anchors.",
]


class FullContentError(ValueError):
    """A source or packaging invariant is violated."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise FullContentError(message)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    def unique(pairs):
        value = {}
        for key, child in pairs:
            require(key not in value, "Duplicate JSON property")
            require(key.casefold() not in {"password", "passwd", "secret", "token", "api_key", "apikey", "credentials"},
                    "Credential fields are forbidden")
            value[key] = child
        return value
    value = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    require(isinstance(value, dict), "JSON root must be an object")
    return value


def chapter_lines(chapter: dict[str, Any]) -> list[dict[str, Any]]:
    lines = []
    for block in chapter["blocks"]:
        texts = block["text"].split("\n")
        require(len(texts) == block["line_end"] - block["line_start"] + 1,
                "Block line count differs from source coordinates")
        for index, text in enumerate(texts, block["line_start"]):
            lines.append({"page": block["page"], "line": index, "text": text})
    return lines


def source_spans(lines, starts, begin: int, end: int) -> list[dict[str, Any]]:
    """Map an exact substring to original columns; newlineAfter preserves joins."""
    result = []
    index = max(0, bisect_right(starts, begin) - 1)
    while index < len(lines) and starts[index] < end:
        row = lines[index]
        start = starts[index]
        stop = start + len(row["text"])
        a, z = max(begin, start), min(end, stop)
        newline = begin <= stop < end
        if a < z or newline:
            result.append({"page": row["page"], "line": row["line"],
                "columnStart": a - start + 1, "columnEndExclusive": max(a, z) - start + 1,
                "newlineAfter": newline})
        index += 1
    return result


def find_markers(lines, book_id, chapter_number, events):
    """Return offsets into unchanged text; never normalize the source string."""
    markers = []
    starts = []
    offset = 0
    for row in lines:
        starts.append(offset)
        text, page, line = row["text"], row["page"], row["line"]
        spacing = SPACING.get((page, line))
        ignored_span = None
        if spacing:
            expected_book, expected_chapter, raw, number, expected_line = spacing
            require(book_id == expected_book and chapter_number == expected_chapter and text == expected_line,
                    "Spacing-correction source anchor changed")
            require(text.count(raw) == 1, "Spacing correction is ambiguous")
            at = text.index(raw)
            ignored_span = (at, at + len(raw))
            markers.append({"start": offset + at, "after": offset + at + len(raw), "number": number,
                "endNumber": number, "rawMarker": raw, "page": page, "line": line,
                "columnStart": at + 1, "identityCorrection": "spaced_digits_joined_for_identity_only"})
            events["spacing"].append({"bookId": book_id, "chapter": chapter_number,
                "page": page, "line": line, "rawMarker": raw, "resolvedLabel": number,
                "expectedSourceLine": expected_line})
        for match in MARKER.finditer(text):
            if ignored_span and ignored_span[0] <= match.start() < ignored_span[1]:
                continue
            excluded = EXCLUDED.get((page, line, match[1]))
            if excluded is not None:
                require(text == excluded, "False-candidate exclusion source anchor changed")
                events["excluded"].append({"bookId": book_id, "chapter": chapter_number,
                    "page": page, "line": line, "label": match[1], "expectedSourceLine": excluded,
                    "action": "retained_in_source_text_not_a_verse_marker"})
                continue
            labels = match[1].split("-")
            number, end = int(labels[0]), int(labels[-1])
            require(number <= end, "Reversed combined source label")
            markers.append({"start": offset + match.start(), "after": offset + match.end(),
                "number": number, "endNumber": end, "rawMarker": match[0],
                "page": page, "line": line, "columnStart": match.start() + 1})
        offset += len(text) + 1
    return sorted(markers, key=lambda marker: marker["start"]), starts


def derive_chapter(source, book, events):
    lines = chapter_lines(source)
    body = "".join(row["text"] + "\n" for row in lines)
    markers, starts = find_markers(lines, book["id"], source["number"], events)
    require(bool(markers), "Chapter has no observed source markers")
    prefix = body[:markers[0]["start"]]
    verses = []
    expected = 1
    for index, marker in enumerate(markers):
        number, end_number = marker["number"], marker["endNumber"]
        require(number >= expected, "Verse markers overlap or run backwards")
        for missing in range(expected, number):
            events["gaps"].append({"bookId": book["id"], "chapter": source["number"], "number": missing,
                "reason": "No marker observed in extracted chapter body; no replacement text invented"})
        expected = end_number + 1
        if end_number != number:
            events["ranges"].append({"bookId": book["id"], "chapter": source["number"],
                "number": number, "endNumber": end_number, "rawMarker": marker["rawMarker"],
                "page": marker["page"], "line": marker["line"]})
        stop = markers[index + 1]["start"] if index + 1 < len(markers) else len(body)
        text = body[marker["after"]:stop]
        require(bool(text.strip()), "Observed marker has empty text")
        spans = source_spans(lines, starts, marker["after"], stop)
        verses.append({"number": number, "endNumber": end_number, "text": text,
            "sourcePages": sorted({marker["page"]} | {span["page"] for span in spans}),
            "sourceLines": spans, "sourceMarker": {key: value for key, value in marker.items()
                if key not in {"start", "after", "number", "endNumber"}}})
    reconstructed = prefix + "".join(verse["sourceMarker"]["rawMarker"] + verse["text"] for verse in verses)
    require(reconstructed == body, "Chapter source-text reconstruction failed")
    prefix_lines = source_spans(lines, starts, 0, len(prefix))
    sections = []
    if prefix.strip():
        sections.append({"beforeVerse": markers[0]["number"], "title": prefix,
            "sourcePages": sorted({line["page"] for line in prefix_lines}), "sourceLines": prefix_lines,
            "status": "source_prefix_not_independently_classified"})
    return {"bookId": book["id"], "bookName": book["name"], "chapter": source["number"],
        "title": next((line.strip() for line in prefix.splitlines() if line.strip()),
                      f"{book['name']} {source['number']}"),
        "verses": verses, "sections": sections, "sourcePages": source["source_pages"],
        "sourceHeading": source["source_heading"], "source_text": body, "sourcePrefix": prefix,
        "status": STATUS, "notes_status": "middle_headings_cross_references_notes_not_fully_separated"}


def verify_all_source_lines(structured, pages):
    original = {(page["page"], index): text for page in pages
                for index, text in enumerate(page["text"].splitlines(), 1)}
    reconstructed = {}
    def add(row):
        key = row["page"], row["line"]
        require(key not in reconstructed, "Source line assigned more than once")
        reconstructed[key] = row["text"]
    for row in structured["unassigned_blocks"]:
        add(row)
    for book in structured["books"]:
        for row in book["title_occurrences"]:
            add(row)
        for chapter in book["chapters"]:
            add(chapter["source_heading"])
            for row in chapter_lines(chapter):
                add(row)
    require(original == reconstructed, "Structured draft does not exactly reconstruct extracted source lines")
    return {"every_source_line_reconstructed_exactly": True, "source_line_count": len(original),
            "unassigned_source_lines": len(structured["unassigned_blocks"]),
            "unassigned_nonblank_source_lines": sum(bool(row["text"].strip()) for row in structured["unassigned_blocks"])}


def audit_split_spacing(pages):
    """Locate review candidates, not a dictionary or a license to join all words."""
    occurrences = []
    frequency = {}
    for page in pages:
        for line_number, text in enumerate(page["text"].splitlines(), 1):
            for match in SPLIT_SYLLABLE.finditer(text):
                candidate = match[0]
                frequency[candidate] = frequency.get(candidate, 0) + 1
                occurrences.append({"page": page["page"], "line": line_number,
                    "columnStart": match.start() + 1, "candidate": candidate,
                    "joinedSuggestion": re.sub(r"[ \t]+", "", candidate), "sourceLine": text,
                    "status": "candidate_requires_review_not_automatic_correction"})
    return {"status": "review_candidates_only", "method": "Lowercase Vietnamese consonant-only token followed by a vowel-start token",
        "limitations": ["Not a complete Vietnamese spelling audit; other splits can be missed.",
                        "Numbers, abbreviations or foreign-language text can yield false positives; no candidate is edited by this scan."],
        "candidate_occurrences": len(occurrences), "distinct_candidates": len(frequency),
        "pages_with_candidates": len({entry["page"] for entry in occurrences}),
        "frequency": [{"candidate": word, "count": count} for word, count in sorted(frequency.items(), key=lambda pair: (-pair[1], pair[0]))],
        "occurrences": occurrences}


def apply_editorial_corrections(data, source_map, pages, ledger):
    """Apply only approved, exact source-anchored edits after raw reconstruction.

    Source columns continue to address the immutable raw extraction. Only the
    changed units retain originalText so the reader text and source text remain
    explicitly distinguishable without duplicating the entire corpus.
    """
    require(ledger.get("schema_version") == "1.0", "Unsupported editorial correction schema")
    require(ledger.get("source_pdf_sha256") == PDF_SHA and ledger.get("pages_sha256") == PAGES_SHA,
            "Editorial correction source hash changed")
    corrections = ledger.get("corrections")
    require(isinstance(corrections, list), "Editorial corrections must be a list")
    reviewed_patterns = ledger.get("reviewed_patterns")
    require(isinstance(reviewed_patterns, list) and bool(reviewed_patterns), "Reviewed spacing patterns are required")
    require(len({entry.get("id") for entry in corrections}) == len(corrections), "Duplicate editorial correction ID")
    source_rows = {(page["page"], line): text for page in pages
                   for line, text in enumerate(page["text"].splitlines(), 1)}
    chapters = {(chapter["bookId"], chapter["chapter"]): chapter for chapter in data["chapters"]}
    maps = {(chapter["bookId"], chapter["chapter"]): chapter for chapter in source_map["chapters"]}
    grouped = {}
    for entry in corrections:
        require(entry.get("status") == "approved" and entry.get("approved_by") in {"product_owner", "coding_agent_source_review"},
                "Editorial correction is not explicitly approved")
        require(bool(entry.get("reason")) and bool(entry.get("source_instruction")), "Editorial correction rationale is required")
        key = entry["bookId"], entry["chapter"]
        chapter = chapters.get(key)
        require(chapter is not None, "Editorial correction chapter is absent")
        verse = next((verse for verse in chapter["verses"] if verse["number"] == entry["verse"]), None)
        mapping = next((verse for verse in maps[key]["verseSources"] if verse["number"] == entry["verse"]), None)
        require(verse is not None and mapping is not None, "Editorial correction verse is absent")
        before, after = entry["before"], entry["after"]
        require(isinstance(before, str) and bool(before) and isinstance(after, str) and bool(after), "Editorial correction text must be nonempty")
        require(before.casefold() in {pattern.casefold() for pattern in reviewed_patterns}, "Editorial correction pattern was not reviewed")
        require(before != after and before.replace(" ", "").replace("\t", "") == after.replace(" ", "").replace("\t", ""),
                "This editorial overlay permits spacing-only edits, not wording changes")
        anchor = entry["source"]
        raw_line = source_rows.get((anchor["page"], anchor["line"]))
        require(raw_line == anchor["expectedLine"], "Editorial correction source line changed")
        require(raw_line[anchor["columnStart"] - 1:anchor["columnStart"] - 1 + len(before)] == before,
                "Editorial correction source columns changed")
        require(verse["text"].count(before) == entry["expected_occurrences_in_verse"],
                "Editorial correction expected occurrence count changed")
        offset = 0
        raw_start = None
        for span in mapping["sourceLines"]:
            length = span["columnEndExclusive"] - span["columnStart"]
            if (span["page"], span["line"]) == (anchor["page"], anchor["line"]) and span["columnStart"] <= anchor["columnStart"] < span["columnEndExclusive"]:
                require(anchor["columnStart"] + len(before) <= span["columnEndExclusive"], "Editorial correction crosses a source span")
                raw_start = offset + anchor["columnStart"] - span["columnStart"]
            offset += length + int(span["newlineAfter"])
        require(raw_start is not None and verse["text"][raw_start:raw_start + len(before)] == before,
                "Editorial correction does not map to exact original verse text")
        grouped.setdefault((key, entry["verse"]), {"verse": verse, "mapping": mapping, "edits": []})["edits"].append(
            {"id": entry["id"], "originalOffset": raw_start, "before": before, "after": after,
             "source": anchor, "reason": entry["reason"], "approved_by": entry["approved_by"]})
    applied = []
    for (key, number), group in grouped.items():
        original = group["verse"]["text"]
        pieces, cursor = [], 0
        for edit in sorted(group["edits"], key=lambda edit: edit["originalOffset"]):
            start = edit["originalOffset"]
            require(start >= cursor, "Editorial corrections overlap")
            pieces.extend([original[cursor:start], edit["after"]])
            cursor = start + len(edit["before"])
            applied.append({"id": edit["id"], "bookId": key[0], "chapter": key[1], "verse": number,
                            "before": edit["before"], "after": edit["after"], "source": edit["source"],
                            "approved_by": edit["approved_by"], "reason": edit["reason"]})
        pieces.append(original[cursor:])
        group["verse"]["text"] = "".join(pieces)
        group["mapping"]["originalText"] = original
        group["mapping"]["editorialCorrections"] = group["edits"]
        group["mapping"]["display_text_sha256"] = hashlib.sha256(group["verse"]["text"].encode("utf-8")).hexdigest()
    return {"content_revision": ledger["content_revision"], "applied_count": len(applied),
            "changed_units": len(grouped), "corrections": applied,
            "source_columns_target": "Immutable raw text; originalText and editorialCorrections describe changed display units"}


def build_full(structured_path: Path, pages_path: Path, extraction_path: Path, catalog_path: Path,
               corrections_path: Path = DEFAULT_CORRECTIONS):
    structured = load_json(structured_path)
    extraction = load_json(extraction_path)
    catalog = load_json(catalog_path)
    require(extraction.get("source_sha256") == PDF_SHA, "Unsupported source PDF hash")
    require(structured["source"]["source_pdf_sha256"] == PDF_SHA, "Structured draft PDF provenance changed")
    require(sha(pages_path) == PAGES_SHA == structured["source"]["pages_sha256"], "Extracted page source hash changed")
    require(structured.get("status") == "draft_not_release_ready", "Unreviewed source status must be retained")
    pages = [json.loads(line) for line in pages_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    require(len(pages) == extraction["page_count"] == 2422, "Source page count changed")
    require([page["page"] for page in pages] == list(range(1, len(pages) + 1)), "Source pages must be unique and complete")
    require(all(page["char_count"] == len(page["text"]) for page in pages), "Source page char count mismatch")
    accounting = verify_all_source_lines(structured, pages)
    require(accounting["unassigned_nonblank_source_lines"] == 0, "Unassigned source text requires review")
    catalog_books = {book["id"]: book for book in catalog["books"]}
    events = {"spacing": [], "excluded": [], "gaps": [], "ranges": []}
    books, chapters = [], []
    for index, source_book in enumerate(structured["books"], 1):
        book_id = source_book["id"]
        require(book_id == f"source-book-{index:03d}", "Source book identity/order changed")
        require(book_id in catalog_books, "Book missing from preserved catalog")
        name = catalog_books[book_id]["name"]
        require(name.upper() == source_book["name"], "Catalog name differs from source heading")
        numbers = [chapter["number"] for chapter in source_book["chapters"]]
        require(numbers == list(range(1, len(numbers) + 1)), "Chapter numbering must be complete and ordered")
        require(catalog_books[book_id]["chapters"] == len(numbers), "Catalog chapter count differs from source")
        book = {"id": book_id, "name": name, "chapters": len(numbers)}
        books.append(book)
        chapters.extend(derive_chapter(chapter, book, events) for chapter in source_book["chapters"])
    actual_gaps = {(entry["bookId"], entry["chapter"], entry["number"]) for entry in events["gaps"]}
    actual_ranges = {(entry["bookId"], entry["chapter"], entry["number"], entry["endNumber"]) for entry in events["ranges"]}
    require(actual_gaps == EXPECTED_GAPS and len(events["gaps"]) == 15, "Observed source gaps differ from audited gaps")
    require(actual_ranges == EXPECTED_RANGES and len(events["ranges"]) == 4, "Combined labels differ from audited source ranges")
    require(len(events["spacing"]) == len(SPACING) and len(events["excluded"]) == len(EXCLUDED), "Not all source-anchored exceptions were applied")
    counts = {"books": len(books), "chapters": len(chapters),
        "verse_units": sum(len(chapter["verses"]) for chapter in chapters),
        "covered_verse_labels": sum(verse["endNumber"] - verse["number"] + 1 for chapter in chapters for verse in chapter["verses"]),
        "range_units": len(events["ranges"]), "source_gaps": len(events["gaps"])}
    require(counts == {"books": 66, "chapters": 1189, "verse_units": 31082, "covered_verse_labels": 31086,
                      "range_units": 4, "source_gaps": 15}, "Derived counts differ from observed audit; investigate, never fill content")
    source_map = {"editionId": f"bb-full-{PDF_SHA[:12]}-v1", "chapters": []}
    for chapter in chapters:
        source_map["chapters"].append({"bookId": chapter["bookId"], "chapter": chapter["chapter"],
            "sourceHeading": chapter.pop("sourceHeading"), "sourcePrefix": chapter.pop("sourcePrefix"),
            "source_body_sha256": hashlib.sha256(chapter.pop("source_text").encode("utf-8")).hexdigest(),
            "prefixSources": [section.pop("sourceLines") for section in chapter["sections"]],
            "verseSources": [{"number": verse["number"], "endNumber": verse["endNumber"],
                "sourceMarker": verse.pop("sourceMarker"), "sourceLines": verse.pop("sourceLines")}
                for verse in chapter["verses"]]})
    data = {"schemaVersion": "full-development-1", "editionId": f"bb-full-{PDF_SHA[:12]}-v1",
        "books": books, "chapters": chapters, "source": {"status": STATUS, "file": "BB.pdf", "sha256": PDF_SHA,
            "pageCount": len(pages), "chapterCount": len(chapters), "verseUnitCount": counts["verse_units"],
            "notes_status": "middle_headings_cross_references_notes_not_fully_separated", "releaseReady": False,
            "note": "Toàn bộ nội dung trích xuất; chưa hiệu đính toàn bộ hoặc xác minh quyền phát hành.",
            "layoutRules": ["Preserve exact source substrings and original line breaks.",
                            "Interpret two spaced numeric markers without changing raw source characters.",
                            "Keep combined labels as one text unit and preserve absent-label gaps."]}}
    report = {"status": "full_development_corpus_derived_unreviewed", "release_ready": False,
        "generator": "scripts/android/prepare_full_content.py", "counts": counts,
        "source_hashes": {"source_pdf_sha256": PDF_SHA, "pages_sha256": sha(pages_path),
            "structured_sha256": sha(structured_path), "extraction_manifest_sha256": sha(extraction_path),
            "catalog_sha256": sha(catalog_path)},
        "source_accounting": accounting | {"all_chapter_body_characters_reconstructed_exactly": True,
            "all_observed_chapters_packaged": True, "no_verse_text_invented": True},
        "spacing_identity_corrections": events["spacing"], "excluded_false_candidates": events["excluded"],
        "combined_source_labels": events["ranges"], "absent_source_labels": events["gaps"], "limitations": LIMITATIONS}
    source_map["source_hashes"] = report["source_hashes"]
    ledger = load_json(corrections_path)
    editorial = apply_editorial_corrections(data, source_map, pages, ledger)
    editorial["ledger"] = "output/bible/editorial-corrections.json"
    editorial["ledger_sha256"] = sha(corrections_path)
    report["editorial_corrections"] = editorial
    report["source_accounting"]["editorial_overlay_separately_tracked"] = True
    source_map["editorial_corrections"] = editorial
    data["source"]["contentRevision"] = editorial["content_revision"]
    data["source"]["editorialCorrectionsApplied"] = editorial["applied_count"]
    spacing_audit = audit_split_spacing(pages)
    resolved = {(entry["source"]["page"], entry["source"]["line"], entry["source"]["columnStart"]): entry["id"]
                for entry in ledger["corrections"]}
    for candidate in spacing_audit["occurrences"]:
        correction_id = resolved.get((candidate["page"], candidate["line"], candidate["columnStart"]))
        if correction_id:
            candidate["status"] = "corrected_by_source_anchored_ledger"
            candidate["correctionId"] = correction_id
    spacing_audit["remaining_candidate_occurrences"] = sum(
        entry["status"] == "candidate_requires_review_not_automatic_correction" for entry in spacing_audit["occurrences"])
    report["spacing_audit_summary"] = {key: value for key, value in spacing_audit.items() if key not in {"occurrences", "frequency"}}
    source_map["spacing_audit"] = spacing_audit
    typography=load_json(DEFAULT_TYPOGRAPHY)
    require(typography['source_pdf_sha256']==PDF_SHA and typography['source_pages_sha256']==PAGES_SHA,
            'Typography provenance changed')
    report['heading_audit']=separate_source_headings(data,source_map,pages,typography)
    report['heading_audit']['typography_sha256']=sha(DEFAULT_TYPOGRAPHY)
    source_map['heading_audit']=report['heading_audit']
    data['source']['contentRevision']=editorial['content_revision']+'-headings-1'
    report["spacing_review_summary"] = {key: value for key, value in audit_split_spacing(pages).items() if key != "occurrences"}
    return data, report, source_map


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def package_full(structured_path: Path, pages_path: Path, extraction_path: Path, catalog_path: Path, output_dir: Path,
                 corrections_path: Path = DEFAULT_CORRECTIONS):
    output_dir = output_dir.resolve()
    require(output_dir.parts[-3:] in {("src", "debug", "assets"), ("output", "bible", "android-full")},
            "Output must be output/bible/android-full or src/debug/assets; release/main packaging is forbidden")
    data, report, source_map = build_full(structured_path, pages_path, extraction_path, catalog_path, corrections_path)
    raw = encoded(data)
    manifest = {"schema_version": "1.0", "purpose": "debug_only_full_corpus", "content_status": STATUS,
        "edition_id": data["editionId"], "release_ready": False, "asset": "bible_content.json",
        "asset_sha256": hashlib.sha256(raw).hexdigest(), "source_pdf_sha256": PDF_SHA,
        "source_page_count": data["source"]["pageCount"], "counts": report["counts"],
        "generator": report["generator"], "source_hashes": report["source_hashes"], "limitations": LIMITATIONS,
        "content_revision": data['source']['contentRevision'],
        "heading_audit": report['heading_audit'],
        "editorial_corrections_ledger_sha256": report["editorial_corrections"]["ledger_sha256"]}
    report["asset_sha256"] = manifest["asset_sha256"]
    # Validation finishes before any generated directory/file is touched.
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "bible_content.json").write_bytes(raw)
    (output_dir / "bible_content.manifest.json").write_bytes(encoded(manifest))
    if output_dir.parts[-3:] == ("output", "bible", "android-full"):
        source_raw = encoded(source_map)
        report["source_map"] = {"file": "source-map.json", "sha256": hashlib.sha256(source_raw).hexdigest()}
        (output_dir / "source-map.json").write_bytes(source_raw)
        (output_dir / "bible_content.qa.json").write_bytes(encoded(report))
        (output_dir / "bible_content.spacing-audit.json").write_bytes(encoded(source_map["spacing_audit"]))
    return manifest, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structured", type=Path, default=ROOT / "output/bible/bb.structured.json")
    parser.add_argument("--pages", type=Path, default=ROOT / "output/bible/bb.pages.jsonl")
    parser.add_argument("--extraction-manifest", type=Path, default=ROOT / "output/bible/bb.manifest.json")
    parser.add_argument("--catalog", type=Path, default=ROOT / "design/prototype-data.json")
    parser.add_argument("--corrections", type=Path, default=DEFAULT_CORRECTIONS)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "output/bible/android-full")
    args = parser.parse_args()
    try:
        manifest, _ = package_full(args.structured, args.pages, args.extraction_manifest, args.catalog, args.output_dir, args.corrections)
    except (FullContentError, OSError, KeyError, json.JSONDecodeError) as error:
        parser.exit(1, f"Full-corpus packaging failed: {error}\n")
    print(json.dumps({"status": STATUS, "counts": manifest["counts"], "asset_sha256": manifest["asset_sha256"],
                      "release_ready": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
