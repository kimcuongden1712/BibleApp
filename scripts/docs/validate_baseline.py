"""Read-only validation of NL-REQ-1.0 documents; writes only its JSON report.

Python 3.10+ standard library. No application build/tests, dependencies or remote
services. Does not refresh the manifest to hide source/document changes.
"""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
REPORT=ROOT/'docs/00-governance/validation-report.json'
checks=[]


def read(name):return (ROOT/name).read_text(encoding='utf-8-sig')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def check(name,ok,detail):checks.append({'name':name,'passed':bool(ok),'details':detail})
def table_ids(name,prefix):return re.findall(r'^\| ('+re.escape(prefix)+r'-\d+) \|',read(name),re.M)


if not REPORT.exists():
    REPORT.parent.mkdir(parents=True,exist_ok=True)
    REPORT.write_text('{"status":"running"}\n',encoding='utf-8')
history=json.loads(read('docs/history/pre-baseline-1.0/manifest.json'))
history_errors=[name for name,info in history['files'].items()
                if not (ROOT/'docs/history/pre-baseline-1.0/files'/name).is_file()
                or sha(ROOT/'docs/history/pre-baseline-1.0/files'/name)!=info['sha256']]
check('historical_88_files_preserved',len(history['files'])==88 and not history_errors,
      {'file_count':len(history['files']),'errors':history_errors})

snapshot_path=ROOT/'docs/history/NL-REQ-1.0-docs-1.0.0'
snapshot=json.loads((snapshot_path/'manifest.json').read_text('utf-8'))
with zipfile.ZipFile(snapshot_path/snapshot['artifact']) as archive:
    snapshot_errors=[name for name,digest in snapshot['files'].items()
                     if name not in archive.namelist() or hashlib.sha256(archive.read(name)).hexdigest()!=digest]
check('previous_document_revision_preserved',not snapshot_errors,
      {'revision':snapshot['document_revision'],'files':len(snapshot['files']),'errors':snapshot_errors})

snapshot_path=ROOT/'docs/history/NL-REQ-1.0-docs-1.0.1'
snapshot=json.loads((snapshot_path/'manifest.json').read_text('utf-8'))
with zipfile.ZipFile(snapshot_path/snapshot['artifact']) as archive:
    snapshot_errors=[name for name,digest in snapshot['files'].items()
                     if name not in archive.namelist() or hashlib.sha256(archive.read(name)).hexdigest()!=digest]
check('pre_d18_source_and_documents_preserved',not snapshot_errors,
      {'revision':snapshot['document_revision'],'files':len(snapshot['files']),'errors':snapshot_errors})

manifest=json.loads(read('docs/00-governance/baseline-manifest.json'))
modified=[name for name,digest in manifest['files'].items()
          if not (ROOT/name).is_file() or sha(ROOT/name)!=digest]
check('current_baseline_manifest_matches',not modified,{'files':len(manifest['files']),'modified_or_missing':modified})
protected=manifest['protected_application_data_and_assets']
changed=[name for name,info in protected.items() if not (ROOT/name).is_file() or sha(ROOT/name)!=info['sha256']]
check('application_scripts_assets_data_unchanged',not changed,{'protected_files':len(protected),'changes':changed})

broken=[];links=[]
excluded={'.git','.tooling','.gradle','build','__pycache__','artifacts','node_modules'}
def project_files():
    for directory,children,names in os.walk(ROOT):
        children[:]=[name for name in children if name not in excluded]
        for name in names:yield Path(directory)/name

for path in project_files():
    if path.suffix.lower()!='.md':continue
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',path.read_text(encoding='utf-8-sig')):
        target=target.strip().strip('<>')
        if re.match(r'^(?:[a-zA-Z][\w+.-]*://|mailto:|#)',target):continue
        entry={'source':path.relative_to(ROOT).as_posix(),'target':target}
        links.append(entry)
        if not (path.parent/unquote(target.split('#',1)[0])).exists():broken.append(entry)
check('local_markdown_targets_resolve',not broken,{'checked':len(links),'broken':broken,'scope':'File targets only;remote availability/heading fragments not certified.'})

