"""Compare deployed V5 assets to local bytes; detects stale releases, not JS behavior."""
import argparse, hashlib, json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, sys
from v5_build import ROOT, BASE, URLS

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--local-base',help='Optional local http://localhost:8000/ preview');a=p.parse_args();base=a.local_base or BASE
    if a.local_base:
        u=urllib.parse.urlsplit(base)
        if u.scheme!='http' or u.hostname not in ('localhost','127.0.0.1') or u.username or u.password:p.error('Only localhost HTTP preview is supported')
    base=base.rstrip('/')+'/'
    def fetch(path):
        req=urllib.request.Request(base+path+'?v5check='+str(time.time_ns()),headers={'User-Agent':'AI-Coding-Tools-V5-smoke/1.0','Cache-Control':'no-cache'})
        with urllib.request.urlopen(req,timeout=20) as r:
            data=r.read(4_000_001)
            if len(data)>4_000_000:raise ValueError('Unexpected oversized response: '+path)
            return data
    try:
        home=fetch('').decode('utf-8')
        if 'name="growth-v5" content="1"' not in home:raise ValueError('V5 homepage marker not found; inspect GitHub Pages deployment')
        for f in ('index.html','hardware-guide.html','planner.js','planner.css','models.json','social-card.png'):
            rel='growth/v5/'+f;live=fetch(rel);local=(ROOT/'docs'/rel).read_bytes()
            if f.endswith('.png'):
                matched=live==local
            else:
                matched=live.replace(b'\r\n',b'\n')==local.replace(b'\r\n',b'\n')
            if not matched:raise ValueError('Deployed file differs from local checkout: '+rel)
            print('PASS content match (normalized line endings):',rel)
        d=json.loads(fetch('tools.json'))
        if d['toolCount']!=len(d['tools']):raise ValueError('Catalog count mismatch')
        tree=ET.fromstring(fetch('growth-sitemap.xml'));locs={e.text for e in tree.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        if not set(URLS)<=locs:raise ValueError('Sitemap missing V5 URLs')
        print('PASS: V5 deployment assets and sitemap;',len(d['tools']),'catalog entries. Browser interactions still require testing.');return 0
    except (OSError,ValueError,KeyError,ET.ParseError) as e:print('FAIL:',e,file=sys.stderr);return 1
if __name__=='__main__':raise SystemExit(main())
