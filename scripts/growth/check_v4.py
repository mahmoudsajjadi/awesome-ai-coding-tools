"""Check local V4 pages, local links, fragments and asset sizes without network access."""
import pathlib,sys, re
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
ROOT=pathlib.Path(__file__).resolve().parents[2]/'docs'
class Page(HTMLParser):
    def __init__(self,text):super().__init__();self.ids=set();self.duplicate=set();self.links=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);i=a.get('id')
        if i:
            if i in self.ids:self.duplicate.add(i)
            self.ids.add(i)
        for k in ('href','src','action'):
            if a.get(k):self.links.append(a[k])
def main():
    errors=[];pages=[ROOT/'index.html',*sorted((ROOT/'growth/v4').glob('*.html'))]
    for p in pages:
        doc=Page(p.read_text(encoding='utf-8'))
        if doc.duplicate:errors.append(f'{p.name}: duplicate IDs: {doc.duplicate}')
        for l in doc.links:
            u=urlsplit(l)
            if u.scheme or u.netloc:continue
            q=(p.parent/unquote(u.path)).resolve() if u.path else p
            if q.is_dir():q=q/'index.html'
            if not q.is_relative_to(ROOT.resolve()) or not q.exists():errors.append(f'{p.name}: missing local link {l}');continue
            if u.fragment and q.suffix=='.html' and u.fragment not in Page(q.read_text(encoding='utf-8')).ids:errors.append(f'{p.name}: missing fragment {l}')
    for rel,max_bytes in [('growth/v4/design.css',16000),('growth/v4/memory.js',16000),('growth/v4/social-card.png',200000)]:
        q=ROOT/rel
        if not q.is_file() or q.stat().st_size>max_bytes:errors.append(f'{rel}: missing or exceeds {max_bytes} bytes')
    if errors:print('\n'.join(errors));return 1
    print(f'PASS: {len(pages)} V4/home pages, local links, IDs and new asset budgets.');return 0
if __name__=='__main__':raise SystemExit(main())
