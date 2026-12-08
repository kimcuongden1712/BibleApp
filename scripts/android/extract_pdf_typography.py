"""Read font runs from the unchanged source PDF. Password is prompted, never saved.

Typography output is evidence, not scripture proofreading or release approval.
"""
from pathlib import Path
import argparse
import getpass
import hashlib
import json
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[2]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=Path('D:/BB.pdf'))
    parser.add_argument('--pages',default='227,229,1,1919,2422')
    parser.add_argument('--output',type=Path,default=ROOT/'.tooling/pdf-typography-preview.json')
    args=parser.parse_args()
    source_pages={row['page']:row for row in (json.loads(line) for line in (ROOT/'output/bible/bb.pages.jsonl').read_text('utf-8').splitlines())}
    digest=hashlib.sha256(args.source.read_bytes()).hexdigest()
    if digest!='81c0c45531336d0693302433d520282a806c5cabffbfb2321619b3e04b5d52be':raise SystemExit('Source PDF hash changed')
    reader=PdfReader(args.source)
    if reader.is_encrypted:
        password=getpass.getpass('PDF password (not stored): ')
        unlocked=reader.decrypt(password)
        del password
        if not unlocked:raise SystemExit('Cannot open source PDF')
    pages=range(1,len(reader.pages)+1) if args.pages=='all' else [int(value) for value in args.pages.split(',')]
    results=[]
    for number in pages:
        fragments=[]
        def collect(text,cm,tm,font,size):
            if text:
                name=str((font or {}).get('/BaseFont','unknown'))
                fragments.append({'text':text,'font':name,'size':float(size),'bold':any(token in name.lower() for token in ['bold','black','demi']),
                                  'x':float(tm[4]),'y':float(tm[5])})
        extracted=reader.pages[number-1].extract_text(visitor_text=collect) or ''
        if ''.join(f['text'] for f in fragments)!=extracted:raise ValueError(f'Visitor text does not reconstruct page {number}')
        if extracted!=source_pages[number]['text']:raise ValueError(f'Extracted text differs from preserved page {number}')
        bold=[];italic=[]
        for fragment in fragments:
            bold.extend([fragment['bold']]*len(fragment['text']))
            italic.extend(['italic' in fragment['font'].lower()]*len(fragment['text']))
        styled=[];offset=0
        for line_number,line_with_break in enumerate(extracted.splitlines(keepends=True),1):
            line=line_with_break.rstrip('\r\n')
            active=[i for i,c in enumerate(line) if not c.isspace()]
            if active and any(bold[offset+i] or italic[offset+i] for i in active):
                def ranges(flags):
                    output=[];start=None
                    for i in range(len(line)+1):
                        enabled=i<len(line) and flags[offset+i]
                        if enabled and start is None:start=i
                        if not enabled and start is not None:output.append([start,i]);start=None
                    return output
                styled.append({'line':line_number,'text':line,'bold':ranges(bold),'italic':ranges(italic),
                    'all_bold':all(bold[offset+i] for i in active),'all_italic':all(italic[offset+i] for i in active)})
            offset+=len(line_with_break)
        results.append({'page':number,'text_sha256':hashlib.sha256(extracted.encode('utf-8')).hexdigest(),
                        'styled_lines':styled,'visitor_reconstructs_text':True})
        if args.pages!='all':
            print(json.dumps({'page':number,'reconstructs':results[-1]['visitor_reconstructs_text'],
                'fonts':sorted({(f['font'],f['size']) for f in fragments}),
                'bold_samples':[f['text'] for f in fragments if f['bold']][:12]},ensure_ascii=False),flush=True)
        elif number%100==0:print(f'Read typography {number}/{len(reader.pages)}',flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps({'source_pdf_sha256':digest,'source_pages_sha256':hashlib.sha256((ROOT/'output/bible/bb.pages.jsonl').read_bytes()).hexdigest(),
        'method':'pypdf visitor font names;all glyph spans and text reconstructed exactly',
        'pages':results},ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    print(f'Typography saved for {len(results)} pages',flush=True)

if __name__=='__main__':main()
