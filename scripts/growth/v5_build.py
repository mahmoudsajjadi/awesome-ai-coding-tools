"""Deterministic static planner and hardware guide. No network required."""
import argparse, html, json, math, pathlib, re, sys, urllib.parse, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[2]
OUT=ROOT/'docs/growth/v5'
BASE='https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/'
REPO='https://github.com/mahmoudsajjadi/awesome-ai-coding-tools'
URLS=[BASE+'growth/v5/'+x for x in ('index.html','hardware-guide.html')]
DEFAULT={'memory':16,'bits':4.5,'context':8192,'kv':2,'batch':1,'overhead':20}

def esc(x):return html.escape(str(x),quote=True)
def load_models():
    d=json.loads((OUT/'models.json').read_text(encoding='utf-8')); models=d['models']; seen=set()
    if d.get('schema_version')!=1 or not models:raise ValueError('Invalid model registry')
    for m in models:
        if not re.fullmatch(r'[a-z0-9-]+',m['id']) or m['id'] in seen:raise ValueError('Invalid/duplicate model ID')
        seen.add(m['id'])
        if not all(type(m[k]) in (int,float) and math.isfinite(m[k]) and m[k]>0 for k in ('params','layers','heads','dim','context_limit')):raise ValueError('Invalid architecture')
        if not all(type(m[k]) is int for k in ('layers','heads','dim','context_limit')):raise ValueError('Integer architecture required')
        for k in ('model_card','config'):
            u=urllib.parse.urlsplit(m[k]);
            if u.scheme!='https' or u.hostname!='huggingface.co' or u.username or u.password or not u.path.startswith(('/Qwen/', '/mistralai/')):raise ValueError('Unexpected evidence source')
        for k in ('name','license','reviewed_on'):
            if not isinstance(m[k],str) or not m[k].strip():raise ValueError('Missing metadata')
    return models

def estimate(m,x):
    if x['context']>m['context_limit']:return None
    w=m['params']*1e9*x['bits']/8/2**30
    k=2*m['layers']*m['heads']*m['dim']*x['kv']*x['context']*x['batch']/2**30
    return (w+k)*(1+x['overhead']/100)

def state(g,budget):
    if g is None:return 'Context outside preset'
    if g>budget:return 'Over budget'
    if g>budget*.85:return 'Tight headroom'
    return 'Fits on paper'

def detail(m,x):
    params={**x,**{k:m[k] for k in ('params','layers','heads','dim')}}
    return '../../?'+urllib.parse.urlencode(params)+'#calculator'

def page(slug,title,desc,body,script=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="growth-v5" content="1"><title>{esc(title)} | AI Coding Tools</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}growth/v5/{slug}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}growth/v5/{slug}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}growth/v5/social-card.png"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="planner.css">{script}</head><body><a class="skip" href="#main">Skip to content</a><header class="nav"><nav aria-label="Main navigation"><a class="brand" href="../../">AI Coding Tools</a><a href="index.html">Quick planner</a><a href="hardware-guide.html">Hardware guide</a><a href="../../#catalog">Catalog</a><a href="{REPO}">GitHub ↗</a></nav></header><main id="main"><p class="eyebrow">DEVELOPER FIELD GUIDE / V5</p><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p>{body}<footer><p>Useful? <a href="{REPO}">Star the source repository</a> to find it again, or <a href="{REPO}/issues/new/choose">submit a correction</a>.</p><p><a href="../../#calculator">Advanced GPU calculator</a> · <a href="../../#cost">Cost calculator</a> · <a href="../stack.html">Stack finder</a> · <a href="../hardware-lab.html">Hardware lab</a></p></footer></main></body></html>\n'''

def row(m,x):
    g=estimate(m,x); label=state(g,x['memory']); n='—' if g is None else f'{g:.2f} GiB'; rem='—' if g is None else f'{x["memory"]-g:.2f} GiB'
    a='' if g is None else f' · <a href="{esc(detail(m,x))}">Details</a>'
    return f'<tr><th scope="row">{esc(m["name"])}<small>{esc(m["license"])}</small></th><td>{n}</td><td>{rem}</td><td>{esc(label)}</td><td><a href="{esc(m["model_card"])}">Model card</a> · <a href="{esc(m["config"])}">Config</a>{a}</td></tr>'

