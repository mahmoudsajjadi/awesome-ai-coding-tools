"""Read-only report of entries not explicitly covered by upstream metadata. No network calls."""
import argparse, ast, csv, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]

def metadata_names(path):
    tree=ast.parse(path.read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TOOL_METADATA' for t in node.targets):
            return set(ast.literal_eval(node.value))
    raise ValueError('TOOL_METADATA literal not found; inspect generator manually')

def report(tools, names):
    rows=[]
    for t in tools:
        name=t['name']; reasons=[]
        if name not in names:
            reasons.append('No exact TOOL_METADATA key; review defaults or fuzzy match')
        if t['license'].strip().lower() in {'unknown','unspecified','n/a'}:
            reasons.append('License unknown')
        if 'open-weight' in t['category'].lower():
            reasons.append('Review model license separately from source availability')
        if reasons: rows.append({'name':name,'pricing':t['pricing'],'license':t['license'],'status':t['maintenance_status'],'last_verified':t['last_verified'],'source':t['source'],'review':'; '.join(reasons)})
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=pathlib.Path);a=p.parse_args()
    tools=json.loads((ROOT/'docs/tools.json').read_text(encoding='utf-8'))['tools']
    rows=report(tools,metadata_names(ROOT/'scripts/verify_catalog.py'))
    f=a.output.open('w',newline='',encoding='utf-8') if a.output else sys.stdout
    try:
        writer=csv.DictWriter(f,fieldnames=['name','pricing','license','status','last_verified','source','review']);writer.writeheader()
        # Protect spreadsheet programs from formula-like text in contributed metadata.
        for row in rows: writer.writerow({k:"'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v for k,v in row.items()})
    finally:
        if a.output:f.close()
    print(f'{len(rows)} of {len(tools)} entries flagged for human review.',file=sys.stderr)
if __name__=='__main__':main()
