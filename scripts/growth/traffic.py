"""Record a private local snapshot; requires gh auth and repository traffic access."""
import argparse,csv,datetime,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--output',required=True,help='CSV outside repo');p.add_argument('--repo',default='mahmoudsajjadi/awesome-ai-coding-tools');a=p.parse_args()
def get(path):return json.loads(subprocess.check_output(['gh','api',path],text=True))
r=get('repos/'+a.repo);v=get('repos/'+a.repo+'/traffic/views');c=get('repos/'+a.repo+'/traffic/clones');row={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stars':r['stargazers_count'],'forks':r['forks_count'],'views_14d':v['count'],'unique_visitors_14d':v['uniques'],'clones_14d':c['count'],'unique_cloners_14d':c['uniques']};out=pathlib.Path(a.output).expanduser();out.parent.mkdir(parents=True,exist_ok=True)
with out.open('a',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=row.keys());
    if f.tell()==0:w.writeheader()
    w.writerow(row)
print(row)
