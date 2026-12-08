"""Validate this documentation audit without touching original project files.

Python 3.10+ standard library. Writes only validation.json beside this script.
Does not rerun capture, application builds, application tests or remote calls.
"""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote
import csv
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return path.read_text(encoding='utf-8-sig')


snapshot = json.loads(read(HERE/'observations.json'))
with (HERE/'artifact-inventory.csv').open(encoding='utf-8-sig', newline='') as stream:
    inventory = list(csv.DictReader(stream))
with (HERE/'traceability-gaps.csv').open(encoding='utf-8-sig', newline='') as stream:
    traces = list(csv.DictReader(stream))

checks = []


def check(name, ok, details):
    checks.append({'name':name, 'passed':bool(ok), 'details':details})


originals = snapshot['original_files']
changed = [name for name, info in originals.items()
           if not (ROOT/name).is_file() or sha(ROOT/name) != info['sha256']]
check('original_files_preserved', not changed,
      {'files_rehashed':len(originals), 'changed_or_missing':changed})

unexpected = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
              if p.is_file() and HERE not in p.parents
              and '.git' not in p.relative_to(ROOT).parts
              and p.relative_to(ROOT).as_posix() not in originals]
check('no_other_new_files_outside_audit', not unexpected, unexpected)

ids = [row['artifact_id'] for row in inventory]
required = ['artifact_id','name','current_location','artifact_type','purpose_scope',
            'version_or_declared_revision','last_modified_utc','status','status_basis',
            'dependencies_references','conflicts_duplicates_gaps','recommended_action',
            'inspection_limits','size_bytes','sha256']
missing = [{'artifact':r.get('artifact_id'), 'fields':[k for k in required if not r.get(k)]}
           for r in inventory if any(not r.get(k) for k in required)]
allowed = {'draft','approved','superseded','historical','unknown','proposed'}
invalid_status = [r['artifact_id'] for r in inventory if r['status'] not in allowed]
check('inventory_complete_unique_snapshot_ids', len(inventory)==len(originals)+4
      and len(ids)==len(set(ids)) and not missing and not invalid_status,
      {'rows':len(inventory),'missing_fields':missing,'invalid_status':invalid_status,
       'ids_scope':'Audit snapshot IDs; existing product identifiers preserved.'})

links, broken = [], []
for path in ROOT.rglob('*.md'):
    if '.git' in path.relative_to(ROOT).parts:
        continue
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', read(path)):
        target = target.strip().strip('<>')
        if re.match(r'^(?:[a-zA-Z][\w+.-]*://|mailto:|#)',target):
            continue
        destination = path.parent / unquote(target.split('#')[0])
        item = {'source':path.relative_to(ROOT).as_posix(),'target':target}
        links.append(item)
        if not destination.exists():
            broken.append(item)
check('local_markdown_targets_exist', not broken,
      {'targets_checked':len(links),'broken_targets':broken,
       'limitations':'File targets only; remote availability and heading fragments not certified.'})

prd = read(ROOT/'docs/01-yeu-cau-san-pham.md')
backlog = read(ROOT/'docs/03-product-backlog.md')
pdf_doc = read(ROOT/'docs/04-chuyen-doi-pdf-mot-lan.md')
definitions = {
    'FR':re.findall(r'^\| (FR-\d+) \|',prd,re.M),
    'NFR':re.findall(r'^\| (NFR-\d+) \|',prd,re.M),
    'BR':re.findall(r'^\| (BR-\d+) \|',prd,re.M),
    'US':re.findall(r'^### (US-\d+)\s',backlog,re.M),
    'AC':re.findall(r'^- \*\*(AC-\d+\.\d+):\*\*',backlog,re.M),
    'PDF-AC':re.findall(r'^\| (PDF-AC-\d+) \|',pdf_doc,re.M),
}
expected = {'FR':17,'NFR':8,'BR':13,'US':12,'AC':48,'PDF-AC':12}
definition_results = {kind:{'count':len(values),'unique':len(set(values)),
                            'expected_count':expected[kind]}
                      for kind,values in definitions.items()}
check('existing_definition_counts_and_uniqueness',
      all(len(v)==len(set(v))==expected[k] for k,v in definitions.items()),
      {'definitions':definition_results,
       'limitations':'Uniqueness of canonical definitions in original defining files, not repeated references across documents.'})

fr_us = {}
for line in backlog.splitlines():
    if not re.match(r'^\| \d+ \| US-',line):
        continue
    stories = re.findall(r'\bUS-\d+\b',line)
    for req in re.findall(r'\bFR-\d+\b',line):
        fr_us.setdefault(req,[]).extend(stories[:1])
