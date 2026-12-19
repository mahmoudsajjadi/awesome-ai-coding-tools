"""Capture private GitHub traffic snapshots using an authenticated gh CLI. No uploads."""
import argparse,datetime as dt,json,pathlib,subprocess,sys
REPO='mahmoudsajjadi/awesome-ai-coding-tools'
ROOT=pathlib.Path(__file__).resolve().parents[2]
def api(path):return json.loads(subprocess.check_output(['gh','api',path],text=True))
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=pathlib.Path,required=True,help='JSONL file outside repository');p.add_argument('--report',action='store_true');a=p.parse_args();dest=a.output.resolve()
    if dest.is_relative_to(ROOT.resolve()):p.error('Choose a path outside repository (private traffic).')
    if a.report:
        rows=[json.loads(l) for l in dest.read_text(encoding='utf-8').splitlines() if l.strip()];rows.sort(key=lambda r:r['utc']);
        if not rows:print('No snapshots.');return
        last=rows[-1];first=rows[0];print('Latest:',last['utc'],'Stars:',last['stars'],'Net since baseline:',last['stars']-first['stars']);print('Unique GitHub visitors (rolling 14 days):',last['views']['uniques']);print('Top referrers:',[(r['referrer'],r['uniques']) for r in last['referrers']]);print('Top paths:',[(r['path'],r['uniques']) for r in last['paths']]);print('Do not sum rolling 14-day windows or infer exact star attribution.');return
    r=api(f'repos/{REPO}');prefix=f'repos/{REPO}/traffic/';data={'utc':dt.datetime.now(dt.timezone.utc).isoformat(),'stars':r['stargazers_count'],'forks':r['forks_count'],'views':api(prefix+'views'),'clones':api(prefix+'clones'),'referrers':api(prefix+'popular/referrers'),'paths':api(prefix+'popular/paths')};dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('a',encoding='utf-8') as f:f.write(json.dumps(data)+'\n')
    print('Private snapshot recorded:',dest)
if __name__=='__main__':main()