prd='docs/01-product/product-specification.md'
research='docs/01-product/research-and-decisions.md'
backlog=read('docs/02-requirements/backlog.md')
ac_lines={}
duplicates=[]
for line in backlog.splitlines():
    match=re.match(r'^- \*\*(AC-\d+\.\d+):\*\*',line)
    if match:
        if match[1] in ac_lines:duplicates.append(match[1])
        ac_lines[match[1]]=line
definitions={'GOAL':table_ids(prd,'GOAL'),'FR':table_ids(prd,'FR'),'NFR':table_ids(prd,'NFR'),
             'BR':table_ids(prd,'BR'),'R':table_ids(prd,'R'),'C':table_ids(research,'C'),
             'A':table_ids(research,'A'),'D':table_ids(research,'D'),
             'US':re.findall(r'^### (US-\d+)\b',backlog,re.M),'AC':list(ac_lines),
             'PDF-AC':table_ids('docs/04-architecture/content-preparation.md','PDF-AC')}
expected={'GOAL':3,'FR':19,'NFR':8,'BR':13,'R':6,'C':9,'A':3,'D':29,'US':14,'AC':63,'PDF-AC':12}
counts={k:{'count':len(v),'unique':len(set(v)),'expected':expected[k]} for k,v in definitions.items()}
check('canonical_ids_counts_unique_definitions',all(len(v)==len(set(v))==expected[k] for k,v in definitions.items()) and not duplicates,
      {'counts':counts,'duplicate_ac':duplicates,'scope':'Definition sites only;cross-reference occurrences are not duplicate definitions.'})

catalogue_path=ROOT/'docs/02-requirements/book-abbreviations.csv'
if catalogue_path.exists():
    with catalogue_path.open(encoding='utf-8',newline='') as stream:catalogue=list(csv.DictReader(stream))
    code_source=read('core/src/main/kotlin/vn/ngoiloibible/core/BookLabels.kt')
    codes=' '.join(re.findall(r'"([A-Z0-9 ]{20,})"',code_source)).split()
    check('approved_66_book_codes_match_implementation',len(catalogue)==len(codes)==len(set(codes))==66
        and [r['approved_code'] for r in catalogue]==codes
        and all(r['book_id']==f'source-book-{i+1:03d}' and r['display_name']==r['source_name']+' ('+r['approved_code']+')' for i,r in enumerate(catalogue)),
        {'codes':len(codes),'catalogue_rows':len(catalogue),'scope':'Approved catalogue versus implementation;not Android UI execution.'})

valid_req=set(definitions['FR']+definitions['NFR']+definitions['BR'])
ac_problems=[];req_to_ac={}
for ac,line in ac_lines.items():
    refs=re.findall(r'\b(?:FR|NFR|BR)-\d+\b',line)
    if not any(ref.startswith('FR-') for ref in refs):ac_problems.append({'ac':ac,'problem':'no explicit FR'})
    if any(ref not in valid_req for ref in refs):ac_problems.append({'ac':ac,'problem':'unknown requirement'})
    for ref in refs:req_to_ac.setdefault(ref,[]).append(ac)
must=[x for x in definitions['FR'] if int(x.split('-')[1]) not in [11,12,13,14]]
without_ac=[ref for ref in must if ref not in req_to_ac]
check('all_mvp_fr_have_observable_ac_and_all_ac_link_to_fr',not ac_problems and not without_ac,
      {'ac_count':len(ac_lines),'mvp_fr_count':len(must),'problems':ac_problems,'must_without_ac':without_ac,
       'scope':'Structural linkage;observable wording also reviewed manually;not application test result.'})

old=read('docs/history/pre-baseline-1.0/files/docs/03-product-backlog.md')
old_ac=set(re.findall(r'^- \*\*(AC-\d+\.\d+):\*\*',old,re.M))
old_us=set(re.findall(r'^### (US-\d+)\b',old,re.M))
check('legacy_us_ac_identifiers_retained',old_ac<=set(ac_lines) and old_us<=set(definitions['US']),
      {'old_ac':len(old_ac),'retained_ac':len(old_ac&set(ac_lines)),'old_us':len(old_us),'retained_us':len(old_us&set(definitions['US']))})
def pdf_rows(name):
    return {m[1]:m[2] for line in read(name).splitlines() if (m:=re.match(r'^\| (PDF-AC-\d+) \| (.+) \|$',line))}
