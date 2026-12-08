"""Create documentation registries/traceability/manifest, never application code.

Use only when authoring an authorized baseline revision. Existing outputs require
--refresh; updating checksums is not evidence of new owner approval or test runs.
Python 3.10+ standard library.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
BASELINE = 'NL-REQ-1.1'
HISTORY = 'docs/history/pre-baseline-1.0/files/'


def read(name):
    return (ROOT/name).read_text(encoding='utf-8-sig')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(name, obj, refresh):
    path = ROOT/name
    if path.exists() and not refresh:
        raise SystemExit('Output exists; review change and use --refresh explicitly: '+name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


P_REQUIREMENTS = [
    ['FR-01','FR-04','NFR-05'],['FR-03','FR-07'],['FR-02','FR-03','FR-09'],['FR-09'],
    ['FR-08','BR-05'],['FR-07'],['FR-07'],['FR-07'],['FR-08'],['FR-08'],
    ['FR-08'],['NFR-05'],['FR-10'],['FR-15'],['FR-05'],['FR-08'],
    ['FR-02','FR-15','FR-18'],['FR-19'],['FR-19'],['FR-18'],['FR-18'],
    ['FR-18','NFR-05'],['FR-10','NFR-05'],['FR-03','FR-09','NFR-05'],['FR-10','NFR-05']]
F_REQUIREMENTS = [['FR-09','NFR-04'],['FR-09','NFR-04'],['FR-09','NFR-04'],['FR-15','NFR-04']]
NATIVE = [
 ('First clean Android start into offline reading',['FR-01','FR-06'],['AC-01.1','AC-04.1','AC-04.2']),
 ('Content identity, integrity and source-conformant rendering',['FR-02','FR-04','NFR-03'],['AC-01.2','AC-01.3']),
 ('Full-corpus navigation, aliases, ambiguity and boundaries',['FR-03','FR-07'],['AC-02.1','AC-02.2','AC-02.3','AC-02.4']),
 ('Reading anchor through lifecycle, resize and upgrade',['FR-05','NFR-04'],['AC-03.1','AC-03.2','AC-03.3']),
 ('Full-corpus Vietnamese reference and keyword search',['FR-07','FR-08','BR-04','BR-05','BR-06'],['AC-02.4','AC-05.1','AC-05.2','AC-05.3','AC-05.4','AC-05.5']),
 ('Bookmarks uniqueness, restart and storage faults',['FR-09','NFR-04'],['AC-06.1','AC-06.2','AC-06.3']),
 ('Theme, system font 200 percent and TalkBack accessibility',['FR-10','NFR-05'],['AC-07.1','AC-07.2','AC-07.3']),
 ('Personal-data information, cancel/delete and Bible preservation',['FR-15','NFR-08'],['AC-08.1','AC-08.2']),
 ('Invalid package, interrupted update and reference recovery',['FR-16','NFR-07'],['AC-01.4','AC-01.5']),
 ('One-time content pipeline and all PDF acceptance checks',['FR-17','NFR-03'],['AC-00.1','AC-00.2','AC-00.3','AC-00.4','AC-00.5']),
 ('Real feedback delivery, validation, error and offline recovery',['FR-18'],['AC-12.1','AC-12.2','AC-12.3','AC-12.4','AC-12.5','AC-12.6']),
 ('Random full verse/reference footer and selected-verse copy',['FR-02','FR-19','FR-15'],['AC-01.2','AC-13.1','AC-13.2','AC-13.3','AC-13.4']),
 ('Native cold start, chapter and search performance',['NFR-01','NFR-02'],['AC-01.1','AC-05.6']),
 ('Permissions, default logs, network privacy and OS backup',['NFR-06','NFR-08','BR-09','BR-12'],['AC-08.1','AC-08.3','AC-12.6']),
 ('Airplane-mode end-to-end core tasks without network blocking',['FR-06','BR-07'],['AC-04.1','AC-04.2','AC-04.3']),
]

# Explicit planned rule coverage; never borrow browser cases from a parent FR.
NATIVE_RULES={2:['BR-01'],3:['BR-01','BR-06'],5:['BR-04','BR-05','BR-06'],
              6:['BR-02'],9:['BR-02','BR-03','BR-08'],11:['BR-09','BR-12'],
              14:['BR-09','BR-12']}


def registry(refresh):
    previous_path=ROOT/'docs/06-quality/test-registry.json'
    previous=json.loads(previous_path.read_text('utf-8')) if previous_path.exists() else {}
    catalogue=dict(previous.get('id_catalogue',{}))
    for old in previous.get('tests',[]):catalogue.setdefault(old['case_name'],old['id'])
    records = []
    for prefix, file, requirements in [('P','prototype-qa.json',P_REQUIREMENTS),('F','prototype-failure-qa.json',F_REQUIREMENTS)]:
        report = json.loads(read(HISTORY+'design/'+file))
        if len(report['checkNames']) != len(requirements):
            raise SystemExit('Evidence case count differs from documented mapping')
        for number,(name, reqs) in enumerate(zip(report['checkNames'],requirements),1):
            records.append({'id':f'TEST-{prefix}-{number:03d}','case_name':name,
                'requirements':reqs,'level':'browser-prototype','status':'RECORDED_PASS',
                'evidence_report':HISTORY+'design/'+file,'recorded_at':report['generatedAt'],
                'prototype_sha256':report['prototypeSha256'],
                'source_script':HISTORY+'scripts/'+('verify_prototype.cjs' if prefix=='P' else 'verify_prototype_failures.cjs'),
                'limitations':'Existing report;not rerun during documentation consolidation;sample only;not Android acceptance.'})
            if prefix=='P' and number in [3,17]:
                records[-1]['coverage_note']='FR-02 link checks removal of selected-verse metadata or Settings source entry only;not edition identity,licensing or attribution acceptance.'
            if prefix=='P' and number in [11,18,19]:
                records[-1]['current_baseline_applicability']='Historical behavior;clear control/footer session cadence superseded by D-18. Not acceptance of the new Android behavior.'
    extra_ac={1:['AC-01.6'],3:['AC-02.5'],5:['AC-05.7'],6:['AC-06.4'],8:['AC-08.4']}
    for number,(name, reqs, acs) in enumerate(NATIVE,1):
        records.append({'id':f'TEST-A-{number:03d}','case_name':name,'requirements':list(dict.fromkeys(reqs+NATIVE_RULES.get(number,[]))),
                        'acceptance_criteria':acs+extra_ac.get(number,[]),'level':'planned-android-or-content-acceptance',
                        'status':'NOT_RUN','evidence_report':None,
                        'content_criteria':[f'PDF-AC-{n:02d}' for n in range(1,13)] if number==10 else [],
                        'limitations':'Full acceptance group NOT_RUN;component/sample results do not complete this group.'})
    native_path=ROOT/'reports/android/native-summary.json'
    if native_path.exists():
        native=json.loads(native_path.read_text('utf-8'))
        def allocate(prefix,name):
            if name in catalogue:return catalogue[name]
            maximum=max([int(i.rsplit('-',1)[1]) for i in catalogue.values() if i.startswith('TEST-'+prefix+'-')]+[0])
            value=f'TEST-{prefix}-{maximum+1:03d}'
            catalogue[name]=value
            return value
        for field,prefix,level in [('core_tests','JVM','jvm-unit'),('fixture_tests','FIXTURE','fixture-unit'),('device_tests','ANDROID','android-instrumentation'),('mail_tests','MAIL','backend-mock')]:
            for case in sorted(native[field],key=lambda c:c['name']):
                name=case['name']
                if prefix=='MAIL':reqs=['FR-18']
                elif prefix=='FIXTURE':reqs=['FR-17','FR-04','BR-04'] if 'editorial' in name or 'spacing' in name or 'revelation' in name else ['FR-17']
                elif prefix=='JVM':
                    if 'FeedbackTest' in name:reqs=['FR-18']
                    elif 'SearchHighlightTest' in name:reqs=['FR-08','BR-04','BR-05']
                    elif 'BibleSearchTest' in name:
                        if 'normalization never rewrites' in name:reqs=['FR-04','FR-08','BR-04']
                        elif 'result order' in name:reqs=['FR-08','BR-06']
                        elif any(word in name for word in ['aliases','alias','ambiguous']):reqs=['FR-07','BR-06']
                        elif 'invalid and out of fixture' in name:reqs=['FR-07']
                        else:reqs=['FR-08','BR-05']
                    elif 'footer ' in name:reqs=['FR-19']
                    elif 'font size' in name:reqs=['FR-10']
                    elif 'section' in name:reqs=['FR-04','BR-04']
                    elif 'reference serialization' in name:reqs=['FR-09','BR-02']
                    elif 'navigation' in name or 'adjacent' in name or 'first reading' in name:reqs=['FR-03','BR-01']
                    elif 'missing chapter and missing verse' in name:reqs=['FR-03','FR-07']
                    else:reqs=['FR-04']
                elif 'FeedbackGatewayTest' in name or 'FeedbackFormTest' in name:reqs=['FR-18']
                elif 'SearchHighlightUiTest' in name:reqs=['FR-08','BR-04','BR-05']
                elif 'ReaderInteractionTest' in name:
                    reqs=['FR-03','FR-07'] if 'locationPicker' in name else ['FR-09','FR-02','NFR-05']
                elif 'SettingsRevisionTest' in name:
                    reqs=['FR-19'] if 'Footer' in name else ['FR-01','FR-02'] if 'Label' in name else ['FR-04','FR-17','BR-04'] if 'Revelation' in name else ['FR-15']
                elif 'ReaderSmokeTest' in name:
                    if 'accentFreeSearch' in name:reqs=['FR-08','BR-05']
                    elif 'settingsHasFeedback' in name:reqs=['FR-02','FR-15','FR-18','FR-19']
                    elif 'fullContentContains' in name:reqs=['FR-03','FR-04','FR-06','FR-17','BR-01']
                    elif 'sourceCombinedRange' in name:reqs=['FR-04','FR-07','BR-01']
                    elif 'finalBook' in name or 'longPsalm' in name:reqs=['FR-03','FR-07']
                    else:reqs=['FR-01','FR-04','FR-06']
                elif 'editionsKeepIndependent' in name:reqs=['FR-09','BR-02','BR-03']
                elif 'unresolvedReferences' in name:reqs=['FR-05','FR-09','BR-02','BR-08']
                elif 'stateRoundTrips' in name:reqs=['FR-05','FR-09','FR-10','NFR-04']
                else:reqs=['FR-09','NFR-04']
                records.append({'id':allocate(prefix,name),'case_name':name,'requirements':reqs,
                  'level':level,'status':case['status'],'evidence_report':'reports/android/native-summary.json',
                  'evidence_group':field,'apk_sha256':native['apk_sha256'] if prefix=='ANDROID' else None,
                  'source_script':'backend/feedback-apps-script/test.cjs' if prefix=='MAIL' else ('scripts/android/'+name.split('.')[0]+'.py') if prefix=='FIXTURE' else
                     ('core/src/test/kotlin/vn/ngoiloibible/core/' if prefix=='JVM' else 'app/src/androidTest/java/vn/ngoiloibible/')+name.rsplit('.',1)[0].split('.')[-1]+'.kt',
                  'limitations':'Executed component/development-corpus coverage only;not full MVP,proofreading,licensing,TalkBack,performance or production feedback acceptance.'})
                if 'SearchHighlight' in name:
                    records[-1]['acceptance_criteria']=['AC-05.5'] if 'ClearButton' in name else ['AC-05.7']
                elif 'ReaderInteractionTest' in name:
                    records[-1]['acceptance_criteria']=['AC-02.5'] if 'locationPicker' in name else ['AC-06.4']
                elif 'SettingsRevisionTest' in name:
                    records[-1]['acceptance_criteria']=['AC-13.3'] if 'Footer' in name else ['AC-01.6'] if 'Label' in name else ['AC-01.3'] if 'Revelation' in name else ['AC-08.4']
    write_json('docs/06-quality/test-registry.json',{'baseline':BASELINE,'id_catalogue':catalogue,
               'authority':'Test IDs,exact existing case names,scope and evidence links;no execution performed by this generator.',
               'tests':records},refresh)


FR_STORIES = {1:[1],2:[1],3:[2],4:[1],5:[3],6:[4],7:[2,5],8:[5],9:[6],10:[7],
              11:[9],12:[9],13:[10],14:[11],15:[8],16:[1],17:[0],18:[12],19:[13]}
SCREENS = {1:'F-01',2:'Content metadata;no Settings source entry',3:'F-01;F-02',4:'F-01;F-06',
 5:'F-01',6:'F-01;F-02;F-03;F-04;F-05',7:'F-02;F-03',8:'F-03',9:'F-01;F-04',10:'F-05;F-06',
 11:'DEFERRED',12:'UF-05 DEFERRED',13:'DEFERRED',14:'DEFERRED',15:'F-08',16:'Content recovery state;native not implemented',
 17:'Internal data workflow;NOT_APPLICABLE reader conversion UI',18:'F-08;F-09;UF-06',19:'F-08;UF-07'}
COMPONENT = {1:'renderReader',2:'fixture/source metadata;native content package pending',3:'renderPicker/goTo/goChapter',
 4:'renderReader;source data',5:'rememberReading/renderReader/persist',6:'embedded data/local icon assets',
 7:'lookupBooks/getSearch/renderPicker',8:'getSearch/renderSearchResults',9:'saveVerse/removeSaved/commitPatch',
 10:'showAppearance/setFont/applyTheme',11:'NOT_IMPLEMENTED',12:'NOT_IMPLEMENTED',13:'NOT_IMPLEMENTED',
 14:'NOT_IMPLEMENTED',15:'renderSettings/showInfo/confirm-delete',16:'NOT_IMPLEMENTED native package manager',
 17:'scripts/extract_pdf_text.py;scripts/structure_bible_text.py',18:'showFeedback/previewFeedback;real transport NOT_IMPLEMENTED',19:'settingsVerse/renderSettings'}


def traceability(refresh):
    path = ROOT/'docs/02-requirements/traceability.csv'
    if path.exists() and not refresh:
        raise SystemExit('Traceability exists;review before --refresh')
    backlog = read('docs/02-requirements/backlog.md')
    ac_lines = {}
    for line in backlog.splitlines():
        ac = re.search(r'\bAC-\d+\.\d+\b',line)
        if ac and (line.startswith('| AC-') or line.startswith('- **AC-')):
            ac_lines[ac[0]] = line
    if len(ac_lines) != 63:
        raise SystemExit(f'Expected63criterion definition lines,got{len(ac_lines)};inspect format')
    reg = json.loads(read('docs/06-quality/test-registry.json'))['tests']
    rows=[]
    def make(item,typ,scope,goals,evidence,stories,acs,screens,component,parent=''):
        tests=[r for r in reg if item in r['requirements'] or item in r.get('content_criteria',[])]
        return {'item_id':item,'item_type':typ,'goal_ids':goals,'source_evidence_or_decision':evidence,
          'requirement_or_parent':parent or item,'scope_status':scope,'backlog_story_ids':';'.join(stories) or 'NOT_APPLICABLE / no selected story',
          'acceptance_criterion_ids':';'.join(acs) or 'MISSING explicit AC link;see verification method',
          'ux_screen_or_flow':screens,'architecture_or_component':component,
          'test_ids':';'.join(r['id'] for r in tests) or 'DEFERRED / no current execution case',
          'evidence_reports':';'.join(dict.fromkeys(r['evidence_report'] for r in tests if r['evidence_report'])) or 'MISSING Android/content execution evidence',
          'verification_status':'DEFERRED / no selected release acceptance' if scope=='Deferred' else 'Executed component/development-corpus PASS;full acceptance NOT_RUN' if any(r['status']=='PASS' for r in tests) else 'Historical browser evidence partial;not new D-18 Android acceptance' if any(r['level']=='browser-prototype' for r in tests) else 'NOT_RUN / no implementation evidence',
          'release_target':'Post-MVP;unassigned' if scope=='Deferred' else 'MVP 1.0 planned;not released',
          'link_basis':'AC links explicit;goals/screens/component relationships reviewed in baseline;tests only direct registry links,partial behavior not full acceptance',
          'gaps':'Full-corpus/native acceptance remains incomplete;see android-foundation.md for executed component/sample subset' if scope!='Deferred' else 'Outside selected MVP;no release commitment'}
    for number in range(1,20):
        item=f'FR-{number:02d}'
        acs=[ac for ac,line in ac_lines.items() if item in re.findall(r'\bFR-\d+\b',line)]
        goals='NOT_APPLICABLE selected MVP;future goal unassigned' if 11<=number<=14 else 'GOAL-003' if number in [18,19] else 'GOAL-002' if number in [2,4,15,16,17] else 'GOAL-001'
        evidence='D-17;C-03;C-04' if number<18 else 'D-15;D-17;C-06'
        if number in [2,15]:evidence+=';D-14'
        if number in [1,3,4,8,9,15,17,19]:evidence+=';D-18;CHG-005'
        row=make(item,'functional','Deferred' if 11<=number<=14 else 'Final/MVP',goals,evidence,
                 [f'US-{x:02d}' for x in FR_STORIES[number]],acs,SCREENS[number],COMPONENT[number])
        if (ROOT/'app/src/main/java/vn/ngoiloibible/MainActivity.kt').exists() and not 11<=number<=14:
            implementations={
              1:'app/MainActivity;BibleViewModel;ui/ReaderScreen',2:'data/BibleContentLoader;debug full content manifest;release attribution pending',
              3:'core/BibleModels;ui/Sheets;ui/ReaderScreen',4:'core/BibleSection;data/BibleContentLoader;ui/ReaderScreen;middle heading separation incomplete',
              5:'BibleViewModel;data/PersonalStateStore',6:'debug assets;core has no network dependency;INTERNET for user-triggered feedback only',
              7:'core/BibleSearch;ui/Sheets;ui/Screens',8:'core/BibleSearch;ui/Screens',9:'BibleViewModel;data/PersonalStateStore;ui/Screens',
              10:'ui/Theme;ui/Sheets;BibleViewModel',15:'ui/Screens;ui/Sheets;data/PersonalStateStore',
              16:'full content loader integrity only;package update/recovery NOT_IMPLEMENTED',
              17:'scripts/extract_pdf_text.py;structure_bible_text.py;scripts/android/prepare_full_content.py',
              18:'FeedbackSession;FeedbackHttpGateway;Apps Script Code.gs;Google activation/live delivery BLOCKED',19:'BibleViewModel footerVerse;core randomVerse;ui/Screens'}
            row['architecture_or_component']=implementations[number]
            if number in [3,4,6,7,8,17,19]:row['source_evidence_or_decision']+=';CHG-004;ADR-004'
            if number in [4,8,17]:row['gaps']+=';Middle headings/cross-references/notes not fully separated from verse text;FR-04/BR-04 acceptance incomplete'
        if number==17:
            row['evidence_reports']+=';output/bible/android-full/bible_content.qa.json;output/bible/android-full/source-map.json;docs/history/pre-baseline-1.0/files/output/bible/bb.manifest.json;docs/history/pre-baseline-1.0/files/output/bible/bb.structure-report.json;docs/history/pre-baseline-1.0/files/output/bible/bb.delivery-check.json'
            row['verification_status']='Extraction/structure artifacts available and hash-checked;proofreading/licensing approval NOT_DONE'
        rows.append(row)
    for number in range(1,9):
        item=f'NFR-{number:02d}'
        acs=[ac for ac,line in ac_lines.items() if item in re.findall(r'\bNFR-\d+\b',line)]
        stories=sorted({f'US-{int(ac.split("-")[1].split(".")[0]):02d}' for ac in acs})
        rows.append(make(item,'nonfunctional','Final/MVP target','GOAL-002' if number in [3,4,6,7,8] else 'GOAL-001',
                         'D-17;product NFR measurement method',stories,acs,'Cross-cutting MVP screens',
                         'Native foundation exists;full NFR measurement pending;see android-foundation.md'))
    rule_parents={1:'FR-04',2:'FR-09',3:'FR-04',4:'FR-08',5:'FR-08',6:'FR-07',7:'FR-06',8:'FR-16',9:'FR-15',10:'FR-13',11:'FR-13',12:'FR-18',13:'FR-19'}
    for number,parent in rule_parents.items():
        item=f'BR-{number:02d}'
        acs=[ac for ac,line in ac_lines.items() if item in re.findall(r'\bBR-\d+\b',line)]
        stories=sorted({f'US-{int(ac.split("-")[1].split(".")[0]):02d}' for ac in acs})
        row=make(item,'business-rule','Deferred' if number in [10,11,13] else 'Final/MVP',
                 'GOAL-002','D-17;conditional scope in product rules',stories,acs,'Cross-cutting / conditional scope',
                 'See parent requirement and technical specification',parent)
        if number==13:
            row['requirement_or_parent']='Future habits change;not FR-19 completion tracking'
            row['test_ids']='DEFERRED / no habit tracking in MVP'
            row['evidence_reports']='NOT_APPLICABLE selected MVP'
        if number==4:row['gaps']+=';Full-corpus middle headings/cross-references remain in some text units;not fully compliant'
        rows.append(row)
    for number in range(1,13):
        item=f'PDF-AC-{number:02d}'
        row=make(item,'content-acceptance','Final/release gate','GOAL-002','D-03;D-12;D-17',
                 ['US-00'],[item],'Internal review workflow;not reader import UI',
                 'Content preparation pipeline;manual approval pending','FR-17')
        row['evidence_reports']='docs/history/pre-baseline-1.0/files/output/bible/bb.manifest.json;docs/history/pre-baseline-1.0/files/output/bible/bb.raw-qa.json;docs/history/pre-baseline-1.0/files/output/bible/bb.structure-report.json;docs/history/pre-baseline-1.0/files/output/bible/bb.delivery-check.json'
        row['verification_status']='Technical reports provide partial evidence only;full PDF acceptance NOT_APPROVED'
        rows.append(row)
    if (ROOT/'docs/06-quality/pending-source-changes.json').exists():
        pending=json.loads(read('docs/06-quality/pending-source-changes.json'))
        built=pending['status']=='verified_internal_debug_build'
        for row in rows:
            if row['scope_status']!='Deferred':
                row['verification_status']='Internal build/component PASS;full MVP acceptance NOT_DONE;see latest APK report' if built else 'Recorded0.4.0 component evidence;current Android source NOT_RUN;see pending-source-changes.md'
            if built:
                row['evidence_reports']+=';'+pending['latest_build_report']
                row['gaps']+=';Full acceptance,licensing,live feedback,TalkBack and200%font remain unverified'
            if any(ac in row['acceptance_criterion_ids'] for ac in ['AC-01.3','AC-01.6','AC-02.5','AC-07.1']):
                row['source_evidence_or_decision']+=';D-20;CHG-007'
                row['evidence_reports']+=';docs/06-quality/pending-source-changes.json'
                if not built:row['gaps']+=';D-20 Android build/launcher/UI NOT_RUN by owner request'
            if any(ac in row['acceptance_criterion_ids'] for ac in ['AC-02.2','AC-02.5','AC-05.5','AC-07.1']):
                row['source_evidence_or_decision']+=';D-22;CHG-009'
            if any(ac in row['acceptance_criterion_ids'] for ac in ['AC-02.4','AC-05.4','AC-05.5']):
                row['source_evidence_or_decision']+=';D-23;CHG-010'
                row['evidence_reports']+=';reports/search/20261026-history-ranking/summary.json'
                row['gaps']+=';D-23 Android IME/history persistence/labels NOT_RUN'
            if any(ac in row['acceptance_criterion_ids'] for ac in ['AC-06.4','AC-12.1','AC-12.2','AC-12.4']):
                row['source_evidence_or_decision']+=';D-24;CHG-011'
                row['evidence_reports']+=';reports/feedback/20261026-required-email/summary.json'
                row['gaps']+=';D-24 native NOT_RUN;deployment missing doGet;POST/mailbox NOT_RUN'
            if 'AC-07.1' in row['acceptance_criterion_ids']:
                row['source_evidence_or_decision']+=';D-25;CHG-012'
                row['evidence_reports']+=';reports/ux/20261026-light-palette/summary.json'
                row['gaps']+=';D-25 static palette audit only;native renderer NOT_RUN'
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    print('Traceability: '+str(len(rows))+' rows; explicit criterion lines: '+str(len(ac_lines)))


def manifest(refresh):
    files=[ROOT/'README.md',ROOT/'AGENTS.md',ROOT/'design/README.md',ROOT/'output/bible/README.md']
    files += [p for p in (ROOT/'docs').rglob('*') if p.is_file()
              and not any(x in p.relative_to(ROOT/'docs').parts for x in ['history','audits'])
              and p.name not in ['baseline-manifest.json','validation-report.json']]
    files += [p for p in (ROOT/'scripts/docs').glob('*.py')]
    files += [p for p in (ROOT/'scripts/android').glob('*.py')]
    files += [p for p in (ROOT/'reports/android').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'reports/history').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'reports/feedback').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'reports/builds').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'reports/search').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'reports/ux').rglob('*') if p.is_file()]
    files += [p for p in (ROOT/'backend/feedback-apps-script').glob('*') if p.is_file()]
    files += [p for p in (ROOT/'output/bible/android-full').glob('*') if p.is_file()]
    files += [ROOT/'output/bible/editorial-corrections.json',ROOT/'output/bible/pdf-typography.json', ROOT/'app/feedback.properties']
    files += list((ROOT/'design/app-icon').glob('*'))
    files += list((ROOT/'scripts/android').glob('*.ps1'))
    for base in ['app/src','core/src','gradle/wrapper']:
        files += [p for p in (ROOT/base).rglob('*') if p.is_file()]
    files += [ROOT/name for name in ['.gitignore','.gitattributes','gradlew','gradlew.bat',
              'settings.gradle.kts','build.gradle.kts','gradle.properties',
              'core/build.gradle.kts','core/gradle.lockfile',
              'app/build.gradle.kts','app/gradle.lockfile','app/proguard-rules.pro'] if (ROOT/name).is_file()]
    for directory in ['scripts/release','release','reports/releases']:
        files += [p for p in (ROOT/directory).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    protected=json.loads(read('docs/history/pre-baseline-1.0/manifest.json'))['files']
    protected={name:info for name,info in protected.items()
               if name.startswith(('design/','scripts/','output/','tmp/')) and not name.endswith('README.md')}
    metadata={'baseline_id':BASELINE,'document_revision':'1.1.13','date':'2026-10-29',
       'revision_date':'2026-10-29' if (ROOT/'reports/android/native-summary.json').exists() else '2026-10-25',
       'product_scope_status':'Final by explicit owner statement;see baseline.md',
       'document_status':'Consolidated current specification',
       'approval_limit':'Scope confirmation is not hash-specific signoff,new technical choice,release approval or test execution.',
       'git_status':'Unavailable:not a Git repository;no commit/branch asserted',
       'release_status':'Not publicly released;debug foundation evidence in reports/android/native-summary.json' if (ROOT/'reports/android/native-summary.json').exists() else 'Not released;Android implementation not started',
       'generated_at_utc':datetime.now(timezone.utc).isoformat(),
       'files':{p.relative_to(ROOT).as_posix():sha(p) for p in sorted(set(files))},
       'history_manifest':'docs/history/pre-baseline-1.0/manifest.json',
       'history_manifest_sha256':sha(ROOT/'docs/history/pre-baseline-1.0/manifest.json'),
       'protected_application_data_and_assets':protected}
    write_json('docs/00-governance/baseline-manifest.json',metadata,refresh)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['registry','traceability','manifest'])
    parser.add_argument('--refresh',action='store_true')
    args=parser.parse_args()
    {'registry':registry,'traceability':traceability,'manifest':manifest}[args.action](args.refresh)
