"""Read-only GET health probe. Never POSTs feedback or sends email."""
from pathlib import Path
from datetime import datetime, timezone
import json
import argparse
import re
import html
import urllib.request
import urllib.error
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[2]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=ROOT/'reports/feedback'/('endpoint-health-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'.json'))
args=parser.parse_args()
path=args.output.resolve()
if not path.is_relative_to((ROOT/'reports').resolve()) or path.exists():
    raise SystemExit('Choose a new evidence file under reports/.')
endpoint=next(line.split('=',1)[1].strip() for line in (ROOT/'app/feedback.properties').read_text('utf-8').splitlines() if line.startswith('feedbackEndpoint='))
report={'method':'GET','email_sent':False,'checked_at_utc':datetime.now(timezone.utc).isoformat(),
        'endpoint':endpoint,'status':'unavailable'}
try:
    with urllib.request.urlopen(endpoint,timeout=30) as response:
        report['http_status']=response.status
        report['response_host']=urlparse(response.url).hostname
        body=response.read(32769)
        if len(body)>32768:raise ValueError('Response too large')
        decoded=body.decode('utf-8',errors='replace')
        try:parsed=json.loads(decoded)
        except json.JSONDecodeError:
            visible=html.unescape(re.sub('<[^>]+>',' ',decoded))
            visible=re.sub(r'\s+',' ',visible)
            report['response_kind']='non_json'
            if 'doGet' in visible and ('Không tìm thấy' in visible or 'not found' in visible.lower()):
                report['diagnosis']='missing_doGet_in_deployed_version'
            else:report['diagnosis']='non_json_or_access_page'
            raise
        report['service']=parsed.get('service')
        report['enabled']=parsed.get('enabled')
        if parsed.get('service')=='ngoi-loi-feedback' and parsed.get('enabled') is True:
            report['status']='ready_health_only'
        else:report['status']='unexpected_or_disabled'
except (OSError,ValueError) as error:
    report['error_type']=type(error).__name__
    if isinstance(error,urllib.error.HTTPError):report['http_status']=error.code
path.parent.mkdir(parents=True,exist_ok=True)
path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False))
raise SystemExit(0 if report['status']=='ready_health_only' else 1)