old_pdf=pdf_rows('docs/history/pre-baseline-1.0/files/docs/04-chuyen-doi-pdf-mot-lan.md')
new_pdf=pdf_rows('docs/04-architecture/content-preparation.md')
check('pdf_acceptance_ids_and_text_preserved',old_pdf==new_pdf and len(new_pdf)==12,{'criteria':len(new_pdf)})

registry=json.loads(read('docs/06-quality/test-registry.json'))['tests']
test_ids=[t['id'] for t in registry]
recorded=[t for t in registry if t['status']=='RECORDED_PASS']
planned=[t for t in registry if t['status']=='NOT_RUN']
executed=[t for t in registry if t['status']=='PASS']
native=json.loads(read('reports/android/native-summary.json'))
native_groups=['core_tests','fixture_tests','device_tests','mail_tests']
test_problems=[]
for test in registry:
    if test['status']!='NOT_RUN' and (not test.get('source_script') or not (ROOT/test['source_script']).is_file()):test_problems.append(test['id']+':test source unavailable')
    if any(req not in valid_req for req in test['requirements']):test_problems.append(test['id']+':unknown requirement')
    if any(ac not in ac_lines for ac in test.get('acceptance_criteria',[])):test_problems.append(test['id']+':unknown AC')
    if test['status']=='RECORDED_PASS':
        report=json.loads(read(test['evidence_report']))
        if test['case_name'] not in report['checkNames']:test_problems.append(test['id']+':case absent from evidence')
        if test['prototype_sha256']!=report['prototypeSha256'] or test['prototype_sha256']!=sha(ROOT/'design/prototype.html'):test_problems.append(test['id']+':hash mismatch')
    elif test['status']=='PASS':
        group=test.get('evidence_group')
        matching=[case for case in native.get(group,[]) if case['name']==test['case_name'] and case['status']=='PASS']
        if test['evidence_report']!='reports/android/native-summary.json' or len(matching)!=1:
            test_problems.append(test['id']+':case absent or not passed in native evidence')
        if group=='device_tests' and test.get('apk_sha256')!=native['apk_sha256']:
            test_problems.append(test['id']+':device APK hash mismatch')
    elif test['status']!='NOT_RUN' or test['evidence_report'] is not None:
        test_problems.append(test['id']+':unsupported status or invented planned result')
expected_native=sum(len(native[group]) for group in native_groups)
registered_cases={(t.get('evidence_group'),t['case_name']) for t in executed}
reported_cases={(group,case['name']) for group in native_groups for case in native[group]}
check('test_registry_case_names_scope_evidence_valid',len(test_ids)==len(set(test_ids))==44+expected_native
      and len(recorded)==29 and len(planned)==15 and len(executed)==expected_native
      and registered_cases==reported_cases and not test_problems,
      {'registered':len(registry),'recorded_browser':len(recorded),'executed_component_or_sample':len(executed),
       'planned_not_run':len(planned),'problems':test_problems,'tests_rerun_by_document_validator':False})

with (ROOT/'docs/02-requirements/traceability.csv').open(encoding='utf-8-sig',newline='') as stream:rows=list(csv.DictReader(stream))
row_ids=[r['item_id'] for r in rows]
expected_items=set(definitions['FR']+definitions['NFR']+definitions['BR']+definitions['PDF-AC'])
trace_problems=[]
trace_acs=set()
for row in rows:
    for tid in re.findall(r'\bTEST-(?:P|F|A|JVM|FIXTURE|ANDROID|MAIL)-\d+\b',row['test_ids']):
        if tid not in test_ids:trace_problems.append(row['item_id']+':unknown test '+tid)
    for ac in re.findall(r'\bAC-\d+\.\d+\b',row['acceptance_criterion_ids']):trace_acs.add(ac)
    for goal in re.findall(r'\bGOAL-\d+\b',row['goal_ids']):
        if goal not in definitions['GOAL']:trace_problems.append(row['item_id']+':unknown goal')
    for story in re.findall(r'\bUS-\d+\b',row['backlog_story_ids']):
        if story not in definitions['US']:trace_problems.append(row['item_id']+':unknown story')
check('traceability_complete_unique_references',set(row_ids)==expected_items and len(row_ids)==len(set(row_ids))==52
      and not trace_problems and set(ac_lines)<=trace_acs,
      {'rows':len(rows),'missing_items':sorted(expected_items-set(row_ids)),
       'ac_not_linked':sorted(set(ac_lines)-trace_acs),'problems':trace_problems,
       'scope':'Relationships are not proof that all tests ran or passed.'})

