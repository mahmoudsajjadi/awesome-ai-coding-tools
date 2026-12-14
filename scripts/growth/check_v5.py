"""Offline checks for V5 release. Does not make any network requests."""
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import pathlib,xml.etree.ElementTree as ET,sys
from v5_build import URLS, OUT, ROOT, BASE
class HTML(HTMLParser):
    def __init__(self,text):super().__init__();self.ids=set();self.dupes=set();self.links=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);i=a.get('id')
        if i:
            if i in self.ids:self.dupes.add(i)
            self.ids.add(i)
        for k in ('href','src','action'):
            if a.get(k):self.links.append(a[k])
def main():
    docs=ROOT/'docs';errors=[]
    for p in (OUT/'index.html',OUT/'hardware-guide.html'):
        d=HTML(p.read_text(encoding='utf-8'))
        if d.dupes:errors.append(f'{p}: duplicate IDs {d.dupes}')
        for l in d.links:
            u=urlsplit(l)
            if u.scheme or u.netloc:continue
            q=(p.parent/unquote(u.path)).resolve() if u.path else p
            if q.is_dir():q=q/'index.html'
            if not q.is_relative_to(docs) or not q.is_file():errors.append(f'{p.name}: broken link {l}');continue
            if u.fragment and q.suffix=='.html' and u.fragment not in HTML(q.read_text(encoding='utf-8')).ids:errors.append(f'{p.name}: missing fragment {l}')
    home=(docs/'index.html').read_text(encoding='utf-8')
    for marker in ('name="growth-v5" content="1"','growth/v5/index.html','growth/v5/hardware-guide.html'):
        if marker not in home:errors.append('Missing homepage integration: '+marker)
    sitemap=ET.parse(docs/'growth-sitemap.xml');locs=[e.text for e in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    for u in URLS:
        if locs.count(u)!=1:errors.append('Missing or duplicate sitemap URL: '+u)
    for f,limit in [('planner.js',12000),('planner.css',12000),('models.json',12000),('index.html',30000),('hardware-guide.html',30000),('social-card.png',200000)]:
        if (OUT/f).stat().st_size>limit:errors.append(f+' exceeds asset budget')
    if errors:print(*errors,sep='\n');return 1
    print('PASS: V5 local links, homepage, sitemap and asset budgets.');return 0
if __name__=='__main__':raise SystemExit(main())
