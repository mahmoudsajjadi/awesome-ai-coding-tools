"""Check V2 deployment plus V3 assets, evidence and reviewed data."""
import json,sys
from smoke_live import fetch,main as v2_main
from v3_data import evidence_errors,benchmark_errors

def main():
    if v2_main():return 1
    try:
        home=fetch(''); assert 'growth/stack.html' in home and 'growth/hardware-lab.html' in home,'V3 navigation not deployed'
        assert 'stack-form' in fetch('growth/stack.html'),'Stack page missing'
        assert 'function findMatches(' in fetch('growth/stack.js'),'Stack runtime missing'
        assert 'lab-rows' in fetch('growth/hardware-lab.html'),'Lab page missing'
        assert 'benchmarks.json' in fetch('growth/lab.js'),'Lab runtime missing'
        catalog=json.loads(fetch('tools.json'))['tools']
        errors=evidence_errors(json.loads(fetch('growth/evidence.json')),catalog)+benchmark_errors(json.loads(fetch('growth/benchmarks.json')))
        assert not errors, '; '.join(errors)
        sitemap=fetch('growth-sitemap.xml');assert all(p in sitemap for p in ['growth/stack.html','growth/hardware-lab.html']),'V3 sitemap entries missing'
        print('PASS: V3 navigation, stack finder, lab assets, evidence and sitemap.');return 0
    except Exception as e:print('FAIL:',e,file=sys.stderr);return 1
if __name__=='__main__':raise SystemExit(main())