tests_by_id={t['id']:t for t in registry}
row_tests={r['item_id']:set(re.findall(r'\bTEST-(?:P|F|A|JVM|FIXTURE|ANDROID|MAIL)-\d+\b',r['test_ids'])) for r in rows}
asymmetry=[]
for row in rows:
    item=row['item_id']
    for tid in row_tests[item]:
        test=tests_by_id[tid]
        if item not in test['requirements'] and item not in test.get('content_criteria',[]):
            asymmetry.append(item+'->'+tid+' not declared in registry')
for test in registry:
    for item in test['requirements']+test.get('content_criteria',[]):
        if item in row_tests and test['id'] not in row_tests[item]:
            asymmetry.append(test['id']+'->'+item+' absent in matrix')
check('traceability_registry_links_bidirectional',not asymmetry,{'unsupported_or_missing_pairs':asymmetry})

legacy=list((ROOT/'docs').glob('[0-9][0-9]-*.md'))
bad_redirects=[p.name for p in legacy if '<!-- CANONICAL-REDIRECT NL-REQ-1.0 -->' not in p.read_text('utf-8')]
check('legacy_paths_have_single_current_authority',len(legacy)==10 and not bad_redirects,{'redirects':len(legacy),'bad':bad_redirects})

required=['README.md','AGENTS.md','docs/README.md','docs/00-governance/baseline.md','docs/00-governance/change-control.md',
          'docs/00-governance/agent-handover.md','docs/01-product/product-specification.md',
          'docs/01-product/research-and-decisions.md','docs/02-requirements/backlog.md',
          'docs/02-requirements/traceability.csv','docs/03-ux-ui/ux-specification.md',
          'docs/04-architecture/technical-specification.md','docs/04-architecture/content-preparation.md',
          'docs/05-delivery/platform-and-roadmap.md','docs/06-quality/verification.md',
          'docs/06-quality/test-registry.json','docs/06-quality/android-foundation.md',
          'docs/decisions/ADR-001-native-android-foundation.md',
          'docs/decisions/ADR-002-local-personal-state.md',
          'docs/decisions/ADR-003-debug-content-boundary.md',
          'docs/decisions/ADR-004-full-pdf-content.md','docs/07-feedback/feedback-and-changes.md']
check('complete_spec_and_handover_entry_points',all((ROOT/p).is_file() for p in required),{'missing':[p for p in required if not (ROOT/p).is_file()]})

git=[]
for args in [['git','rev-parse','--show-toplevel'],['git','branch','--show-current'],['git','status','--short','--branch']]:
    try:
        result=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=20)
        git.append({'command':args,'exit_code':result.returncode,'stdout':result.stdout.strip(),'stderr':result.stderr.strip()})
    except (OSError,subprocess.TimeoutExpired) as error:git.append({'command':args,'unavailable':type(error).__name__})
native_files=[p.relative_to(ROOT).as_posix() for p in project_files()
        if not any(x in p.relative_to(ROOT).parts for x in ['history','audits','.git'])
        and (p.suffix in ['.kt','.java','.dart','.apk','.aab'] or p.name in ['AndroidManifest.xml','build.gradle','build.gradle.kts','gradlew'])]
source_errors=[name for name,digest in native['source_sha256'].items()
               if not (ROOT/name).is_file() or sha(ROOT/name)!=digest]
