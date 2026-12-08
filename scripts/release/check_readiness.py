"""Read-only release preparation check. Writes a NEW report; never modifies app or claims approval."""
from pathlib import Path
import argparse
import hashlib
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]


def inspect():
    path = ROOT / 'docs/releases/1.0.0/readiness.json'
    state = json.loads(path.read_text('utf-8'))
    blockers = [key for key in ['content_license_verified', 'content_review_approved',
        'external_mail_retention_approved', 'production_package_confirmed_in_console',
        'upload_signing_configured', 'release_content_loader_integrated', 'release_acceptance_passed'] if state[key] is not True]
    blockers += [key for key in ['public_policy_url', 'aab'] if not state[key]]
    gradle = (ROOT / 'app/build.gradle.kts').read_text('utf-8')
    if 'Public release is blocked:' in gradle:
        blockers.append('source_release_guard_still_active')
    manifest = ET.parse(ROOT / 'app/src/main/AndroidManifest.xml').getroot()
    name = '{http://schemas.android.com/apk/res/android}name'
    permissions = [node.get(name) for node in manifest.findall('uses-permission')]
    return {'status': 'BLOCKED' if blockers else 'REQUIRES_ARTIFACT_AND_CONSOLE_VERIFICATION',
            'blockers': blockers, 'source_permissions': permissions,
            'source_internet_permission_absent': 'android.permission.INTERNET' not in permissions,
            'readiness_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'scope': 'Static preparation only; JSON flags are not proof of rights, test results, signing or Console acceptance.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to((ROOT / 'reports').resolve()) or output.exists():
        raise SystemExit('Use a NEW report path within reports/.')
    output.parent.mkdir(parents=True, exist_ok=True)
    result = inspect()
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(2 if result['status'] == 'BLOCKED' else 0)
