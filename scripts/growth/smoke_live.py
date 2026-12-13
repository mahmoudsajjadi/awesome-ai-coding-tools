"""Read-only smoke check against the public GitHub Pages deployment."""
import argparse, json, sys, time, urllib.request, urllib.parse
BASE='https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/'
def fetch(path):
    url=BASE+path;url+=('&' if '?' in url else '?')+'smoke='+str(int(time.time()))
    req=urllib.request.Request(url,headers={'User-Agent':'awesome-ai-coding-tools-release-check','Cache-Control':'no-cache'})
    with urllib.request.urlopen(req,timeout=20) as r:return r.read().decode('utf-8')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--expected-count',type=int);a=p.parse_args()
    try:
        home=fetch('');assert any(f'name="growth-release" content="{v}"' in home for v in ('v2','v3','v4')),'Homepage is not V2 (deployment/cache mismatch)'
        app=fetch('growth/app.js');assert 'function estimateCost(' in app,'Incorrect JavaScript version'
        css=fetch('growth/style.css');assert '.quick-start' in css,'Incorrect CSS version'
        catalog=json.loads(fetch('tools.json'));count=len(catalog['tools']);assert count==catalog['toolCount'],'Catalog count mismatch'
        if a.expected_count is not None:assert count==a.expected_count,f'Expected {a.expected_count} entries, got {count}'
        fallback=fetch('growth/all-tools.html');assert f'{count} catalog entries.' in fallback,'Stale static catalog'
        sitemap=fetch('growth-sitemap.xml');assert 'growth/all-tools.html' in sitemap,'Stale sitemap'
        print(f'PASS: V2 HTML, JavaScript, CSS, {count} entries, static fallback and sitemap.')
        return 0
    except Exception as e:print('FAIL:',e,file=sys.stderr);return 1
if __name__=='__main__':raise SystemExit(main())
