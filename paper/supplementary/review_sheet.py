"""Generate an unfilled claim-level audit worksheet; summarize completed decisions separately."""
from pathlib import Path
import argparse,csv,json,collections
from analyze import check_manifest
DIRECT={'Standalone Agentic IDEs','Terminal & CLI Pair Programmers','1-Click Editor Extensions','Autonomous Software Engineers (SWE-bench)'}
CLAIMS=['local_provider_support','source_license','client_pricing','inference_pricing','telemetry_disclosure','account_requirement']
FIELDS=['name','url','category','claim','decision','observed_value','source_url','review_date','version_or_revision','notes']
def create(snapshot,out,all_entries=False):
    p=Path(snapshot);check_manifest(p);rows=json.loads((p/'tools.json').read_text())['tools'];out=Path(out)
    with out.open('x',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader()
        for t in sorted(rows,key=lambda x:(x['category'],x['name'],x['url'])):
            if all_entries or t['category'] in DIRECT:
                for claim in CLAIMS:w.writerow(dict(name=t['name'],url=t['url'],category=t['category'],claim=claim,decision='pending'))
def summary(p):
    from datetime import date
    counts=collections.defaultdict(collections.Counter);seen=set()
    with open(p,encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            ident=r['name'],r['url'],r['claim'];d=r['decision'].strip().lower()
            if ident in seen or r['claim'] not in CLAIMS or d not in {'pending','documented_yes','documented_no','unknown','not_applicable'}:raise ValueError('Invalid/duplicate audit record '+str(ident))
            seen.add(ident)
            if d!='pending':
                date.fromisoformat(r['review_date']);
                if not r['notes'].strip():raise ValueError('Review notes required')
                if d in {'documented_yes','documented_no'} and (not r['source_url'].startswith('https://') or not r['observed_value'].strip()):raise ValueError('Documented decisions need a source and value')
            counts[r['claim']][d]+=1
    return {k:dict(v) for k,v in counts.items()}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);sp=p.add_subparsers(dest='cmd',required=True);c=sp.add_parser('create');c.add_argument('--snapshot',required=True);c.add_argument('--out',required=True);c.add_argument('--all',action='store_true');s=sp.add_parser('summary');s.add_argument('csv');a=p.parse_args()
    if a.cmd=='create':create(a.snapshot,a.out,a.all)
    else:print(json.dumps(summary(a.csv),indent=2))
