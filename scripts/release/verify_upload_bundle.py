"""Inspect a local AAB; never upload or infer content approval from a valid signature."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[2]
KNOWN_DEBUG_SHA256 = '63b6d2b7cafacbce8bdb1870c4e8fb708d8dfa1f1eb128f2fd6e0b1bc88609a5'


def inspect(bundle):
    with zipfile.ZipFile(bundle) as archive:
        names = archive.namelist()
        if not any(re.fullmatch(r'META-INF/[^/]+\.(RSA|DSA|EC)', n, re.I) for n in names):
            raise ValueError('Unsigned bundle: upload signing is required')
        content = archive.read('base/assets/bible_content.json')
        metadata = json.loads(archive.read('base/assets/bible_content.manifest.json'))
        digest = hashlib.sha256(content).hexdigest()
        if digest != metadata['asset_sha256'] or content != (ROOT/'app/src/release/assets/bible_content.json').read_bytes():
            raise ValueError('Bundle corpus does not match staged release content')
        if metadata['purpose'] != 'release_candidate_full_corpus':
            raise ValueError('Wrong content package purpose')
    verification = subprocess.run(['jarsigner', '-J-Duser.language=en', '-verify', str(bundle)],
                                  capture_output=True, text=True, check=True)
    if 'jar verified.' not in verification.stdout:
        raise ValueError('JAR signature was not verified')
    certificate = subprocess.run(['keytool', '-printcert', '-rfc', '-jarfile', str(bundle)],
                                 capture_output=True, text=True, check=True)
    blocks = re.findall(r'-----BEGIN CERTIFICATE-----\s*(.*?)\s*-----END CERTIFICATE-----', certificate.stdout, re.S)
    if not blocks:
        raise ValueError('Signer certificate not found')
    fingerprints = [hashlib.sha256(base64.b64decode(block)).hexdigest() for block in blocks]
    if KNOWN_DEBUG_SHA256 in fingerprints:
        raise ValueError('Known debug certificate: never upload this bundle')
    return {'status': 'SIGNED_LOCAL_CANDIDATE_NOT_PUBLICATION_APPROVAL',
            'bundle_sha256': hashlib.sha256(bundle.read_bytes()).hexdigest(),
            'signer_certificate_sha256': fingerprints, 'content_sha256': digest,
            'content_status': metadata['content_status'], 'release_ready': metadata['release_ready'],
            'limitations': ['Confirm signer fingerprint against the intended upload certificate in Console.',
                           'Unknown debug certificates are not automatically identified.',
                           'Does not validate Play-generated APKs, rights, policy URL or full release acceptance.']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bundle', type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.bundle.resolve()), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError, zipfile.BadZipFile) as error:
        raise SystemExit(str(error))
