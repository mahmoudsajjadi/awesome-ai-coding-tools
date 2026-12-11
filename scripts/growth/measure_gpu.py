#!/usr/bin/env python3
"""Collect whole-GPU NVIDIA memory samples around a user-supplied workload."""
import argparse
import csv
import json
import math
from pathlib import Path
import statistics
import subprocess
import time
from datetime import datetime, timezone


def query_gpu(index):
    command = ['nvidia-smi', '-i', str(index), '--query-gpu=uuid,name,driver_version,memory.used,memory.total', '--format=csv,noheader,nounits']
    rows = list(csv.reader(subprocess.check_output(command, text=True, timeout=10).splitlines(), skipinitialspace=True))
    if len(rows) != 1 or len(rows[0]) != 5:
        raise ValueError('Expected one GPU with five fields')
    uuid, name, driver, used, total = (s.strip() for s in rows[0])
    used, total = int(used), int(total)
    if not 0 <= used <= total or total <= 0:
        raise ValueError('Invalid memory values')
    return dict(uuid=uuid, name=name, driver=driver, used_mib=used, total_mib=total)


def summarize(baseline, workload):
    if not baseline or not workload:
        raise ValueError('Both baseline and workload samples are required')
    idle = statistics.median(baseline)
    peak = max(workload)
    return dict(baseline_median_mib=idle, workload_peak_sample_mib=peak,
                delta_from_baseline_mib=peak-idle,
                baseline_samples=len(baseline), workload_samples=len(workload))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gpu', required=True, help='GPU index or UUID for nvidia-smi')
    p.add_argument('--model', required=True, help='Exact model identifier')
    p.add_argument('--quantization', required=True)
    p.add_argument('--runtime', required=True)
    p.add_argument('--runtime-version', required=True)
    p.add_argument('--context', type=int, required=True, help='Configured context limit, not observed tokens')
    p.add_argument('--state', choices=['cold','warm','unknown'], default='unknown')
    p.add_argument('--interval', type=float, default=.5)
    p.add_argument('--baseline-seconds', type=float, default=5)
    p.add_argument('--timeout', type=float, default=600)
    p.add_argument('--output', type=Path, required=True, help='New output directory')
    p.add_argument('command', nargs=argparse.REMAINDER, help='-- followed by workload command and arguments')
    a = p.parse_args()
    cmd = a.command[1:] if a.command[:1] == ['--'] else a.command
    if not cmd or a.context <= 0 or not all(math.isfinite(v) and v>0 for v in [a.interval,a.baseline_seconds,a.timeout]) or a.interval < .2 or a.baseline_seconds < a.interval:
        p.error('Provide a command, positive context, interval >= 0.2s, baseline >= interval, and positive timeout')
    gpu = query_gpu(a.gpu)
    a.output.mkdir(parents=True, exist_ok=False)
    baseline, workload = [], []
    start = time.monotonic()
    meta = dict(schema_version=1, started_utc=datetime.now(timezone.utc).isoformat(),
                gpu=gpu['name'], driver=gpu['driver'], total_mib=gpu['total_mib'],
                model=a.model, quantization=a.quantization, runtime=a.runtime,
                runtime_version=a.runtime_version, configured_context_tokens=a.context,
                model_state=a.state, requested_interval_seconds=a.interval,
                baseline_seconds=a.baseline_seconds, status='incomplete',
                measurement_scope='whole GPU, sampled memory; not process allocation')
    proc = None
    error = None
    with (a.output/'samples.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['elapsed_seconds','phase','used_mib'])
        def sample(phase):
            current=query_gpu(a.gpu)
            if current['uuid'] != gpu['uuid'] or current['total_mib'] != gpu['total_mib']:
                raise ValueError('GPU identity or total memory changed')
            used=current['used_mib']; elapsed=time.monotonic()-start
            w.writerow([round(elapsed,4),phase,used]); f.flush()
            (baseline if phase=='baseline' else workload).append(used)
        try:
            stop=time.monotonic()+a.baseline_seconds
            while time.monotonic()<stop:
                sample('baseline'); time.sleep(a.interval)
            proc=subprocess.Popen(cmd, shell=False)
            deadline=time.monotonic()+a.timeout
            while proc.poll() is None:
                if time.monotonic()>=deadline:
                    raise TimeoutError('Workload exceeded timeout')
                sample('workload'); time.sleep(a.interval)
            meta['returncode']=proc.returncode
            meta.update(summarize(baseline,workload))
            meta['status']='complete' if proc.returncode==0 else 'failed'
        except (Exception, KeyboardInterrupt) as e:
            error=type(e).__name__  # avoid writing private command/path details
            meta['status']='incomplete'
            if baseline and workload:
                meta.update(summarize(baseline,workload))
        finally:
            if proc is not None and proc.poll() is None:
                proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired: proc.kill(); proc.wait()
            meta['finished_utc']=datetime.now(timezone.utc).isoformat()
            if error: meta['error_type']=error
            (a.output/'result.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
    print(f"{meta['status']}: {a.output / 'result.json'}")
    return 0 if meta['status']=='complete' else 1

if __name__=='__main__':
    raise SystemExit(main())