unmapped = sorted(set(definitions['FR'])-set(fr_us))
check('every_existing_fr_has_backlog_story_link',not unmapped,
      {'linked_requirements':len(fr_us),'unmapped':unmapped,
       'limitations':'A story link is not proof of item approval, per-AC coverage or completed implementation.'})

html_hash = sha(ROOT/'design/prototype.html')
reports = [json.loads(read(ROOT/'design'/name)) for name in
           ['prototype-qa.json','prototype-failure-qa.json']]
known_cases = {case for report in reports for case in report['checkNames']}
case_errors = []
for row in traces:
    value = row['test_case_names']
    if value.startswith(('MISSING','UNVERIFIED','NOT_APPLICABLE','BLOCKED')):
        continue
    for name in value.split(' || '):
        if name not in known_cases:
            case_errors.append({'requirement':row['requirement_id'],'case':name})
check('traceability_uses_actual_existing_case_names',not case_errors,
      {'report_cases':len(known_cases),'errors':case_errors,'tests_rerun':False})

trace_ids = [r['requirement_id'] for r in traces]
expected_req = set(definitions['FR']+definitions['NFR'])
missing_trace = sorted(expected_req-set(trace_ids))
new_rows = [r for r in traces if r['requirement_id'].startswith('MISSING')]
required_trace = ['goal','evidence_or_assumption','requirement_id','requirement_path',
                  'scope_approval_status','backlog_us_ids','acceptance_criteria_ids',
                  'ux_screens_or_flows','architecture_or_components','test_case_names',
                  'evidence_paths','report_status','release','gaps','link_basis']
trace_missing_fields = [r['requirement_id'] for r in traces if any(not r.get(k) for k in required_trace)]
check('traceability_snapshot_has_all_fr_nfr_and_unassigned_changes',
      len(traces)==27 and len(set(trace_ids))==27 and not missing_trace
      and len(new_rows)==2 and not trace_missing_fields,
      {'rows':len(traces),'missing_requirements':missing_trace,
       'unassigned_changes':len(new_rows),'missing_fields':trace_missing_fields,
       'limitations':'BR/PDF-AC detailed mapping and GOAL/TEST/REL registry remain consolidation work; inferred links are marked.'})

check('existing_reports_match_current_html',
      all(r['prototypeSha256']==html_hash for r in reports),
      {'html_sha256':html_hash,'recorded_checks':[r['checks'] for r in reports],
       'recorded_status':[r['status'] for r in reports],
       'tests_rerun':False,'scope':'Evidence linkage only; no native acceptance certification.'})

snapshot_assembly = snapshot['prototype_assembly']
check('captured_assembly_and_fixture_checks',
      all(snapshot_assembly[k] is True for k in
          ['html_matches_sources','inline_matches_sources','fixture_json_js_equal'])
      and not changed,
      {'snapshot_results':snapshot_assembly,'unchanged_sources_since_snapshot':not changed})

findings = re.findall(r'^\| (AUD-\d+)\s',read(HERE/'audit-report.md'),re.M)
check('audit_findings_have_unique_ids',len(findings)==len(set(findings))==20,
      {'findings':len(findings),'unique':len(set(findings)),
       'open':'All remain findings or proposed actions; no source conflict silently resolved.'})

required_audit = ['README.md','audit-report.md','proposed-structure-and-governance.md',
                  'handover-draft.md','capture_audit.py','artifact-inventory.csv',
                  'observations.json','traceability-gaps.csv','validate_audit.py']
absent = [name for name in required_audit if not (HERE/name).is_file()]
check('stage_1_2_package_present',not absent,{'missing':absent})

result = {
    'validated_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'passed_for_document_integrity_only' if all(c['passed'] for c in checks) else 'failed',
    'phase':'Stage1/2 only;consolidation awaits owner review',
    'baseline_status':'draft_unapproved;Git repository unavailable',
    'checks':checks,
    'not_performed':['Native build or tests','Application test rerun','Full scripture proofreading',
                     'Live Figma or external policy verification','PO approval or baseline freeze',
                     'Application/dependency/data/design source modifications'],
    'known_findings_remain_open':20,
}
(HERE/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':result['status'],'checks':len(checks),
                  'failed':[c['name'] for c in checks if not c['passed']],
                  'original_files_preserved':len(originals)-len(changed),
                  'local_markdown_targets':len(links)},ensure_ascii=False))
sys.exit(0 if all(c['passed'] for c in checks) else 1)
