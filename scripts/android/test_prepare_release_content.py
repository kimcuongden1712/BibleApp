"""Release staging tests use temporary files; never rewrite actual content assets."""
from pathlib import Path
import hashlib
import json
import tempfile
import unittest
from prepare_release_content import stage


class ReleaseStagingTest(unittest.TestCase):
    def source(self, root):
        source = root / 'source'
        source.mkdir()
        raw = b'{"content":"unchanged"}'
        (source / 'bible_content.json').write_bytes(raw)
        manifest = {'asset_sha256': hashlib.sha256(raw).hexdigest(), 'release_ready': False,
                    'purpose': 'debug_only_full_corpus', 'content_status': 'full_corpus_unreviewed'}
        (source / 'bible_content.manifest.json').write_text(json.dumps(manifest))
        return source

    def test_staging_preserves_bytes_and_approval_status(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = self.source(root)
            stage(source, root / 'release')
            self.assertEqual((source / 'bible_content.json').read_bytes(), (root / 'release/bible_content.json').read_bytes())
            staged = json.loads((root / 'release/bible_content.manifest.json').read_text('utf-8'))
            self.assertFalse(staged['release_ready'])
            self.assertEqual('release_candidate_full_corpus', staged['purpose'])
            self.assertEqual(hashlib.sha256((source / 'bible_content.manifest.json').read_bytes()).hexdigest(), staged['source_manifest_sha256'])

    def test_corruption_does_not_replace_existing_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = self.source(root)
            stage(source, root / 'release')
            previous = (root / 'release/bible_content.json').read_bytes()
            (source / 'bible_content.json').write_bytes(b'corrupt')
            with self.assertRaises(ValueError):
                stage(source, root / 'release')
            self.assertEqual(previous, (root / 'release/bible_content.json').read_bytes())

    def test_repeated_staging_is_deterministic_and_does_not_modify_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = self.source(root)
            original = (source / 'bible_content.manifest.json').read_bytes()
            stage(source, root / 'release')
            first = (root / 'release/bible_content.manifest.json').read_bytes()
            stage(source, root / 'release')
            self.assertEqual(first, (root / 'release/bible_content.manifest.json').read_bytes())
            self.assertEqual(original, (source / 'bible_content.manifest.json').read_bytes())


if __name__ == '__main__':
    unittest.main()