apk=ROOT/native['apk']
apk_ok=not apk.exists() or sha(apk)==native['apk_sha256']
device=json.loads(read(native['device_report']))
pending_path=ROOT/'docs/06-quality/pending-source-changes.json'
pending=json.loads(pending_path.read_text('utf-8')) if pending_path.exists() else None
pending_ok=False
configuration_delta_ok=False
runtime_delta_sources={}
if pending:
    runtime_delta=pending.get('pending_runtime_delta')
    if runtime_delta:
        runtime_report=json.loads(read(runtime_delta['report']))
        if (sha(ROOT/runtime_delta['report'])==runtime_delta['report_sha256']
            and runtime_report['device_tests']=='NOT_RUN'
            and runtime_report['status']=='SOURCE_COMPILED_DEVICE_VERIFICATION_PENDING'
            and runtime_report['build_exit_code']==0
            and sha(ROOT/runtime_report['build_log'])==runtime_report['build_log_sha256']
            and set(runtime_report['source_sha256'])=={'app/src/main/java/vn/ngoiloibible/ui/BibleApp.kt','app/src/main/java/vn/ngoiloibible/ui/Sheets.kt'}
            and all(sha(ROOT/name)==digest for name,digest in runtime_report['source_sha256'].items())
            and all(pending['current_files'][name]==digest for name,digest in runtime_report['previous_source_sha256'].items())):
            runtime_delta_sources=runtime_report['source_sha256']
    configuration_delta=pending.get('verified_build_configuration_delta')
    if configuration_delta:
        configuration_report=json.loads(read(configuration_delta['report']))
        configuration_delta_ok=(configuration_report['status']=='PASS_UNSIGNED_BUILD_SIGNING_PENDING'
            and sha(ROOT/configuration_delta['report'])==configuration_delta['report_sha256']
            and configuration_report['changed_application_sources']==['app/build.gradle.kts']
            and configuration_report['previous_gradle_sha256']==pending['current_files']['app/build.gradle.kts']
            and configuration_report['current_gradle_sha256']==sha(ROOT/'app/build.gradle.kts')
            and configuration_report['runtime_sources_unchanged_since_previous_instrumentation']
            and configuration_report['build_exit_code']==0
            and sha(ROOT/configuration_report['build_log'])==configuration_report['build_log_sha256'])
    archive_dir=ROOT/'docs/history/NL-REQ-1.1-docs-1.1.1'
    archive_manifest=json.loads((archive_dir/'manifest.json').read_text('utf-8'))
    with zipfile.ZipFile(archive_dir/archive_manifest['artifact']) as archive:
        old_sources_ok=all(name in archive.namelist() and hashlib.sha256(archive.read(name)).hexdigest()==digest
                           for name,digest in native['source_sha256'].items())
    execution_ok=pending['status']=='unbuilt_by_owner_request' and pending['android_build']=='NOT_RUN' and pending['device_tests']=='NOT_RUN'
    if pending['status']=='verified_internal_debug_build':
        latest=json.loads(read(pending['latest_build_report']))
        latest_device=json.loads(read(latest['device_report']))
        execution_ok=(sha(ROOT/pending['latest_build_report'])==pending['latest_build_report_sha256']
            and latest['status']=='passed_internal_build_checks'
            and sha(ROOT/latest['apk'])==latest['apk_sha256']
            and sha(ROOT/latest['device_report'])==latest['device_report_sha256']
            and latest_device['status']=='passed' and latest_device['app_apk_sha256']==latest['apk_sha256']
            and all(case['status']=='PASS' for case in latest_device['cases'])
            and latest['lint']['errors']==0 and latest['same_signer_as_0_4_0']
            and latest['source_sha256']==pending['current_files']
            and pending['android_build']=='PASS' and pending['device_tests']=='PASS')
    pending_ok=(execution_ok
        and pending['base_evidence_sha256']==sha(ROOT/'reports/android/native-summary.json')
        and sorted(pending['changed_tested_sources'])==sorted(source_errors)
        and all((ROOT/name).is_file() and (sha(ROOT/name)==digest or
            (name=='app/build.gradle.kts' and configuration_delta_ok) or name in runtime_delta_sources) for name,digest in pending['current_files'].items())
        and old_sources_ok)
check('native_evidence_and_explicit_pending_sources',bool(native_files) and (not source_errors or pending_ok) and apk_ok
      and native['status']=='passed_development_checks' and native['lint']['errors']==0
      and native['release_guard_verified'] and device['app_apk_sha256']==native['apk_sha256']
      and all(case['status']=='PASS' for group in native_groups for case in native[group]),
      {'source_files_checked':len(native['source_sha256']),'changed_sources':source_errors,
       'local_apk':'hash verified' if apk.exists() and apk_ok else 'not present in this checkout' if not apk.exists() else 'hash mismatch',
       'pending_source_record_valid':pending_ok,'build_configuration_only_delta_verified':configuration_delta_ok,
       'compiled_runtime_delta_device_NOT_RUN':list(runtime_delta_sources),
       'native_files':native_files,'scope':'Recorded0.4.0 evidence remains historical;current execution status is bound separately by source/APK hashes in the change record.'})

