"""Offline release checks or contrast for two opaque sRGB hex values."""
from pathlib import Path
import json,re,sys,xml.etree.ElementTree as ET,hashlib
from urllib.parse import unquote
root=Path(__file__).resolve().parents[1]
def read(f):return (root/f).read_text(encoding='utf8')
def rgb(h):
    if not re.fullmatch('#?[0-9a-fA-F]{6}',h):raise ValueError(h)
    return list(bytes.fromhex(h.lstrip('#')))
def lum(c):
    v=[a/255 for a in c]
    return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip([.2126,.7152,.0722],v))
def contrast(a,b):
    x,y=sorted([lum(rgb(c) if isinstance(c,str) else c) for c in (a,b)])
    return (y+.05)/(x+.05)
def check(ok,msg):
    if not ok:raise ValueError(msg)
def main():
    if len(sys.argv)==3:
        value=contrast(*sys.argv[1:])
        print(f'{value:.3f}:1   text >=4.5: {value>=4.5}   >=3: {value>=3}')
        return
    if len(sys.argv)!=1:raise SystemExit('check.py [foregroundHex backgroundHex]')
    spec=root/'references/design'
    check(len(list(spec.rglob('*.md')))==39,'spec count')
    check(len(list(spec.rglob('*.svg')))==35,'diagram count')
    stories=read('references/stories.md')
    check(len(set(re.findall(r'path=/story/([^)]*)',stories)))==587,'story index')
    examples=list((root/'references/stories').glob('*.md'))
    check(len(examples)==109 and sum(read(f).count('export const ') for f in examples)==587,'story sources')
    broken=[]
    for f in root.rglob('*.md'):
        s=re.sub(r'```.*?```','',read(f),flags=re.S)
        for u in re.findall(r'\]\(([^)\n]+)\)',s):
            if ':' in u or u.startswith('#'):continue
            dest=(f.parent/unquote(u.split('#')[0])).resolve()
            if not(dest.is_relative_to(root) and dest.is_file()):broken.append((f.name,u))
    check(not broken,broken[:12])
    for f in root.rglob('*.svg'):
        for e in ET.parse(f).iter():
            check(not e.tag.endswith('script') and all(not k.endswith('href') or v.startswith('#') for k,v in e.attrib.items()),f)
    css=read('assets/endfield.css')
    check(css.count('{')==css.count('}'),'CSS braces')
    themes=json.loads(read('assets/tokens.json'))['themes']
    for (theme,vals),body in zip(themes.items(),css.split('}')[:2]):
        check(vals==dict(re.findall(r'--ef-([\w-]+): ([^;]+);',body)),theme)
        for bg in ['surface','surface-raised','surface-sunken','surface-muted']:
            for txt in ['ink','ink-secondary','accent-ink']:
                check(contrast(vals[txt],vals[bg])>=4.5,(theme,txt,bg))
            for state in ['button','button-hover','button-pressed']:
                c=vals[state]
                if c.startswith('rgb'):
                    alpha=float(c.split('/')[-1].strip(' )'))
                    c=[v*(1-alpha)+255*alpha for v in rgb(vals[bg])]
                check(contrast(c,vals['on-button'] if state=='button' else '#ffffff')>=4.5,(theme,state,bg))
    check(':enabled:is(:hover,:active)' not in css and 'action"]:enabled:active { background: var(--ef-action-pressed)' in css,'button states')
    samples=json.loads(read('assets/palettes.json'))['themes']
    check(samples==json.loads(re.search('const themes=(.*);',read('assets/studio.html'))[1]),'studio palette')
    for name,colors in samples.items():
        for fg,bg in [('ink','surface'),('on','accent'),('on','pressed'),('label','surface')]:
            check(contrast(colors[fg],colors[bg])>=4.5,(name,fg,bg))
    if (root/'manifest.json').exists():
        manifest=json.loads(read('manifest.json'))
        for f,digest in manifest.items():
            check(hashlib.sha256((root/f).read_bytes()).hexdigest()==digest,f)
    print('PASS: offline references, SVG, story sources, CSS tokens, 48 theme and 32 palette contrast pairs')
if __name__=='__main__':main()
