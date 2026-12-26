"""Search headings and retrieve one section without loading the entire corpus."""
from pathlib import Path
import argparse,re
base=Path(__file__).resolve().parents[1]/'references'
ap=argparse.ArgumentParser()
ap.add_argument('query',help='heading, component, or keyword')
ap.add_argument('--file',help='relative path under references')
ap.add_argument('--limit',type=int,default=10)
a=ap.parse_args()
def sections(p):
    lines=p.read_text(encoding='utf8').splitlines()
    start,head,code=0,p.stem,False
    for i,line in enumerate(lines):
        if line.lstrip().startswith('```'):code=not code
        if not code and re.match(r'^#{1,6} ',line):
            if i>start:yield head,start+1,'\n'.join(lines[start:i])
            head=line.lstrip('# ');start=i
    yield head,start+1,'\n'.join(lines[start:])
if a.file:
    f=(base/a.file).resolve()
    if not f.is_relative_to(base) or f.suffix!='.md' or not f.is_file():ap.error('invalid reference')
    files=[f]
else:files=sorted(f for f in base.rglob('*.md') if f.parent.name!='stories')
results=[]
q=a.query.casefold()
for p in files:
    for h,i,body in sections(p):
        score=3 if q==h.casefold() else 2 if q in h.casefold() else 1 if q in body.casefold() else 0
        if score:results.append((-score,p.relative_to(base).as_posix(),i,h,body))
if not results:raise SystemExit('No match')
for _,path,i,h,s in sorted(results)[:max(1,a.limit)]:
    print(f'{path}:{i}  {h}')
    if a.file:print(s)
