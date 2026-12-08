"""Validate local preparation evidence; does not establish publication readiness."""
from pathlib import Path
import hashlib
import json
import re
import struct
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'reports/releases/20261029-preparation'
checks = []


def check(name, passed, details):
    checks.append({'name': name, 'passed': bool(passed), 'details': details})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


store = json.loads((ROOT / 'docs/releases/1.0.0/store-listing.vi.json').read_text('utf-8'))
counts = {key: len(store[key]) for key in ['title', 'short_description', 'full_description']}
check('store_character_limits', 0 < counts['title'] <= 30 and 0 < counts['short_description'] <= 80 and 0 < counts['full_description'] <= 4000, counts)
assets = {}
for filename, dimensions, color_type in [('icon-512.png', (512, 512), 6), ('feature-graphic.png', (1024, 500), 2)]:
    p = ROOT / 'release/store-assets' / filename
    raw = p.read_bytes()
    width, height, depth, color = struct.unpack('>IIBB', raw[16:26])
    valid = raw[:8] == b'\x89PNG\r\n\x1a\n' and (width, height) == dimensions and depth == 8 and color == color_type
    if filename.startswith('icon'):
        valid = valid and len(raw) <= 1024 * 1024
    assets[filename] = {'width': width, 'height': height, 'bit_depth': depth, 'color_type': color, 'bytes': len(raw), 'sha256': sha(p)}
    check('store_asset_' + filename, valid, assets[filename])
policy = (ROOT / 'release/privacy-policy.html').read_text('utf-8')
check('policy_explicit_draft_and_no_scripts_forms', 'BẢN DỰ THẢO' in policy and 'CHƯA CÓ HIỆU LỰC' in policy and not re.search(r'<(?:script|form|input)\b', policy, re.I), 'Local HTML only, not a public policy URL')
layout = json.loads((OUT / 'privacy-render.json').read_text('utf-8'))
check('policy_mobile_desktop_layout', all(x['viewport'] == x['scroll'] and x['draft'] and not x['hasInputs'] for x in layout['checks']) and layout['externalRequests'] == 0, layout)
build = json.loads((ROOT / 'reports/builds/20261029-contact-only-01/build.json').read_text('utf-8'))
device = json.loads((ROOT / build['device_report']).read_text('utf-8'))
check('current_source_apk_device_binding', sha(ROOT / build['apk']) == build['apk_sha256'] == device['app_apk_sha256'] and all((ROOT / p).is_file() and sha(ROOT / p) == h for p, h in build['source_sha256'].items()), 'Source/APK hashes, not a release AAB')
contact = [x for x in device['cases'] if 'FeedbackFormTest.' in x['name']]
check('contact_only_native_cases', len(contact) == 3 and all(x['status'] == 'PASS' for x in contact), contact)
check('no_internet_or_runtime_transport', build['internet_permission_absent'] and build['legacy_gateway_absent_from_main_dex'], 'Merged APK manifest and DEX; historical mock transport is in test source set only')
check('corpus_unchanged', build['content_asset_sha256'] == '37940adf7a7c1d7b951faec99047e65798bcafcd254fcb3951f08cb0bb7e7cbb', build['content_asset_sha256'])
readiness = json.loads((OUT / 'readiness.json').read_text('utf-8'))
check('release_remains_honestly_blocked', readiness['status'] == 'BLOCKED' and build['aab'] is None, readiness['blockers'])
result = {'status': 'PASS' if all(x['passed'] for x in checks) else 'FAIL', 'checks': checks,
          'limits': 'Local draft/build consistency. No license approval, hosting, AAB/production tests, Console actions or publish.'}
(OUT / 'validation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'failed': [x['name'] for x in checks if not x['passed']]}, ensure_ascii=False))
raise SystemExit(0 if result['status'] == 'PASS' else 1)
