"""Verifier rejection tests; these do not simulate a successful real signing run."""
import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import verify_upload_bundle as verifier


class UploadBundleRejectionTest(unittest.TestCase):
    def bundle(self, directory, signed=False, corrupt=False):
        target = Path(directory)/'candidate.aab'
        source = verifier.ROOT/'app/src/release/assets'
        with zipfile.ZipFile(target, 'w') as archive:
            if signed:
                archive.writestr('META-INF/UPLOAD.RSA', b'test-only-placeholder')
            archive.writestr('base/assets/bible_content.json', b'corrupt' if corrupt else (source/'bible_content.json').read_bytes())
            archive.writestr('base/assets/bible_content.manifest.json', (source/'bible_content.manifest.json').read_bytes())
        return target

    def test_unsigned_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, 'Unsigned'):
                verifier.inspect(self.bundle(directory))

    def test_corrupt_content_rejected_before_signature_tool(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(verifier.subprocess, 'run') as run:
            with self.assertRaisesRegex(ValueError, 'corpus'):
                verifier.inspect(self.bundle(directory, signed=True, corrupt=True))
            run.assert_not_called()

    def test_unverified_signature_rejected(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(verifier.subprocess, 'run') as run:
            run.return_value.stdout = 'jar is unsigned.'
            with self.assertRaisesRegex(ValueError, 'not verified'):
                verifier.inspect(self.bundle(directory, signed=True))

    def test_known_debug_certificate_rejected(self):
        from types import SimpleNamespace
        certificate = b'mocked-certificate-not-a-real-key'
        output = '-----BEGIN CERTIFICATE-----\n'+base64.b64encode(certificate).decode()+'\n-----END CERTIFICATE-----'
        with tempfile.TemporaryDirectory() as directory, patch.object(verifier.subprocess, 'run') as run, \
                patch.object(verifier, 'KNOWN_DEBUG_SHA256', hashlib.sha256(certificate).hexdigest()):
            run.side_effect = [SimpleNamespace(stdout='jar verified.'), SimpleNamespace(stdout=output)]
            with self.assertRaisesRegex(ValueError, 'debug certificate'):
                verifier.inspect(self.bundle(directory, signed=True))


if __name__ == '__main__':
    unittest.main(verbosity=2)
