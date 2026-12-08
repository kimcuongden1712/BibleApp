"""Archive the current documentation baseline before updating implementation facts.

Writes one immutable ZIP plus a member-checksum manifest under docs/history.
Does not refresh approval, alter product requirements or change old snapshots.
"""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT=Path(__file__).resolve().parents[2]
manifest_path=ROOT/'docs/00-governance/baseline-manifest.json'
manifest=json.loads(manifest_path.read_text('utf-8'))
version=manifest['document_revision']
target=ROOT/'docs/history'/f"{manifest['baseline_id']}-docs-{version}"
if target.exists():
    raise SystemExit('Snapshot already exists;preserve it.')
files=dict(manifest['files'])
for name in ['docs/00-governance/baseline-manifest.json','docs/00-governance/validation-report.json']:
    files[name]=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
for name,expected in files.items():
    if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:
        raise SystemExit('Document changed before snapshot: '+name)
target.mkdir(parents=True)
with zipfile.ZipFile(target/'documents.zip','w',compression=zipfile.ZIP_DEFLATED) as archive:
    for name in files:archive.write(ROOT/name,name)
(target/'manifest.json').write_text(json.dumps({'baseline':manifest['baseline_id'],'document_revision':version,
 'artifact':'documents.zip','files':files,'status':'Immutable historical documents;not current specification',
 'restore':'Extract original relative paths into a separate review directory;referenced assets are preserved in pre-baseline-1.0.'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Preserved {len(files)} baseline files in {target.relative_to(ROOT)}/documents.zip')
