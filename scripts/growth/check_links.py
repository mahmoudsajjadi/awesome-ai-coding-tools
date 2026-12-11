"""Optional external link review, never auto-updates verification dates. Run locally on trusted catalog data."""
import argparse, concurrent.futures, json, pathlib, urllib.request, urllib.error, csv, sys
p=argparse.ArgumentParser();p.add_argument('--output',default='link-review.csv');p.add_argument('--limit',type=int,default=0);a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[2];d=json.loads((root/'docs/tools.json').read_text(encoding='utf-8'));urls=sorted({t[k] for t in d['tools'] for k in ('url','source')});urls=urls[:a.limit] if a.limit else urls
# Only use this on trusted links: redirects are followed by urllib; do not run on unreviewed PRs or privileged networks.
def check(url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'AI-Coding-Catalog-Link-Review/1.0'},method='HEAD')
        with urllib.request.urlopen(req,timeout=12) as r:return (url,r.status,r.geturl(),'reachable; not content verified')
    except urllib.error.HTTPError as e:return (url,e.code,'','manual review; may block HEAD or require authentication')
    except Exception as e:return (url,'','','manual review: '+type(e).__name__)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(check,urls))
with open(a.output,'w',newline='',encoding='utf-8') as f:w=csv.writer(f);w.writerow(['url','http_status','final_url','note']);w.writerows(rows)
print(f'{len(rows)} checked; review {a.output}. No catalog records modified.')
