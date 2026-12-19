"""Regenerate catalog and static pages together from the local reviewed README."""
import pathlib,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
def main():
    for script,args in [('scripts/verify_catalog.py',[]),('scripts/growth/build.py',[]),('scripts/growth/v3_data.py',[]),('scripts/growth/build.py',['--check'])]:
        subprocess.run([sys.executable,script,*args],cwd=ROOT,check=True)
    print('Catalog and generated pages synchronized. Review changes before committing.')
if __name__=='__main__':main()
