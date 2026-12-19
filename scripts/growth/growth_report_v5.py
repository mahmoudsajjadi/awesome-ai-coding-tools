"""Read private V4 snapshots and estimate required traffic without inventing attribution."""
import argparse, datetime as dt, json, pathlib, math
ROOT=pathlib.Path(__file__).resolve().parents[2]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('snapshots',type=pathlib.Path);p.add_argument('--target',type=int,default=1000);p.add_argument('--months',type=int,default=6);a=p.parse_args()
    if a.months<=0 or a.target<0:p.error('Positive months and nonnegative target required')
    if a.snapshots.resolve().is_relative_to(ROOT):p.error('Keep traffic data outside repository')
    rows=sorted((json.loads(l) for l in a.snapshots.read_text(encoding='utf-8').splitlines() if l.strip()),key=lambda r:dt.datetime.fromisoformat(r['utc']))
    if not rows:p.error('No snapshots')
    first,last=rows[0],rows[-1];stars=last['stars'];days=(dt.datetime.fromisoformat(last['utc'])-dt.datetime.fromisoformat(first['utc'])).total_seconds()/86400
    print(f'Stars: {stars} | Net change: {stars-first["stars"]:+d} over {days:.1f} days')
    print('Latest rolling 14-day unique visitors:',last.get('views',{}).get('uniques','unavailable'))
    if days>=7:print(f'Observed net stars / 30 days (linearized, not forecast): {(stars-first["stars"])/days*30:.1f}')
    print('Required additional visitors under hypothetical conversion rates:')
    for rate in (.01,.02,.05,.1):
        total=math.ceil(max(0,a.target-stars)/rate);print(f'{rate:.0%}: {total:,} total; {math.ceil(total/a.months):,} monthly for {a.months} months')
    print('Top current referrers:')
    for r in last.get('referrers',[])[:10]:print(r.get('referrer'),r.get('uniques'))
    print('Do not sum overlapping 14-day windows or infer exact campaign-level star attribution.')
if __name__=='__main__':main()