full_dir=ROOT/'output/bible/android-full'
content_manifest=json.loads((full_dir/'bible_content.manifest.json').read_text('utf-8'))
content_qa=json.loads((full_dir/'bible_content.qa.json').read_text('utf-8'))
content_errors=[]
for filename in ['bible_content.json','bible_content.manifest.json']:
    if sha(full_dir/filename)!=sha(ROOT/'app/src/debug/assets'/filename):content_errors.append(filename+':runtime output differs from bundled asset')
if sha(full_dir/'bible_content.json')!=content_manifest['asset_sha256']:content_errors.append('asset checksum mismatch')
if sha(full_dir/'source-map.json')!=content_qa['source_map']['sha256']:content_errors.append('source-map checksum mismatch')
if native.get('content',{}).get('asset_sha256')!=content_manifest['asset_sha256']:
    if not (pending_ok and pending['pending_corpus_sha256']==content_manifest['asset_sha256']):
        content_errors.append('corpus differs from device-tested artifact without an explicit unbuilt record')
ledger=json.loads(read('output/bible/editorial-corrections.json'))
if sha(ROOT/'output/bible/editorial-corrections.json')!=content_manifest.get('editorial_corrections_ledger_sha256'):
    content_errors.append('editorial ledger checksum mismatch')
if content_qa['editorial_corrections']['applied_count']!=len(ledger['corrections']):
    content_errors.append('editorial correction count mismatch')
if any((ROOT/'app/src/debug/assets'/name).exists() for name in ['bible_sample.json','bible_sample.manifest.json']):content_errors.append('sample asset still bundled')
check('full_content_provenance_and_runtime_match',not content_errors
      and content_manifest['release_ready'] is False
      and content_manifest['counts']['chapters']==1189 and content_manifest['counts']['books']==66
      and len(content_qa['absent_source_labels'])==15 and len(content_qa['combined_source_labels'])==4,
      {'counts':content_manifest['counts'],'errors':content_errors,
       'limitation':'Source preservation and mechanically derived labels only;not proofreading or licensing approval.'})

release_dir=ROOT/'app/src/release/assets'
release_manifest_path=release_dir/'bible_content.manifest.json'
release_errors=[]
if not release_manifest_path.is_file():
    release_errors.append('release content manifest missing')
else:
    release_manifest=json.loads(release_manifest_path.read_text('utf-8'))
    if release_manifest.get('purpose')!='release_candidate_full_corpus':release_errors.append('wrong release purpose')
    if release_manifest.get('release_ready') is not False:release_errors.append('content approval relabelled')
    if release_manifest.get('distribution_approval')!='unverified_not_authorized_for_public_distribution':release_errors.append('distribution approval changed')
    if sha(release_dir/'bible_content.json')!=content_manifest['asset_sha256']:release_errors.append('release corpus differs from canonical')
    if release_manifest.get('source_manifest_sha256')!=sha(full_dir/'bible_content.manifest.json'):release_errors.append('release manifest stale')
    if release_manifest.get('edition_id')!=content_manifest['edition_id']:release_errors.append('edition identity changed')
check('release_content_staging_integrity',not release_errors,{'errors':release_errors,'scope':'Technical staging only;no rights or publication approval.'})

result={'baseline':'NL-REQ-1.1','validated_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'passed_documentation_checks' if all(c['passed'] for c in checks) else 'failed',
        'checks':checks,'git_observations':git,'tests_rerun_by_document_validator':False,
        'native_test_evidence':'reports/android/native-summary.json','browser_tests_rerun':False,
        'pending_android_changes':pending_ok,
        'product_scope':'D-29;docs1.1.13;policy URL integration compiled;device verification pending;not public release or full MVP acceptance',
        'not_certified':['Full native acceptance or public release readiness','Bible licensing/full proofreading','Live Figma state','Production feedback recipient/transport'],'known_open_work':'See technical specification,verification and handover.'}
REPORT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':result['status'],'checks':len(checks),'failed':[c['name'] for c in checks if not c['passed']],
                  'markdown_targets':len(links),'trace_rows':len(rows),'ac':len(ac_lines),'history_files':len(history['files'])},ensure_ascii=False))
sys.exit(0 if all(c['passed'] for c in checks) else 1)
