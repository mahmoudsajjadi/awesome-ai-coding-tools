"""Read-only heuristic report for workflows that may update catalog data."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
for p in sorted((ROOT/'.github/workflows').glob('*')):
    if p.suffix not in ('.yml','.yaml'):continue
    text=p.read_text(encoding='utf-8')
    if any(term in text for term in ('verify_catalog.py','tools.json','catalog_metadata.json','refresh_catalog.py')):
        rebuild=any(term in text for term in ('growth/build.py','growth/refresh_catalog.py'))
        print(f'{p.name}: catalog-related; build command {"present" if rebuild else "NOT found"}. Inspect update order, write permissions and staged files.')
print('Heuristic only: this does not inspect called scripts or resolve YAML expressions.')