def render_planner(models):
    # Data comes from the reviewed registry, not from a remote runtime service.
    raw=json.dumps(models,ensure_ascii=True,separators=(',',':')).replace('<','\\u003c')
    fields=[('memory','Available runtime memory (GiB)',1,1024,.5),('bits','Effective bits per weight',1,32,.1),('context','Context tokens',1,32768,1),('batch','Concurrent sequences',1,32,1),('overhead','Runtime allowance (%)',0,200,1)]
    inputs=''.join(f'<label>{label}<input name="{k}" type="number" min="{lo}" max="{hi}" step="{step}" value="{DEFAULT[k]}" required></label>' for k,label,lo,hi,step in fields)
    inputs+='<label>KV cache bytes per element<select name="kv"><option value="2">2 (FP16/BF16)</option><option value="1">1 (approximate 8-bit)</option></select></label>'
    body=f'''<section class="panel"><h2>1. Choose a memory budget</h2><p>Compare named model architectures without manually entering their transformer dimensions. Presets are a small, reviewed starting set, not a list of the best or newest models.</p><div class="presets" aria-label="Available memory shortcuts">{''.join(f'<button type="button" data-memory="{i}" disabled>{i} GiB</button>' for i in (8,12,16,24,32))}</div><form id="planner-form" class="fields">{inputs}</form><p class="note">Use memory actually available to the runtime. Effective bits is an estimate, not a named quantization guarantee.</p></section><section class="panel" id="results"><div class="result-head"><div><h2>2. Compare model fit</h2><p role="status" id="planner-status">Default scenario: 16 GiB, 8,192 tokens. Enable JavaScript to edit.</p></div><div class="actions"><button id="share" type="button" disabled>Copy scenario</button><button id="csv" type="button" disabled>Download CSV</button></div></div><div class="scroll" tabindex="0" role="region" aria-label="Model fit estimates"><table><thead><tr><th scope="col">Model / license</th><th scope="col">Estimate</th><th scope="col">Headroom</th><th scope="col">Fit</th><th scope="col">Evidence</th></tr></thead><tbody id="results-body">{''.join(row(m,DEFAULT) for m in models)}</tbody></table></div><p class="note">“Fits on paper” leaves at least 15% estimated headroom; “tight” is within budget with less headroom. Neither guarantees successful loading or acceptable speed. No offloading, multi-GPU or engine-specific allocation is modeled.</p></section><section class="panel"><h2>3. Take the next step</h2><div class="cards"><a href="hardware-guide.html"><strong>Hardware cheat sheet →</strong><span>Compare 8–32 GiB budgets without JavaScript.</span></a><a href="../stack.html"><strong>Choose your coding tool →</strong><span>Find a documented integration.</span></a><a href="../hardware-lab.html"><strong>Measure actual usage →</strong><span>Submit a reproducible result.</span></a></div></section><details class="panel"><summary>Calculation and evidence</summary><p>Weights = parameters × effective bits / 8. KV cache = 2 × layers × KV heads × head dimension × bytes per element × context × concurrent sequences. Total = (weights + KV cache) × (1 + allowance / 100), converted to GiB. Context is capped at 32,768 for these presets; some models advertise longer contexts with additional configuration, not assumed here.</p><p>Architecture and license labels come from linked publisher model cards and configs reviewed December 14, 2026. Parameter counts are rounded as published. Runtime overhead is user supplied; quantization format, mixed precision, prefill buffers, driver reservations and cache management can materially change memory. These are not measured results. Read model terms before use.</p><a href="models.json" download>Download the reviewed architecture registry</a></details><script id="model-data" type="application/json">{raw}</script>'''
    return page('index.html','Which coding model fits my GPU?','Choose a memory budget and context length. Compare named model estimates in seconds, with official architecture sources.',body,'<script defer src="planner.js"></script>')

def render_guide(models):
    x={**DEFAULT}; budgets=(8,12,16,24,32); rows=[]
    for m in models:
        g=estimate(m,x); cells=''.join(f'<td>{esc(state(g,b))}</td>' for b in budgets)
        rows.append(f'<tr><th scope="row"><a href="{esc(m["model_card"])}">{esc(m["name"])}</a></th><td>{g:.2f} GiB</td>{cells}</tr>')
    body=f'''<section class="panel"><h2>8–32 GiB memory fit table</h2><p>Fixed scenario: 4.5 effective bits/weight, 8,192 total context tokens, one sequence, two bytes per KV element, 20% runtime allowance. These are estimates for dense model weights and KV cache, not benchmark measurements.</p><div class="scroll" tabindex="0" role="region" aria-label="Hardware budget table"><table><thead><tr><th scope="col">Model</th><th scope="col">Estimate</th>{''.join(f'<th scope="col">{b} GiB</th>' for b in budgets)}</tr></thead><tbody>{''.join(rows)}</tbody></table></div><p>Change assumptions in the <a href="index.html">interactive planner</a>. “Tight headroom” means less than 15% of the available memory remains in the estimate. Real runtime allocation may exceed this.</p></section><section class="panel"><h2>Why a larger context may not fit</h2><p>Model weights are mostly fixed for a chosen quantization. KV cache grows with context and concurrent sequences. Comparing only parameter count can miss this overhead.</p><p>Start at a modest context length; measure real peak GPU usage, including idle baseline and runtime configuration, before scaling up. See the <a href="../hardware-lab.html">hardware lab</a> for contribution instructions.</p><h2>Sources and scope</h2><ul>{''.join(f'<li>{esc(m["name"])}: <a href="{esc(m["model_card"])}">model card</a> · <a href="{esc(m["config"])}">architecture config</a> · {esc(m["license"])}</li>' for m in models)}</ul><p>Reviewed December 14, 2026. This selected model family is an illustrative starting point, not a performance ranking or hardware purchasing recommendation.</p></section>'''
    return page('hardware-guide.html','Local coding models on 8, 12, 16, 24 and 32 GiB','A transparent memory-budget comparison with named model architecture sources and reproducible assumptions.',body)

def outputs():
    m=load_models();return {OUT/'index.html':render_planner(m),OUT/'hardware-guide.html':render_guide(m)}

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();bad=[]
    for f,s in outputs().items():
        b=s.encode('utf-8')
        if a.check:
            if not f.exists() or f.read_text(encoding='utf-8')!=s:bad.append(str(f))
        else:f.write_bytes(b)
    if bad:print('Stale V5 output:',*bad,sep='\n');return 1
    print('V5 planner and hardware guide generated/verified.');return 0
if __name__=='__main__':raise SystemExit(main())
