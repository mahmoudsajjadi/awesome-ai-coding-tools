"""Check live V4 release and static assets. No browser functionality implied."""
import urllib.request,urllib.parse,json,time,sys
BASE='https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/'
def fetch(path):
    req=urllib.request.Request(BASE+path+'?v4check='+str(int(time.time())),headers={'User-Agent':'AI-Coding-Tools-V4-smoke/1.0','Cache-Control':'no-cache'})
    with urllib.request.urlopen(req,timeout=20) as r:return r.read()
def main():
    try:
        home=fetch('').decode();assert 'name="growth-release" content="v4"' in home,'V4 homepage not live';assert 'growth/v4/design.css' in home
        for f,needle in [('memory-explorer.html','matrix-form'),('local-coding.html','documented local-provider candidates'),('catalog-pulse.html','Reviewed compatibility records'),('memory.js','estimateMemory'),('design.css','v4-hero')]:assert needle in fetch('growth/v4/'+f).decode(),f
        assert fetch('growth/v4/social-card.png').startswith(b'\x89PNG\r\n\x1a\n')
        data=json.loads(fetch('tools.json'));assert len(data['tools'])==data['toolCount'];s=fetch('growth-sitemap.xml').decode()
        for slug in ('memory-explorer','local-coding','catalog-pulse'):assert BASE+'growth/v4/'+slug+'.html' in s,slug
        print('PASS: V4 live assets, sitemap and',data['toolCount'],'catalog entries.')
    except Exception as e:print('FAIL:',e,file=sys.stderr);return 1
    return 0
if __name__=='__main__':raise SystemExit(main())
