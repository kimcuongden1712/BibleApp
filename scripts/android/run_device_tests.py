"""Run development-app tests on an explicitly selected emulator, not personal devices.

Python 3.10+ standard library. Requires built debug/test APKs and a booted emulator.
This resets only vn.ngoiloibible.app.sample on that emulator. No other device,
package or production app is touched. Captures actual results and test screenshots.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import re
import subprocess

ROOT=Path(__file__).resolve().parents[2]
PACKAGE='vn.ngoiloibible.app.sample'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serial',required=True)
    parser.add_argument('--adb',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,default=ROOT/'reports/android')
    args=parser.parse_args()
    if not args.serial.startswith('emulator-'):
        raise SystemExit('Only an explicitly selected disposable emulator is supported.')
    adb=args.adb.resolve()
    def command(*words,check=True,binary=False):
        result=subprocess.run([str(adb),'-s',args.serial,*words],capture_output=True,
                              text=not binary,encoding=None if binary else 'utf-8',errors=None if binary else 'replace',
                              timeout=600 if words[:3]==('shell','am','instrument') else 300)
        if check and result.returncode:
            raise RuntimeError('ADB command failed: '+' '.join(words[:4]))
        return result.stdout
    if command('shell','getprop','ro.boot.qemu').strip()!='1':
        raise SystemExit('Target is not a QEMU emulator;refusing to reset package data.')
    if command('shell','getprop','sys.boot_completed').strip()!='1':
        raise SystemExit('Emulator not yet booted.')
    app=ROOT/'app/build/outputs/apk/debug/app-debug.apk'
    tests=ROOT/'app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk'
    if not app.is_file() or not tests.is_file():raise SystemExit('Build app and AndroidTest APK first.')
    sources=[p for directory in ['app/src','core/src'] for p in (ROOT/directory).rglob('*') if p.is_file()]
    sources += [p for p in (ROOT/'backend/feedback-apps-script').glob('*') if p.is_file() and p.suffix in ['.gs','.json','.cjs']]
    sources += [ROOT/name for name in ['settings.gradle.kts','build.gradle.kts','gradle.properties',
                'app/build.gradle.kts','app/gradle.lockfile','app/proguard-rules.pro',
                'core/build.gradle.kts','core/gradle.lockfile','gradle/wrapper/gradle-wrapper.properties',
                'gradle/wrapper/gradle-wrapper.jar'] if (ROOT/name).is_file()]
    stale=[p.relative_to(ROOT).as_posix() for p in sources
           if p.suffix!='.lockfile' and p.stat().st_mtime>(tests if 'androidTest' in p.parts else app).stat().st_mtime]
    if stale:raise SystemExit('Build is older than source;rebuild first: '+repr(stale))
    output=args.output_dir.resolve()
    if not output.is_relative_to((ROOT/'reports').resolve()):
        raise SystemExit('Evidence must remain under reports/.')
    if (output/'instrumentation.json').exists() or (output/'instrumentation.txt').exists():
        raise SystemExit('Evidence run already exists;choose a new output directory.')
    output.mkdir(parents=True,exist_ok=True)
    source_hashes={p.relative_to(ROOT).as_posix():sha(p) for p in sources}
    command('install','-r',str(app));command('install','-r',str(tests))
    package_dump=command('shell','dumpsys','package',PACKAGE)
    version=re.search(r'^\s*versionName=(\S+)\s*$',package_dump,re.M)
    if not version:raise SystemExit('Installed package versionName is unavailable;cannot attribute this run.')
    command('shell','pm','clear',PACKAGE)
    airplane=command('shell','settings','get','global','airplane_mode_on').strip()
    command('shell','cmd','connectivity','airplane-mode','enable')
    cases={};current={}
    try:
        raw=command('shell','am','instrument','-w','-r',PACKAGE+'.test/androidx.test.runner.AndroidJUnitRunner')
        (output/'instrumentation.txt').write_text(raw,encoding='utf-8')
        for line in raw.splitlines():
            match=re.match(r'INSTRUMENTATION_STATUS: (class|test|stack)=(.*)',line)
            if match:current[match[1]]=match[2]
            code=re.match(r'INSTRUMENTATION_STATUS_CODE: (-?\d+)',line)
            if code and int(code[1])!=1 and current.get('class') and current.get('test'):
                name=current['class']+'.'+current['test']
                cases[name]={'name':name,'status':'PASS' if int(code[1])==0 else 'FAIL','status_code':int(code[1]),
                             'failure':current.get('stack')}
                current={}
        changed_sources=[name for name,digest in source_hashes.items() if sha(ROOT/name)!=digest]
        passed=bool(cases) and all(c['status']=='PASS' for c in cases.values()) and 'FAILURES!!!' not in raw and 'OK (' in raw and not changed_sources
        screens=[]
        for name in ['reader.png','settings.png','settings-top.png','last-chapter.png',
                     'verse-popup.png','current-chapter-picker.png','about.png','search-highlight.png',
                     'picker-three-steps.png','search-suggestions.png','search-history-three.png','appearance-dark-tiles.png','appearance-prototype-layout.png']:
            image=command('exec-out','run-as',PACKAGE,'cat','files/test-evidence/'+name,check=False,binary=True)
            if image.startswith(b'\x89PNG'):
                (output/'screens').mkdir(exist_ok=True)
                (output/'screens'/name).write_bytes(image);screens.append((output/'screens'/name).relative_to(ROOT).as_posix())
        report={'status':'passed' if passed else 'failed','recorded_at_utc':datetime.now(timezone.utc).isoformat(),
                'device_serial':args.serial,'android_api':command('shell','getprop','ro.build.version.sdk').strip(),
                'version_name':version[1],
                'airplane_mode_during_test':True,'package':PACKAGE,'app_apk_sha256':sha(app),'test_apk_sha256':sha(tests),
                'source_sha256':source_hashes,'sources_changed_during_run':changed_sources,
                'cases':list(cases.values()),'screens':screens,
                'limitations':['Isolated emulator with development-only unreviewed full corpus;not approval of scripture accuracy or publication rights.','No certification of TalkBack,200%systemfont,full-corpus performance or production feedback.']}
        (output/'instrumentation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'status':report['status'],'cases':len(cases),'failed':[c['name'] for c in cases.values() if c['status']!='PASS'],'screens':screens}))
        if not passed:raise SystemExit(1)
    finally:
        if airplane!='1':command('shell','cmd','connectivity','airplane-mode','disable',check=False)


if __name__=='__main__':main()
