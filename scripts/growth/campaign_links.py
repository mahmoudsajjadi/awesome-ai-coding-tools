"""Generate campaign URLs for manual publication; does not post or track users."""
import argparse,csv,sys
from urllib.parse import urlencode
BASE='https://mahmoudsajjadi.github.io/awesome-ai-coding-tools/'
DEST={'memory':'growth/v4/memory-explorer.html','local':'growth/v4/local-coding.html','pulse':'growth/v4/catalog-pulse.html','stack':'growth/stack.html','cost':'#cost','catalog':'#catalog'}
def build(source,medium,campaign,destination):
    path,_,fragment=DEST[destination].partition('#');return BASE+path+'?'+urlencode(dict(utm_source=source,utm_medium=medium,utm_campaign=campaign))+('#'+fragment if fragment else '')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--campaign',default='v4_launch');a=p.parse_args();w=csv.writer(sys.stdout);w.writerow(['channel','asset','url']);
    for source,medium,dest in [('hackernews','community','memory'),('reddit','community','memory'),('devto','article','local'),('linkedin','social','cost'),('newsletter','referral','pulse'),('github','referral','stack')]:w.writerow([source,dest,build(source,medium,a.campaign,dest)])
if __name__=='__main__':main()
