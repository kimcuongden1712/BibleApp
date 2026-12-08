"""Collect actual JVM,content,lint,APK and emulator evidence for this phase.

Runs the fixture/content unit suites to produce machine-readable results;does not
build Android or invent device results. Use after the documented Gradle build
and run_device_tests.py. Python 3.10+ standard library.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import io
import json
import shutil
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'reports/android'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def flatten(suite):
    for case in suite:
        if isinstance(case,unittest.TestSuite):yield from flatten(case)
        else:yield case


OUT.mkdir(parents=True,exist_ok=True)

# The original sample run must remain independently inspectable when current
# reports are replaced by the full-corpus run. Never refresh this archive here.
archive=ROOT/'reports/history/android-0.1.0-sample.zip'
archive_manifest=ROOT/'reports/history/android-0.1.0-sample.manifest.json'
if not archive.is_file() or not archive_manifest.is_file():
    raise SystemExit('Preserve the 0.1.0-sample reports archive and manifest before collecting a newer run.')
archived=json.loads(archive_manifest.read_text('utf-8'))
if sha(archive)!=archived['archive_sha256']:
    raise SystemExit('Historical sample archive hash mismatch;do not overwrite historical evidence.')
with zipfile.ZipFile(archive) as saved:
    if set(saved.namelist())!=set(archived['files']):
        raise SystemExit('Historical sample archive entries do not match its manifest.')
    for name,info in archived['files'].items():
        if hashlib.sha256(saved.read(name)).hexdigest()!=info['sha256']:
            raise SystemExit('Historical sample archive entry hash mismatch:'+name)

fixtures=[];fixture_counts={};fixture_logs=[]
for pattern in ['test_prepare_sample_content.py','test_prepare_full_content.py']:
    suite=unittest.defaultTestLoader.discover(str(ROOT/'scripts/android'),pattern=pattern)
    names=[case.id() for case in flatten(suite)]
    if not names or len(names)!=len(set(names)):
        raise SystemExit('Expected nonempty unique discovered cases for '+pattern)
    stream=io.StringIO()
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    fixture_logs.append(stream.getvalue())
    (OUT/'fixture-tests.txt').write_text('\n'.join(fixture_logs),encoding='utf-8')
    # unittest.wasSuccessful() alone also accepts skipped/expected-failure cases.
    # Only actual completed PASS cases may enter this phase's PASS summary.
    if (not result.wasSuccessful() or result.testsRun!=len(names)
            or result.skipped or result.expectedFailures):
        raise SystemExit('Content/fixture suite has failed,skipped or unexecuted cases;see report:'+pattern)
    fixtures.extend({'name':name,'status':'PASS','suite':pattern} for name in names)
    fixture_counts[pattern]=len(names)

jvm=[]
(OUT/'core').mkdir(exist_ok=True)
for path in sorted((ROOT/'core/build/test-results/test').glob('TEST-*.xml')):
    suite_xml=ET.parse(path).getroot()
    cases=suite_xml.findall('testcase')
    if int(suite_xml.attrib.get('tests','-1'))!=len(cases):
        raise SystemExit('JUnit suite count does not match actual testcase entries:'+path.name)
    if any(int(suite_xml.attrib.get(key,'0'))!=0 for key in ['failures','errors','skipped']):
        raise SystemExit('JUnit suite reports failed,error or skipped cases:'+path.name)
    for test in cases:
        passed=test.find('failure') is None and test.find('error') is None and test.find('skipped') is None
        jvm.append({'name':test.attrib['classname']+'.'+test.attrib['name'],
                    'status':'PASS' if passed else 'FAIL','seconds':test.attrib.get('time'),
                    'source_report':'reports/android/core/'+path.name})
    shutil.copyfile(path,OUT/'core'/path.name)
if not jvm or len({t['name'] for t in jvm})!=len(jvm) or any(t['status']!='PASS' for t in jvm):
    raise SystemExit('Expected nonempty,unique,passed current core tests;see JUnit reports.')

apk=ROOT/'app/build/outputs/apk/debug/app-debug.apk'
device=json.loads((OUT/'instrumentation.json').read_text('utf-8'))
if device['status']!='passed' or device['app_apk_sha256']!=sha(apk):
    raise SystemExit('Device evidence does not match the current APK.')
if (not device['cases'] or any(case['status']!='PASS' for case in device['cases'])
        or len({case['name'] for case in device['cases']})!=len(device['cases'])):
    raise SystemExit('Device evidence must contain unique actual PASS cases.')
if device.get('version_name')!='0.4.0-full':
    raise SystemExit('Device evidence is not for the 0.4.0-full application build.')
for name,digest in device['source_sha256'].items():
    if sha(ROOT/name)!=digest:raise SystemExit('Source changed after device test:'+name)

content_manifest_path=ROOT/'app/src/debug/assets/bible_content.manifest.json'
content_manifest=json.loads(content_manifest_path.read_text('utf-8'))
counts=content_manifest['counts']
count_keys=['books','chapters','verse_units','covered_verse_labels','range_units']
if (any(type(counts.get(key)) is not int or counts[key]<0 for key in count_keys)
        or any(counts[key]==0 for key in count_keys[:4])
        or counts['covered_verse_labels']<counts['verse_units']):
    raise SystemExit('Invalid full-corpus manifest counts.')
if content_manifest.get('release_ready') is not False:
    raise SystemExit('Development content must remain explicitly unreviewed/not release-ready.')
if content_manifest.get('content_status')!='full_corpus_unreviewed':
    raise SystemExit('Manifest must identify this run as full_corpus_unreviewed.')
asset_name=content_manifest['asset']
if not isinstance(asset_name,str) or Path(asset_name).name!=asset_name:
    raise SystemExit('Content asset must be a sibling file of its manifest.')
content_asset=content_manifest_path.parent/asset_name
if sha(content_asset)!=content_manifest['asset_sha256']:
    raise SystemExit('Full content asset hash differs from its manifest.')
for path in [content_manifest_path,content_asset]:
    if device['source_sha256'].get(path.relative_to(ROOT).as_posix())!=sha(path):
        raise SystemExit('Full content was not captured in the device-tested source hashes.')
lint_path=ROOT/'app/build/reports/lint-results-debug.xml'
lint=ET.parse(lint_path).getroot()
issues=[{'id':i.attrib['id'],'severity':i.attrib['severity'],'message':i.attrib['message']} for i in lint.findall('issue')]
if any(i['severity'] in ['Error','Fatal'] for i in issues):raise SystemExit('Lint has errors.')
shutil.copyfile(lint_path,OUT/'lint.xml')
build_log=(OUT/'build.txt').read_text('utf-8-sig')
guard_log=(OUT/'release-guard.txt').read_text('utf-8-sig')
if 'BUILD SUCCESSFUL' not in build_log:raise SystemExit('Successful build log missing.')
guard='Public release is blocked: no approved/licensed content package is integrated.' in guard_log and 'BUILD FAILED' in guard_log
if not guard:raise SystemExit('Expected release guard evidence missing.')
artifact=ROOT/'artifacts/android/0.4.0/Ngôi lời Bible Kinh Thánh.apk'
artifact.parent.mkdir(parents=True,exist_ok=True)
shutil.copyfile(apk,artifact)
summary={'phase':'Android full-corpus development','recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'passed_development_checks','application_id':device['package'],'version':device['version_name'],
 'apk':artifact.relative_to(ROOT).as_posix(),'apk_sha256':sha(apk),'apk_bytes':apk.stat().st_size,
 'core_tests':jvm,'fixture_tests':fixtures,'fixture_test_groups':fixture_counts,'device_tests':device['cases'],
 'device_report':'reports/android/instrumentation.json','device_api':device['android_api'],
 'airplane_mode_during_device_tests':device['airplane_mode_during_test'],
 'lint':{'errors':0,'warnings':sum(i['severity']=='Warning' for i in issues),'issues':issues},
 'release_guard_verified':guard,
 'content':{'status':content_manifest['content_status'],'edition_id':content_manifest['edition_id'],
            'content_revision':content_manifest['content_revision'],
            'editorial_corrections_ledger_sha256':content_manifest['editorial_corrections_ledger_sha256'],
            'manifest':content_manifest_path.relative_to(ROOT).as_posix(),
            'manifest_sha256':sha(content_manifest_path),'asset':content_asset.relative_to(ROOT).as_posix(),
            'asset_sha256':sha(content_asset),**{key:counts[key] for key in count_keys},'release_ready':False},
 'previous_sample_evidence':{'archive':archive.relative_to(ROOT).as_posix(),
                             'manifest':archive_manifest.relative_to(ROOT).as_posix(),
                             'archive_sha256':sha(archive)},
 'not_completed':['Full Bible content review and publication rights','Production feedback receiving service',
                  'All MVP native acceptance/NFRs,TalkBack and200%font,performance and migration UAT','Public release'],
 'source_sha256':device['source_sha256']}
mail_report=json.loads((OUT.parent/'feedback/backend-tests.json').read_text('utf-8'))
if (mail_report['status']!='passed' or not mail_report['cases'] or
    sha(ROOT/'backend/feedback-apps-script/Code.gs')!=mail_report['source_sha256']):
    raise SystemExit('Email backend mock evidence missing or stale.')
summary['mail_tests']=mail_report['cases']
summary['feedback_delivery_status']='Prepared Android/Apps Script;Google deployment and live inbox delivery NOT_VERIFIED'
(OUT/'native-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':summary['status'],'core':len(jvm),'fixture':len(fixtures),
                  'android':len(device['cases']),'lint_errors':0,'lint_warnings':summary['lint']['warnings'],
                  'apk':summary['apk'],'sha256':summary['apk_sha256']},ensure_ascii=False))
