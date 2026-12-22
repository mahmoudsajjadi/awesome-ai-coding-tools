"""Reproduce figures and manuscript results; never infer missing metadata."""
from pathlib import Path
import argparse, collections, csv, hashlib, json, math, re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
BUDGETS=[8,12,16,24,32]; CONTEXTS=[2048,4096,8192,16384,32768]; BITS=[4.5,8,16]
FIELDS=['open_source','license','pricing','maintenance_status','metadata_origin','artifact_kind','client_pricing','inference_pricing','model_license']
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def label(v):
    if v is None or str(v).strip().lower() in ('','unknown','null','none','n/a'):return 'Unknown'
    return str(v).strip()
def key(t):return t['name'],t['url']
def ek(e):return e['name'],e['catalog_url']
def summarize(d,e,b):
    rows=d['tools'];n=len(rows);ids={key(t) for t in rows};ei={ek(x) for x in e}
    if not n or d['toolCount']!=n or len(ids)!=n or len(ei)!=len(e):raise ValueError('Count mismatch or duplicate exact identity')
    if any(not t['url'].startswith('https://') or not t['name'].strip() or not t['category'].strip() for t in rows):raise ValueError('Invalid catalog record')
    direct={key(t) for t in rows if t['category'] in ['Standalone Agentic IDEs','Terminal & CLI Pair Programmers','1-Click Editor Extensions','Autonomous Software Engineers (SWE-bench)']}
    local={ek(x) for x in e if x['local_models'] is True}&ids
    return {'date':d.get('lastUpdated','Unknown'),'catalog_count':n,'categories':dict(collections.Counter(t['category'] for t in rows)),'missing_verification_dates':sum(label(t.get('last_verified'))=='Unknown' for t in rows),'evidence_count':len(e),'matched_evidence_count':len(ei&ids),'documented_local_count':len(local),'direct_interface_count':len(direct),'direct_interface_local_count':len(direct&local),'measurement_count':len(b),'label_distributions':{f:dict(collections.Counter(label(t.get(f)) for t in rows)) for f in FIELDS}}
def check_manifest(p):
    m=load(p/'manifest.json');required={'tools.json','evidence.json','models.json','benchmarks.json','LICENSE.txt'}
    if set(m['files'])!=required or not re.fullmatch('[0-9a-f]{40,64}',m['commit']):raise ValueError('Invalid manifest')
    for n,v in m['files'].items():
        if hashlib.sha256((p/n).read_bytes()).hexdigest()!=v['sha256']:raise ValueError('Hash mismatch: '+n)
    return m

def memory(m,c=8192,b=4.5,kv=2,seq=1,o=.2):
    if any(not math.isfinite(float(m[k])) or m[k]<=0 for k in ('params','layers','heads','dim')) or not 0<c<=m['context_limit'] or any(not math.isfinite(float(v)) or v<=0 for v in (b,kv,seq)) or not math.isfinite(o) or o<0:raise ValueError('Invalid memory scenario')
    w=m['params']*1e9*b/8/2**30;k=2*m['layers']*m['heads']*m['dim']*c*kv*seq/2**30
    return w,k,(w+k)*(1+o)
