"""Validate evidence and reviewed benchmark records; never fetch contributed URLs."""
import argparse, datetime as dt, json, pathlib, math
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).resolve().parents[2]

def url_ok(s):
    try:
        u=urlsplit(s);return u.scheme=='https' and bool(u.hostname) and not u.username and not u.password
    except (TypeError,ValueError,AttributeError):return False

def date_ok(s):
    try:return dt.date.fromisoformat(s)<=dt.date.today()
    except (TypeError,ValueError):return False

def evidence_errors(data,catalog):
    errors=[];seen=set();keys={(t['name'],t['url']) for t in catalog}
    if data.get('schema_version')!=1 or not isinstance(data.get('tools'),list):return ['Invalid evidence schema']
    for e in data['tools']:
        if not isinstance(e,dict):errors.append('Evidence must be an object');continue
        name=e.get('name');key=(name,e.get('catalog_url'))
        if not all(isinstance(k,str) for k in key):errors.append('Missing evidence identity');continue
        if key in seen:errors.append(f'{name}: duplicate evidence')
        seen.add(key)
        if key not in keys:errors.append(f'{name}: identity not found in catalog; review exact URL')
        if e.get('interface') not in ('terminal','extension','ide') or type(e.get('local_models')) is not bool:errors.append(f'{name}: invalid interface or local flag')
        if not url_ok(e.get('source')) or not date_ok(e.get('reviewed_on')):errors.append(f'{name}: invalid source or review date')
        for k in ('note','provider'):
            if not isinstance(e.get(k),str) or not e[k].strip():errors.append(f'{name}: missing {k}')
    return errors

def benchmark_errors(data):
    errors=[];seen=set()
    if data.get('schema_version')!=1 or not isinstance(data.get('measurements'),list):return ['Invalid benchmark schema']
    for r in data['measurements']:
        if not isinstance(r,dict):errors.append('Benchmark must be an object');continue
        label=r.get('id','missing id')
        for k in ('id','gpu','driver','model','model_revision','quantization','runtime','runtime_version','workload','reviewed_by','model_state'):
            if not isinstance(r.get(k),str) or not r[k].strip():errors.append(f'{label}: missing {k}')
        if isinstance(label,str):
            if label in seen:errors.append(f'{label}: duplicate id')
            seen.add(label)
        if r.get('status')!='complete' or type(r.get('returncode')) is not int or r['returncode']!=0:errors.append(f'{label}: only successful completed runs may be published')
        if not date_ok(r.get('reviewed_on')) or not url_ok(r.get('evidence_url')):errors.append(f'{label}: review date and HTTPS reproduction evidence required')
        if r.get('model_state') not in ('cold','warm','unknown'):errors.append(f'{label}: invalid model state')
        for k in ('total_mib','configured_context_tokens','baseline_samples','workload_samples'):
            if type(r.get(k)) is not int or r[k]<=0:errors.append(f'{label}: {k} must be positive integer')
        nums=[r.get(k) for k in ('baseline_median_mib','workload_peak_sample_mib','total_mib')]
        if not all(type(v) in (int,float) and math.isfinite(v) for v in nums) or not (0<=nums[0]<=nums[2] and 0<=nums[1]<=nums[2]):errors.append(f'{label}: invalid memory measurements')
    return errors

def main():
    catalog=json.loads((ROOT/'docs/tools.json').read_text(encoding='utf-8'))['tools']
    data=json.loads((ROOT/'docs/growth/evidence.json').read_text(encoding='utf-8'))
    benchmarks=json.loads((ROOT/'docs/growth/benchmarks.json').read_text(encoding='utf-8'))
    errors=evidence_errors(data,catalog)+benchmark_errors(benchmarks)
    if errors:print('\n'.join(errors));return 1
    print(f'PASS: {len(data["tools"])} evidence records; {len(benchmarks["measurements"])} reviewed measurements.');return 0
if __name__=='__main__':raise SystemExit(main())
