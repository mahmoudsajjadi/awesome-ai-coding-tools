"""Read-only GitHub workflow status. Requires authenticated gh CLI for private traffic."""
import json, subprocess, sys
REPO='mahmoudsajjadi/awesome-ai-coding-tools'
def gh(*args):return json.loads(subprocess.check_output(['gh',*args],text=True))
def main():
    try:
        r=gh('api','repos/'+REPO);print('Repository:',r['full_name'],'Stars:',r['stargazers_count'],'Forks:',r['forks_count'])
        runs=gh('run','list','--repo',REPO,'--limit','40','--json','workflowName,headSha,status,conclusion,createdAt,url,headBranch')
        seen=set()
        for r in runs:
            key=(r['workflowName'],r['headBranch']=='main')
            if key in seen:continue
            seen.add(key);print(r['workflowName'],r['headBranch'],r['headSha'][:8],r['status'],r['conclusion'],r['createdAt'],r['url'],sep=' | ')
        print('Review failing runs with gh run view RUN_ID --repo '+REPO+' --log-failed. No permissions changed.');return 0
    except (OSError,subprocess.CalledProcessError,ValueError,KeyError) as e:print('GitHub CLI diagnostic failed:',e,file=sys.stderr);return 1
if __name__=='__main__':raise SystemExit(main())
