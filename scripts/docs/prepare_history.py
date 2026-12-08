"""Preserve the audited pre-consolidation files, without moving or editing them.

Run once before consolidation. Python 3.10+ standard library only.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / 'docs/audits/2026-10-25/observations.json'
HISTORY = ROOT / 'docs/history/pre-baseline-1.0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


if HISTORY.exists():
    raise SystemExit('History snapshot already exists; preserve it and use the validator.')
source = json.loads(AUDIT.read_text(encoding='utf-8'))['original_files']
changed = [name for name, info in source.items()
           if not (ROOT/name).is_file() or sha(ROOT/name) != info['sha256']]
if changed:
    raise SystemExit('Source differs from audit; inspect before consolidation: '+repr(changed))
files = {}
for name, info in source.items():
    original = (ROOT/name).resolve()
    if not original.is_relative_to(ROOT):
        raise SystemExit('Unexpected source outside workspace')
    destination = HISTORY/'files'/name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(original, destination)
    if sha(destination) != info['sha256']:
        raise SystemExit('Snapshot checksum mismatch: '+name)
    files[name] = {'sha256':info['sha256'],'bytes':info['size_bytes']}
(HISTORY/'manifest.json').write_text(json.dumps({
    'status':'immutable historical evidence;not current specification',
    'captured_at_utc':datetime.now(timezone.utc).isoformat(),
    'source_audit':'docs/audits/2026-10-25/observations.json',
    'files':files,'file_count':len(files),
    'limitations':'No Git commit available;external PDF and live Figma are not copied.'
},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Preserved '+str(len(files))+' audited files with matching SHA-256; originals untouched.')
