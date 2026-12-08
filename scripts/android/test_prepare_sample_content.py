"""Development-content contract tests; no Android SDK or external libraries."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from prepare_sample_content import FixtureError, ROOT, STATUS, load_json, package_sample, validate_fixture


def sample():
    return {
        "books": [{"id": "book-a", "name": "Sách mẫu", "chapters": 2}],
        "chapters": [{"bookId": "book-a", "bookName": "Sách mẫu", "chapter": 1,
            "title": "Tiêu đề", "status": STATUS, "sourcePages": [1, 2],
            "verses": [{"number": 1, "sourcePages": [1, 2], "text": "  Lời mẫu — giữ dấu và khoảng trắng.  "}],
            "sections": [{"beforeVerse": 1, "title": "Đoạn", "sourcePage": 1, "sourceLine": 2}]}],
        "source": {"status": STATUS, "file": "sample.pdf", "sha256": "a" * 64,
                   "pageCount": 2, "sampleChapterCount": 1, "sampleVerseCount": 1},
    }


EXTRACTION = {"source_sha256": "a" * 64, "page_count": 2}


class SampleContentTests(unittest.TestCase):
    def test_rejects_duplicate_json_properties(self):
        with self.assertRaisesRegex(FixtureError, "Duplicate JSON"):
            load_json(b'{"source": {}, "source": {}}')

    def test_rejects_duplicate_verse_reference(self):
        data = sample()
        data["chapters"][0]["verses"].append(deepcopy(data["chapters"][0]["verses"][0]))
        with self.assertRaisesRegex(FixtureError, "Duplicate book/chapter/verse"):
            validate_fixture(data, EXTRACTION)

    def test_rejects_unknown_book_and_mismatched_name(self):
        for value in ("unknown", "mismatch"):
            data = sample()
            data["chapters"][0]["bookId" if value == "unknown" else "bookName"] = value
            with self.subTest(value=value), self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)

    def test_rejects_page_outside_source_and_unmapped_chapter_page(self):
        for pages in ([3], [0], [True], [1, 1]):
            data = sample()
            data["chapters"][0]["verses"][0]["sourcePages"] = pages
            with self.subTest(pages=pages), self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)
        data = sample()
        data["chapters"][0]["sourcePages"] = [1]
        with self.assertRaisesRegex(FixtureError, "absent from chapter"):
            validate_fixture(data, EXTRACTION)

    def test_rejects_invalid_chapter_and_verse_numbers(self):
        for chapter, verse in ((3, 1), (0, 1), (1, 0), (1, True)):
            data = sample()
            data["chapters"][0]["chapter"] = chapter
            data["chapters"][0]["verses"][0]["number"] = verse
            with self.subTest(chapter=chapter, verse=verse), self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)

    def test_rejects_unproven_status_promotion_and_changed_source(self):
        for mutate in (
            lambda x: x["source"].update(status="approved"),
            lambda x: x["chapters"][0].update(status="release_ready"),
            lambda x: x["source"].update(sha256="b" * 64),
            lambda x: x["source"].update(pageCount=3),
        ):
            data = sample()
            mutate(data)
            with self.subTest(data=data), self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)

    def test_rejects_declared_count_or_section_provenance_mismatch(self):
        for mutate in (
            lambda x: x["source"].update(sampleVerseCount=2),
            lambda x: x["chapters"][0]["sections"][0].update(beforeVerse=2),
            lambda x: x["chapters"][0]["sections"][0].update(sourcePage=3),
        ):
            data = sample()
            mutate(data)
            with self.subTest(data=data), self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)

    def test_rejects_blank_text_and_credential_fields(self):
        for mutate in (
            lambda x: x["chapters"][0]["verses"][0].update(text="  "),
            lambda x: x["source"].update(password="not-a-real-credential"),
        ):
            data = sample()
            mutate(data)
            with self.assertRaises(FixtureError):
                validate_fixture(data, EXTRACTION)

    def test_release_or_main_output_is_forbidden_before_writing(self):
        with tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            for build_type in ("release", "main"):
                output = directory / "src" / build_type / "assets"
                with self.subTest(build_type=build_type), self.assertRaisesRegex(FixtureError, "release/main"):
                    package_sample(directory / "absent.json", directory / "absent-manifest.json", output)
                self.assertFalse(output.exists())

    def test_debug_asset_preserves_all_bytes_and_manifest_is_deterministic(self):
        with tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            source = directory / "fixture.json"
            raw = json.dumps(sample(), ensure_ascii=False, indent=2).encode("utf-8") + b"\r\n"
            source.write_bytes(raw)
            extraction = directory / "extraction.json"
            extraction.write_text(json.dumps(EXTRACTION), encoding="utf-8")
            output = directory / "src" / "debug" / "assets"
            result = package_sample(source, extraction, output)
            self.assertEqual(raw, (output / "bible_sample.json").read_bytes())
            self.assertEqual(hashlib.sha256(raw).hexdigest(), result["asset_sha256"])
            self.assertFalse(result["release_ready"])
            first_manifest = (output / "bible_sample.manifest.json").read_bytes()
            package_sample(source, extraction, output)
            self.assertEqual(first_manifest, (output / "bible_sample.manifest.json").read_bytes())

    def test_invalid_fixture_does_not_create_partial_asset(self):
        with tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            source = directory / "fixture.json"
            source.write_text('{"books": []}', encoding="utf-8")
            extraction = directory / "extraction.json"
            extraction.write_text(json.dumps(EXTRACTION), encoding="utf-8")
            output = directory / "src" / "debug" / "assets"
            with self.assertRaises(FixtureError):
                package_sample(source, extraction, output)
            self.assertFalse(output.exists())

    def test_actual_repository_fixture_has_expected_provenance_counts(self):
        data = load_json((ROOT / "design/prototype-data.json").read_bytes())
        extraction = load_json((ROOT / "output/bible/bb.manifest.json").read_bytes())
        self.assertEqual({"books": 66, "chapters": 4, "verses": 113}, validate_fixture(data, extraction))


if __name__ == "__main__":
    unittest.main()
