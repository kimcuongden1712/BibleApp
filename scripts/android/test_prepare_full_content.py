"""Full-corpus preservation and boundary tests; no SDK, network or PDF password."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import tempfile
import unittest

from prepare_full_content import (
    EXCLUDED, EXPECTED_GAPS, EXPECTED_RANGES, FullContentError, ROOT, SPACING,
    STATUS, build_full, chapter_lines, derive_chapter, encoded, find_markers,
    load_json, package_full, sha, apply_editorial_corrections, DEFAULT_CORRECTIONS,
)
from separate_headings import project_text


INPUTS = (ROOT / "output/bible/bb.structured.json", ROOT / "output/bible/bb.pages.jsonl",
          ROOT / "output/bible/bb.manifest.json", ROOT / "design/prototype-data.json")


class FullContentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.report, cls.source_map = build_full(*INPUTS)
        cls.structured = load_json(INPUTS[0])
        cls.chapters = {(chapter["bookId"], chapter["chapter"]): chapter for chapter in cls.data["chapters"]}
        cls.maps = {(chapter["bookId"], chapter["chapter"]): chapter for chapter in cls.source_map["chapters"]}
        cls.original = {(book["id"], chapter["number"]): chapter
                        for book in cls.structured["books"] for chapter in book["chapters"]}
        cls.source_rows = {(line["page"], line["line"]): line["text"]
                           for chapter in cls.original.values() for line in chapter_lines(chapter)}

    def test_every_observed_book_and_chapter_has_complete_reading_content(self):
        catalog = load_json(INPUTS[3])["books"]
        self.assertEqual(catalog, self.data["books"])
        self.assertEqual(66, len(catalog))
        self.assertEqual(1189, len(self.chapters))
        for book in catalog:
            for number in range(1, book["chapters"] + 1):
                chapter = self.chapters[book["id"], number]
                self.assertTrue(chapter["verses"])
                self.assertTrue(all(verse["text"].strip() for verse in chapter["verses"]))
        self.assertEqual({"books": 66, "chapters": 1189, "verse_units": 31082,
                          "covered_verse_labels": 31086, "range_units": 4, "source_gaps": 15}, self.report["counts"])

    def test_combined_labels_keep_one_shared_original_text_unit(self):
        ranges = set()
        for key, chapter in self.chapters.items():
            for verse in chapter["verses"]:
                if verse["endNumber"] != verse["number"]:
                    ranges.add((*key, verse["number"], verse["endNumber"]))
                    self.assertFalse(any(other["number"] == verse["endNumber"] for other in chapter["verses"]))
        self.assertEqual(EXPECTED_RANGES, ranges)
        verse = self.chapters["source-book-018", 39]["verses"][0]
        self.assertEqual((1, 2), (verse["number"], verse["endNumber"]))
        self.assertIn("Con có thể săn mồi cho sư tử", verse["text"])

    def test_absent_source_labels_are_explicit_gaps_not_invented_verses(self):
        gaps = {(gap["bookId"], gap["chapter"], gap["number"]) for gap in self.report["absent_source_labels"]}
        self.assertEqual(EXPECTED_GAPS, gaps)
        for book_id, chapter_number, missing in gaps:
            self.assertFalse(any(verse["number"] <= missing <= verse["endNumber"]
                                 for verse in self.chapters[book_id, chapter_number]["verses"]))

    def test_every_chapter_body_reconstructs_exactly_from_prefix_markers_and_text(self):
        for key, original in self.original.items():
            body = "".join(line["text"] + "\n" for line in chapter_lines(original))
            mapped, chapter = self.maps[key], self.chapters[key]
            result = mapped["sourcePrefix"] + "".join(marker["sourceMarker"]["rawMarker"] + marker.get("originalText", verse["text"])
                for marker, verse in zip(mapped["verseSources"], chapter["verses"]))
            self.assertEqual(body, result, key)
            self.assertEqual(hashlib.sha256(body.encode("utf-8")).hexdigest(), mapped["source_body_sha256"])
        self.assertTrue(self.report["source_accounting"]["every_source_line_reconstructed_exactly"])
        self.assertEqual(66440, self.report["source_accounting"]["source_line_count"])

    def test_every_verse_text_resolves_to_exact_source_columns_and_line_breaks(self):
        for key, chapter in self.chapters.items():
            for verse, mapping in zip(chapter["verses"], self.maps[key]["verseSources"]):
                parts = []
                for span in mapping["sourceLines"]:
                    line = self.source_rows[span["page"], span["line"]]
                    parts.append(line[span["columnStart"] - 1:span["columnEndExclusive"] - 1])
                    if span["newlineAfter"]:
                        parts.append("\n")
                self.assertEqual(mapping.get("originalText", verse["text"]), "".join(parts), (key, verse["number"]))

    def test_confirmed_revelation_spacing_is_fixed_and_original_text_is_retained(self):
        verse = next(v for v in self.chapters["source-book-066", 1]["verses"] if v["number"] == 7)
        mapping = next(v for v in self.maps["source-book-066", 1]["verseSources"] if v["number"] == 7)
        self.assertIn("Kìa, ngài sẽ cưỡi mây mà đến.", verse["text"])
        self.assertNotIn("s ẽ", verse["text"])
        self.assertIn("Kìa, ngài s ẽ cưỡi mây mà đ ến.", mapping["originalText"])
        self.assertEqual(3, len(mapping["editorialCorrections"]))

    def test_every_editorial_change_replays_exactly_without_changing_letters(self):
        count = 0
        for key, chapter in self.chapters.items():
            for verse, mapping in zip(chapter["verses"], self.maps[key]["verseSources"]):
                original = mapping.get("originalText", verse["text"])
                edits=mapping.get('editorialCorrections',[])
                for edit in edits:
                    start=edit['originalOffset']
                    self.assertEqual(edit['before'],original[start:start+len(edit['before'])])
                    self.assertEqual(re.sub(r'[ \t]','',edit['before']),re.sub(r'[ \t]','',edit['after']))
                count+=len(edits)
                self.assertEqual(project_text(original,edits,deepcopy(mapping.get('headingRemovals',[]))),verse['text'])
        self.assertEqual(self.report["editorial_corrections"]["applied_count"], count)
        self.assertGreater(count, 3)

    def original_projection(self):
        data, mapping = deepcopy(self.data), deepcopy(self.source_map)
        for chapter in data["chapters"]:
            maps = self.maps[chapter["bookId"], chapter["chapter"]]["verseSources"]
            for verse, source in zip(chapter["verses"], maps):
                verse["text"] = source.get("originalText", verse["text"])
        pages = [json.loads(line) for line in INPUTS[1].read_text("utf-8").splitlines()]
        return data, mapping, pages

    def test_changed_editorial_source_anchor_is_rejected(self):
        data, mapping, pages = self.original_projection()
        ledger = load_json(DEFAULT_CORRECTIONS)
        ledger["corrections"][0]["source"]["columnStart"] += 1
        with self.assertRaisesRegex(FullContentError, "source columns"):
            apply_editorial_corrections(data, mapping, pages, ledger)

    def test_editorial_overlay_rejects_wording_changes(self):
        data, mapping, pages = self.original_projection()
        ledger = load_json(DEFAULT_CORRECTIONS)
        ledger["corrections"][0]["after"] = "different wording"
        with self.assertRaisesRegex(FullContentError, "spacing-only"):
            apply_editorial_corrections(data, mapping, pages, ledger)

    def test_unreviewed_spacing_pattern_is_not_automatically_joined(self):
        data, mapping, pages = self.original_projection()
        ledger = load_json(DEFAULT_CORRECTIONS)
        ledger["corrections"][0]["before"] = "Đức Chúa"
        ledger["corrections"][0]["after"] = "ĐứcChúa"
        with self.assertRaisesRegex(FullContentError, "pattern was not reviewed"):
            apply_editorial_corrections(data, mapping, pages, ledger)

    def test_spacing_audit_keeps_unreviewed_candidates_separate(self):
        audit = self.source_map["spacing_audit"]
        self.assertGreater(audit["remaining_candidate_occurrences"], 0)
        self.assertLess(audit["remaining_candidate_occurrences"], audit["candidate_occurrences"])
        self.assertTrue(any(row["status"] == "corrected_by_source_anchored_ledger" for row in audit["occurrences"]))

    def test_spacing_repairs_change_identity_only_and_preserve_raw_markers(self):
        self.assertEqual(2, len(self.report["spacing_identity_corrections"]))
        for _, (book, chapter, raw, number, expected_line) in SPACING.items():
            mapped = next(verse for verse in self.maps[book, chapter]["verseSources"] if verse["number"] == number)
            self.assertEqual(raw, mapped["sourceMarker"]["rawMarker"])
            self.assertIn(raw, expected_line)
            self.assertEqual("spaced_digits_joined_for_identity_only", mapped["sourceMarker"]["identityCorrection"])

    def test_parenthesized_markers_are_recovered_without_removing_parentheses(self):
        examples = [("source-book-002", 9, 31), ("source-book-004", 5, 21), ("source-book-066", 20, 5)]
        for book, chapter, number in examples:
            verse = next(verse for verse in self.chapters[book, chapter]["verses"] if verse["number"] == number)
            self.assertTrue(verse["text"].startswith("("))

    def test_false_numeric_candidates_remain_source_content_and_never_become_markers(self):
        self.assertEqual(7, len(self.report["excluded_false_candidates"]))
        excluded_positions = {(event["page"], event["line"], event["label"])
                              for event in self.report["excluded_false_candidates"]}
        self.assertEqual(set(EXCLUDED), excluded_positions)
        markers = {(verse["sourceMarker"]["page"], verse["sourceMarker"]["line"],
                    verse["sourceMarker"]["rawMarker"].strip())
                   for chapter in self.source_map["chapters"] for verse in chapter["verseSources"]}
        self.assertTrue(markers.isdisjoint(excluded_positions))
        verse = next(verse for verse in self.chapters["source-book-014", 9]["verses"] if verse["number"] == 13)
        self.assertIn("666 ta-lâng", verse["text"])

    def test_middle_headings_and_multilingual_material_are_retained_and_flagged(self):
        verse = next(verse for verse in self.chapters["source-book-001", 1]["verses"] if verse["number"] == 25)
        self.assertNotIn("Sự sáng tạo loài người", verse["text"])
        self.assertTrue(any('Sự sáng tạo loài người' in section['title'] for section in self.chapters['source-book-001',1]['sections']))
        self.assertTrue(all(chapter["notes_status"] == "source_font_headings_separated_with_provenance_not_full_proofreading"
                            for chapter in self.chapters.values()))
        hangul = re.compile(r"[\u1100-\u11ff\u3130-\u318f\uac00-\ud7af]")
        original_count = sum(len(hangul.findall(line["text"])) for chapter in self.original.values() for line in chapter_lines(chapter))
        packaged_count = sum(len(hangul.findall(verse["text"])) for chapter in self.chapters.values() for verse in chapter["verses"])
        packaged_count += sum(len(hangul.findall(section["title"])) for chapter in self.chapters.values() for section in chapter["sections"])
        self.assertGreater(original_count, 0)
        self.assertEqual(original_count, packaged_count)

    def test_numbers_one_summary_and_both_notes_are_separate_from_scripture(self):
        chapter=self.chapters['source-book-004',1]
        self.assertEqual(['Chuẩn bị ra đi (1:1 – 10:10)','Kiểm tra dân số','Bộ tộc Lê-vi'],[s['title'] for s in chapter['sections']])
        self.assertEqual([1,1,47],[s['beforeVerse'] for s in chapter['sections']])
        for label in ['Chuẩn bị ra đi','Kiểm tra dân số','Bộ tộc Lê-vi']:
            self.assertFalse(any(label in verse['text'] for verse in chapter['verses']))

    def test_every_bold_body_line_has_an_exact_preserved_section_source(self):
        style=load_json(ROOT/'output/bible/pdf-typography.json')
        body={(line['page'],line['line']) for chapter in self.original.values() for line in chapter_lines(chapter)}
        expected={(page['page'],row['line']) for page in style['pages'] for row in page['styled_lines'] if row['all_bold'] and (page['page'],row['line']) in body}
        actual={(part['page'],part['line']) for c in self.source_map['chapters'] for section in c['sectionSources'] for part in section['parts']}
        self.assertTrue(expected<=actual)
        self.assertEqual(2422,self.report['heading_audit']['pages_scanned'])
        self.assertTrue(self.report['heading_audit']['source_page_text_checksums_match'])

    def test_within_verse_headers_use_exact_bounded_utf16_offsets(self):
        found=[]
        for chapter in self.chapters.values():
            for section in chapter['sections']:
                if 'withinVerse' not in section:continue
                verse=next(v for v in chapter['verses'] if v['number']==section['withinVerse'])
                self.assertEqual('at_offset',section['placement'])
                self.assertLessEqual(section['offset'],len(verse['text'].encode('utf-16-le'))//2)
                self.assertNotIn(section['title'],verse['text'])
                found.append(section)
        self.assertEqual(6,len(found))

    def test_runtime_asset_is_compact_without_duplicate_chapter_raw_text_or_source_map(self):
        raw = encoded(self.data)
        self.assertLess(len(raw), 11_000_000)
        self.assertTrue(all("source_text" not in chapter and "sourcePrefix" not in chapter for chapter in self.chapters.values()))
        self.assertTrue(all("sourceLines" not in verse and "sourceMarker" not in verse
                            for chapter in self.chapters.values() for verse in chapter["verses"]))
        self.assertEqual(STATUS, self.data["source"]["status"])
        self.assertFalse(self.data["source"]["releaseReady"])

    def test_output_is_deterministic_and_manifest_hashes_match_asset_and_source_map(self):
        with tempfile.TemporaryDirectory() as name:
            output = Path(name) / "output/bible/android-full"
            first, report = package_full(*INPUTS, output)
            before = {path.name: path.read_bytes() for path in output.iterdir()}
            second, _ = package_full(*INPUTS, output)
            self.assertEqual(before, {path.name: path.read_bytes() for path in output.iterdir()})
            self.assertEqual(first, second)
            self.assertEqual(first["asset_sha256"], sha(output / "bible_content.json"))
            self.assertEqual(report["source_map"]["sha256"], sha(output / "source-map.json"))
            self.assertFalse(first["release_ready"])

    def test_debug_output_contains_only_runtime_asset_and_manifest(self):
        with tempfile.TemporaryDirectory() as name:
            output = Path(name) / "src/debug/assets"
            package_full(*INPUTS, output)
            self.assertEqual({"bible_content.json", "bible_content.manifest.json"}, {path.name for path in output.iterdir()})

    def test_unsafe_release_main_and_arbitrary_output_are_rejected_before_reading(self):
        with tempfile.TemporaryDirectory() as name:
            absent = Path(name) / "absent.json"
            for suffix in ("src/main/assets", "src/release/assets", "output/random", "src/debug"):
                output = Path(name) / suffix
                with self.subTest(suffix=suffix), self.assertRaisesRegex(FullContentError, "release/main"):
                    package_full(absent, absent, absent, absent, output)
                self.assertFalse(output.exists())

    def test_changed_structured_source_fails_without_creating_output(self):
        with tempfile.TemporaryDirectory() as name:
            source = deepcopy(self.structured)
            source["books"][0]["chapters"][0]["blocks"][0]["text"] += "invented text"
            altered = Path(name) / "altered.json"
            altered.write_bytes(encoded(source))
            output = Path(name) / "output/bible/android-full"
            with self.assertRaisesRegex(FullContentError, "reconstruct"):
                package_full(altered, *INPUTS[1:], output)
            self.assertFalse(output.exists())

    def test_changed_source_status_is_never_promoted_to_release_ready(self):
        with tempfile.TemporaryDirectory() as name:
            source = deepcopy(self.structured)
            source["status"] = "approved"
            altered = Path(name) / "altered.json"
            altered.write_bytes(encoded(source))
            with self.assertRaisesRegex(FullContentError, "Unreviewed"):
                build_full(altered, *INPUTS[1:])

    def test_changed_page_hash_is_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            altered = Path(name) / "pages.jsonl"
            altered.write_bytes(INPUTS[1].read_bytes() + b"\n")
            with self.assertRaisesRegex(FullContentError, "page source hash"):
                build_full(INPUTS[0], altered, *INPUTS[2:])

    def test_spacing_correction_requires_exact_source_line_and_location(self):
        events = {"spacing": [], "excluded": [], "gaps": [], "ranges": []}
        with self.assertRaisesRegex(FullContentError, "source anchor"):
            find_markers([{"page": 2294, "line": 25, "text": "Changed 1 8Vì text"}], "source-book-050", 3, events)

    def test_overlapping_labels_are_rejected_instead_of_remapping_text(self):
        source = {"number": 1, "source_heading": {"page": 1, "line": 1, "text": "TEST 1:"},
            "source_pages": [1], "blocks": [{"page": 1, "line_start": 2, "line_end": 2,
                "text": "1-2Shared text 2Duplicate text"}]}
        with self.assertRaisesRegex(FullContentError, "overlap"):
            derive_chapter(source, {"id": "test-book", "name": "Test"}, {"spacing": [], "excluded": [], "gaps": [], "ranges": []})

    def test_duplicate_json_properties_and_sensitive_fields_are_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name) / "input.json"
            for raw in ('{"books":[],"books":[]}', '{"source":{"token":"placeholder"}}'):
                path.write_text(raw, encoding="utf-8")
                with self.subTest(raw=raw), self.assertRaises(FullContentError):
                    load_json(path)


if __name__ == "__main__":
    unittest.main()
