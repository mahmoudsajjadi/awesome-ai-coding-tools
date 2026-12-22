"""Freeze all research inputs from a single committed Git revision, not working-tree files."""
from pathlib import Path
import argparse, hashlib, json, subprocess, datetime, tempfile
FILES={'tools.json':'docs/tools.json','evidence.json':'docs/growth/evidence.json','models.json':'docs/growth/v5/models.json','benchmarks.json':'docs/growth/benchmarks.json','LICENSE.txt':'LICENSE'}
def freeze(repo,ref,out):
    out=Path(out).resolve()
    if out.exists():raise ValueError('Snapshot already exists; choose a new output path')
    def git(*args):return subprocess.check_output(['git','-C',str(repo),*args])
    commit=git('rev-parse','--verify',ref+'^{commit}').decode().strip()
    blobs={n:git('show',f'{commit}:{p}') for n,p in FILES.items()}
    for n,b in blobs.items():
        if n.endswith('.json'):json.loads(b)
    m={'commit':commit,'source':'https://github.com/mahmoudsajjadi/awesome-ai-coding-tools','frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':{n:{'path':FILES[n],'sha256':hashlib.sha256(b).hexdigest()} for n,b in blobs.items()}}
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as d:
        stage=Path(d)/'snapshot';stage.mkdir()
        for n,b in blobs.items():(stage/n).write_bytes(b)
        (stage/'manifest.json').write_text(json.dumps(m,indent=2)+'\n');stage.rename(out)
    return m
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',default='.');p.add_argument('--ref',default='HEAD');p.add_argument('--out',required=True);a=p.parse_args();print(json.dumps(freeze(a.repo,a.ref,a.out),indent=2))
