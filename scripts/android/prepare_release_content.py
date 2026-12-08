"""Stage canonical JSON for local release builds without granting publication approval."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'output/bible/android-full'
DESTINATION = ROOT / 'app/src/release/assets'


def stage(source=SOURCE, destination=DESTINATION):
    raw = (source / 'bible_content.json').read_bytes()
    original = (source / 'bible_content.manifest.json').read_bytes()
    manifest = json.loads(original)
    digest = hashlib.sha256(raw).hexdigest()
    if manifest['asset_sha256'] != digest or manifest['release_ready'] is not False:
        raise ValueError('Canonical package changed or is not the expected unreviewed package')
    if manifest['purpose'] != 'debug_only_full_corpus' or manifest['content_status'] != 'full_corpus_unreviewed':
        raise ValueError('Unexpected canonical content contract')
    manifest.update(purpose='release_candidate_full_corpus', packaging_variant='release',
        generator='scripts/android/prepare_release_content.py',
        source_manifest_sha256=hashlib.sha256(original).hexdigest(),
        distribution_approval='unverified_not_authorized_for_public_distribution')
    destination.mkdir(parents=True, exist_ok=True)
    (destination / 'bible_content.json').write_bytes(raw)
    (destination / 'bible_content.manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'asset_sha256': digest, 'purpose': manifest['purpose'], 'release_ready': False}


if __name__ == '__main__':
    print(json.dumps(stage(), ensure_ascii=False))
