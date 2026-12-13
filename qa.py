"""Static acceptance checks for every generated page. Run after npm run build."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, re
ROOT=Path(__file__).resolve().parent
DIST=ROOT/'dist'
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__();self.path=path;self.ids=set();self.refs=[];self.meta={};self.h1=0;self.alt=[];self.feed(path.read_text(encoding='utf-8-sig'))
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   assert a['id'] not in self.ids,(self.path,'duplicate ID',a['id'])
   self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='meta':self.meta[a.get('name',a.get('property',''))]=a.get('content','')
  for k in ('src','href'):
   if k in a:self.refs.append(a[k])
  if 'srcset' in a:
   self.refs.extend(x.strip().split(' ')[0] for x in a['srcset'].split(','))
  if tag=='img':
   assert a.get('alt'),(self.path,'missing alt')
   assert a.get('width') and a.get('height'),(self.path,'missing dimensions')
   self.alt.append(a['alt'])
pages={p.name:Page(p) for p in DIST.glob('*.html')}
checked=0;external=set()
for name,p in pages.items():
 assert p.h1==1,(name,'H1 count',p.h1)
 for m in ['viewport','description','og:title','og:description','og:url','og:image']:
  assert p.meta.get(m),(name,'missing metadata',m)
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:
   assert u.scheme in ('http','https','mailto'),ref
   external.add(ref);continue
  target=(p.path.parent/unquote(u.path)).resolve() if u.path else p.path
  assert target.is_relative_to(DIST.resolve()),(name,'escaping site',ref)
  if target.is_dir():target=target/'index.html'
  assert target.exists(),(name,'broken link',ref)
  if u.fragment and target.suffix=='.html':
   assert unquote(u.fragment) in pages[target.name].ids,(name,'broken fragment',ref)
  checked+=1
 css=(DIST/'assets/style.css').read_text(encoding='utf-8-sig')
 for asset in re.findall(r'url\([\'\"]?([^\)\'\"]+)',css):assert (DIST/'assets'/asset).exists(),asset
assert len(pages)==19
assert 'prefers-reduced-motion' in css
assert (DIST/'sitemap.xml').read_text().count('<loc>')==18
assert all((DIST/(x['id']+'.html')).exists() for x in json.loads((ROOT/'data/projects.json').read_text(encoding='utf-8-sig')))
report={'pages':len(pages),'local_references_checked':checked,'broken_local_links':0,'missing_images':0,'missing_metadata':0,'sitemap_urls':18,'external_destinations':sorted(external),'external_status':'Not asserted: platform availability and certificate verification are separate from local link integrity.'}
(ROOT/'test-results').mkdir(exist_ok=True)
(ROOT/'test-results/static.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='external_destinations'},ensure_ascii=False,indent=2))
