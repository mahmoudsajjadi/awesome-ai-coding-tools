"""Build static search pages and validate existing schema v2, without editing tools.json."""
import argparse, collections, datetime as dt, html, json, pathlib, re, sys
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).resolve().parents[2]
DOCS=ROOT/'docs'; OUT=DOCS/'growth'; BASE='https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/'

def safe_url(s):
    try:
        u=urlsplit(s); return u.scheme in ('http','https') and bool(u.hostname) and not u.username and not u.password
    except (TypeError, ValueError, AttributeError): return False

def validate(d):
    errors=[]; warnings=[]; tools=d.get('tools')
    if not isinstance(tools,list): return ['tools must be an array'],[]
    if d.get('toolCount')!=len(tools): errors.append('toolCount does not match actual array length')
    seen=set()
    for i,t in enumerate(tools):
        if not isinstance(t,dict): errors.append(f'Entry {i} not an object'); continue
        name=t.get('name'); label=str(name or i)
        for k in ['name','description','category','pricing','license','maintenance_status']:
            if not isinstance(t.get(k),str) or not t[k].strip(): errors.append(f'{label}: missing {k}')
        if isinstance(name,str):
            if name.casefold().strip() in seen: errors.append(f'{name}: duplicate name')
            seen.add(name.casefold().strip())
        for k in ['url','source']:
            if not safe_url(t.get(k)): errors.append(f'{label}: invalid {k}')
        if t.get('open_source') is not None and type(t['open_source']) is not bool: errors.append(f'{label}: open_source must be boolean or null')
        if t.get('last_verified') is None:
            warnings.append(f'{label}: verification date unknown'); continue
        try:
            date=dt.date.fromisoformat(t.get('last_verified','')); age=(dt.date.today()-date).days
            if age<0: errors.append(f'{label}: verification date in future')
            elif age>90: warnings.append(f'{label}: verification older than 90 days')
        except (ValueError,TypeError): errors.append(f'{label}: invalid verification date')
    return errors,warnings

def esc(x):return html.escape(str(x) if x is not None else "Unknown",quote=True)
def page(slug,title,intro,body):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | AI Coding Tools</title><meta name="description" content="{esc(intro)}"><link rel="canonical" href="{BASE}growth/{slug}.html"><link rel="stylesheet" href="style.css"></head><body><main class="wrap section"><p><a href="../">← AI Coding Tools</a></p><h1>{esc(title)}</h1><p>{esc(intro)}</p>{body}<p><a href="../#catalog">Interactive comparison</a> · <a href="../#calculator">Memory calculator</a> · <a href="https://github.com/mahmoudsajjadi/awesome-ai-coding-tools">Star or contribute on GitHub</a></p></main></body></html>\n'''

def listing(tools, scope="active"):
    blocks=[]
    for t in sorted(tools,key=lambda t:t['name'].casefold()):
        blocks.append(f'<tr><td><a href="{esc(t["url"])}">{esc(t["name"])}</a><small>{esc(t["description"])}</small></td><td>{esc(t["category"])}</td><td>{esc(t["pricing"])} / {esc(t["license"])}</td><td><a href="{esc(t["source"])}">Source</a><small>{esc(t["maintenance_status"])} · {esc(t["last_verified"])}</small></td></tr>')
    return f'<p>{len(tools)} {esc(scope)} entries. Alphabetical, not ranked.</p><div class="table-scroll"><table><thead><tr><th>Tool</th><th>Category</th><th>Pricing / license</th><th>Evidence</th></tr></thead><tbody>{"".join(blocks)}</tbody></table></div>'

def outputs(d):
    active=[t for t in d['tools'] if t['maintenance_status']=='active']; pages={}
    specs=[('free-tools','Free-labeled AI coding tools','Tools labeled free in the catalog. Model inference, hosting or subscriptions may still cost money.',lambda t:t['pricing']=='free'),('open-source','Open-source AI coding tools','Entries flagged open source in the catalog. Check individual licenses and model terms.',lambda t:t['open_source']),('terminal-agents','Terminal and CLI coding tools','Tools in the catalog terminal/CLI category. Some may also offer editor or desktop interfaces.',lambda t:'terminal & cli' in t['category'].casefold())]
    for slug,title,intro,pred in specs:pages[OUT/f'{slug}.html']=page(slug,title,intro,listing([t for t in active if pred(t)]))
    pages[OUT/'all-tools.html']=page('all-tools','AI coding tools catalog','Full source-linked catalog, including inactive and slow-maintenance entries. Recorded metadata is not independent verification.',listing(d['tools'],'catalog'))
    pages[OUT/'methodology.html']=page('methodology','Evidence and verification','What the catalog does and does not establish.','<section class="panel"><h2>Evidence policy</h2><p>Source links and recorded verification dates are catalog metadata, not proof of independent testing. Open-source clients may use paid remote models. A local model does not guarantee all telemetry is disabled. Benchmark results require exact agent, model, version, dataset and configuration. Submit corrections with primary sources.</p></section>')
    urls=[BASE]+[BASE+'growth/'+p.name for p in pages]+[BASE+'growth/stack.html',BASE+'growth/hardware-lab.html'];from v4_build import URLS as v4_urls, outputs as v4_outputs;urls+=v4_urls;pages.update(v4_outputs(d));from v5_build import URLS as v5_urls, outputs as v5_outputs;urls+=v5_urls;pages.update(v5_outputs());pages[DOCS/'growth-sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{esc(u)}</loc></url>\n' for u in urls)+'</urlset>\n'
    return pages

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args();d=json.loads((DOCS/'tools.json').read_text(encoding='utf-8'));errors,warnings=validate(d)
    for w in warnings:print('WARNING:',w)
    if errors:print('\n'.join('ERROR: '+e for e in errors),file=sys.stderr);return 1
    for path,content in outputs(d).items():
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8')!=content: errors.append(str(path.relative_to(ROOT)))
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding='utf-8')
    if errors:print('Regenerate stale files:',*errors,sep='\n');return 1
    print(f'Catalog validated: {len(d["tools"])} entries; {len(warnings)} warnings.');return 0
if __name__=='__main__':raise SystemExit(main())
