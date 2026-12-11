#!/usr/bin/env python3
"""Create a private review report from completed GPU measurement runs."""
import argparse
import csv
import json
from pathlib import Path
from statistics import median

FIELDS=['gpu','driver','total_mib','model','quantization','runtime','runtime_version','configured_context_tokens','model_state','requested_interval_seconds','baseline_seconds']

def aggregate(records):
    groups={}; excluded=0
    for row in records:
        if row.get('status')!='complete' or row.get('returncode')!=0:
            excluded+=1; continue
        key=tuple(row[k] for k in FIELDS)
        groups.setdefault(key,[]).append(row)
    result=[]
    for key,rows in sorted(groups.items(),key=lambda kv: str(kv[0])):
        peaks=[r['workload_peak_sample_mib'] for r in rows]
        result.append(dict(zip(FIELDS,key)) | dict(runs=len(rows), median_peak_mib=median(peaks), min_peak_mib=min(peaks),max_peak_mib=max(peaks),median_delta_mib=median(r['delta_from_baseline_mib'] for r in rows),min_workload_samples=min(r['workload_samples'] for r in rows)))
    return result,excluded

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    paths=sorted(a.directory.rglob('result.json'))
    rows,excluded=aggregate([json.loads(p.read_text(encoding='utf-8')) for p in paths])
    with a.output.open('x',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS+['runs','median_peak_mib','min_peak_mib','max_peak_mib','median_delta_mib','min_workload_samples']);w.writeheader();w.writerows(rows)
    print(f'{len(paths)} records; {excluded} incomplete/failed excluded; {len(rows)} configuration groups. Review before publishing.')

if __name__=='__main__': main()