def cost(x):return {'input_million':x,'output_million':x*.2,'api_usd':6*x,'subscription_usd':20,'local_usd':.2*80*.15+1000/36}
def csvout(p,rows):
    if not rows:return
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def tex(v):
    chars={'&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','\\':r'\textbackslash{}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(chars.get(x,x) for x in str(v))
def save(fig,out,n):
    fig.tight_layout();fig.savefig(out/(n+'.pdf'),bbox_inches='tight');fig.savefig(out/(n+'.png'),dpi=300,bbox_inches='tight');plt.close(fig)
def plots(out,s,models,sc,costs):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    fig,ax=plt.subplots(figsize=(8,4));pairs=sorted(s['categories'].items(),key=lambda a:a[1]);bars=ax.barh([a[0] for a in pairs],[a[1] for a in pairs]);ax.bar_label(bars,padding=3);ax.set_xlim(0,max(a[1] for a in pairs)*1.2);ax.set_xlabel('Catalog entries');save(fig,out,'fig1_categories')
    fig,ax=plt.subplots(figsize=(7,2.1));n=s['catalog_count'];bars=ax.barh(['Compatibility registry records','Entries with review dates'],[s['evidence_count'],n-s['missing_verification_dates']]);ax.bar_label(bars,padding=4);ax.set_xlim(0,max(n,s['evidence_count'])*1.1);ax.set_xlabel('Count (different denominators; not prevalence)');save(fig,out,'fig2_evidence')
    fig,ax=plt.subplots(figsize=(7,4));
    for m in models:
        r=[x for x in sc if x['model']==m['name'] and x['effective_bits']==4.5];ax.plot([x['context']/1024 for x in r],[x['estimated_gib'] for x in r],marker='o',label=m['name'].replace('Qwen2.5-Coder-',''))
    for b in [8,16,24,32]:ax.axhline(b,color='gray',ls=':',lw=.7)
    ax.set_xscale('log',base=2);ax.set_xticks([2,4,8,16,32],['2K','4K','8K','16K','32K']);ax.set_xlabel('Configured context (tokens)');ax.set_ylabel('Estimated memory (GiB)');ax.legend(frameon=False,ncol=2);save(fig,out,'fig3_memory')
    fig,ax=plt.subplots(figsize=(7,3.5));
    for k,l,ls in [('api_usd','API scenario','-'),('subscription_usd','Subscription scenario','--'),('local_usd','Local allocation scenario',':')]:ax.plot([x['input_million'] for x in costs],[x[k] for x in costs],label=l,ls=ls)
    ax.set_xlabel('Input tokens (millions/month)');ax.set_ylabel('Scenario cost (USD/month)');ax.legend(frameon=False);save(fig,out,'fig4_cost')
    if 'label_distributions' in s:
        fig,axs=plt.subplots(1,2,figsize=(7,3.5))
        for ax,k in zip(axs,['open_source','pricing']):
            d=s['label_distributions'][k];bars=ax.barh(list(d),list(d.values()));ax.bar_label(bars,padding=3);ax.set_xlim(0,max(d.values())*1.3);ax.set_title(k.replace('_',' ')+' label');ax.set_xlabel('Entries')
        save(fig,out,'fig5_labels')
def write_tex(out,s,models,preview):
    n=s['catalog_count'];nums={'CatalogN':n,'CategoryN':len(s['categories']),'EvidenceN':s['evidence_count'],'MissingDates':s['missing_verification_dates'],'ModelN':len(models),'MeasurementN':s['measurement_count'],'SnapshotDate':s['date'],'SnapshotCommit':s.get('commit','Not frozen: public aggregate preview'),'DataMode':'Public aggregate preview; row-level freeze pending' if preview else 'Commit-pinned catalog analysis','ScenarioN':s['scenario_count']}
    (out/'numbers.tex').write_text('\n'.join(r'\newcommand{\%s}{%s}'%(k,tex(v)) for k,v in nums.items())+'\n'+r'\newif\ifpreviewdata'+'\n'+(r'\previewdatatrue' if preview else r'\previewdatafalse')+'\n')
    (out/'categories.tex').write_text(r'\newcommand{\CategoryRows}{'+'\n'.join(f'{tex(k)} & {v} & {100*v/n:.1f} '+r'\% \\' for k,v in sorted(s['categories'].items(),key=lambda x:-x[1]))+'}\n')
    rr=[]
    for m in models:
        w,k,v=memory(m);fit=', '.join(str(b) for b in BUDGETS if v<=b) or 'None';rr.append(f'{tex(m["name"].replace("Qwen2.5-Coder-","").replace("-Instruct",""))} & {m["params"]:g} & {m["layers"]} & {m["heads"]} & {w:.2f} & {k:.2f} & {v:.2f} & {fit} '+r'\\')
    (out/'models.tex').write_text(r'\newcommand{\ModelRows}{'+'\n'.join(rr)+'}\n')
    if preview:extra='The row-level JSON was not transferred into the analysis environment. Pricing, licensing and exact identity-join statistics are therefore withheld until the supplied freeze and analysis scripts are run on the author\'s checkout. The older raw endpoint was not combined with the newer summary.'
    else:
        extra=f'Exact name--URL matching links {s["matched_evidence_count"]} registry records to catalog entries; {s["documented_local_count"]} entries have documented local-provider support in the registry. Of {s["direct_interface_count"]} entries in the four direct-interface categories, {s["direct_interface_local_count"]} match such records. These are evidence coverage counts, not prevalence estimates. The remaining registry entries are unmatched or have no affirmative local-provider label.\n\n'
        extra+=r'\begin{table}[htbp]\centering\caption{Recorded metadata labels (not independently verified).}\begin{tabular}{llr}\toprule Field & Label & Count\\\midrule'+'\n'
        for f in ['open_source','pricing','maintenance_status','client_pricing','inference_pricing']:
            for k,v in sorted(s['label_distributions'][f].items()):extra+=f'{tex(f)} & {tex(k)} & {v} '+r'\\'+'\n'
        extra+=r'\bottomrule\end{tabular}\end{table}\begin{figure}[htbp]\centering\includegraphics[width=.95\linewidth]{generated/fig5_labels.pdf}\caption{Recorded labels; unknown remains distinct.}\end{figure}'
    (out/'row_results.tex').write_text(extra+'\n')
def analyze(p,out,preview=False):
    p=Path(p);out=Path(out);out.mkdir(parents=True,exist_ok=True);e=load(p/'evidence.json')['tools'];m=load(p/'models.json')['models'];b=load(p/'benchmarks.json')['measurements']
    if not m or len({x['id'] for x in m})!=len(m):raise ValueError('Missing or duplicate model records')
    if preview:
        s=load(p/'aggregate.json');assert sum(s['categories'].values())==s['catalog_count'] and len(e)==s['evidence_count'] and len(b)==s['measurement_count'];s['mode']='public aggregate preview'
    else:
        manifest=check_manifest(p);d=load(p/'tools.json');s=summarize(d,e,b);s.update(commit=manifest['commit'],mode='commit-pinned row-level analysis');ei={ek(x):x for x in e}
        cols=['name','url','category']+FIELDS+['last_verified','source'];csvout(out/'catalog_analysis.csv',[{**{k:label(t.get(k)) for k in cols},'local_evidence':label(ei.get(key(t),{}).get('local_models')),'evidence_url':ei.get(key(t),{}).get('source','')} for t in d['tools']]);
        for f,v in s['label_distributions'].items():csvout(out/f'labels_{f}.csv',[{'label':k,'count':c} for k,c in sorted(v.items())])
    sc=[{'model':x['name'],'context':c,'effective_bits':bt,'kv_bytes':2,'sequences':1,'overhead_fraction':.2,'weights_gib':w,'kv_gib':k,'estimated_gib':v,**{f'fits_{bb}gib':int(v<=bb) for bb in BUDGETS}} for x in m for c in CONTEXTS if c<=x['context_limit'] for bt in BITS for w,k,v in [memory(x,c,bt)]];cs=[cost(i/2) for i in range(41)];s['scenario_count']=len(sc);s['default_memory']={x['name']:memory(x)[2] for x in m};s['model_count']=len(m)
    csvout(out/'category_counts.csv',[{'category':k,'count':v,'percent':100*v/s['catalog_count']} for k,v in s['categories'].items()]);csvout(out/'memory_scenarios.csv',sc);csvout(out/'cost_scenarios.csv',cs);csvout(out/'compatibility_registry.csv',e);(out/'summary.json').write_text(json.dumps(s,indent=2)+'\n');plots(out,s,m,sc,cs);write_tex(out,s,m,preview);return s
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--snapshot',type=Path);g.add_argument('--preview',action='store_true');p.add_argument('--out',type=Path,default=HERE/'generated');a=p.parse_args();print(json.dumps(analyze(HERE/'preview' if a.preview else a.snapshot,a.out,a.preview),indent=2))
