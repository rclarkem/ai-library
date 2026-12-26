"""Rebuild the static catalog and skill downloads using only Python's standard library."""
from pathlib import Path
import hashlib,json,re,subprocess,zipfile
from upstream import fetch_locked,raw_base
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs'; OUT.mkdir(exist_ok=True)
(OUT/'downloads').mkdir(exist_ok=True)
items=[]
folders={}
sources=json.loads((ROOT/'sources.lock.json').read_text())['mattpocock-skills']
lock=json.loads((ROOT/'upstream.lock.json').read_text())
# Upstream text is used here to index the skills and is never written to the repository or docs/.
upstream=fetch_locked(sources['commit'],lock)
license_text=(OUT/'MATT-POCOCK-LICENSE.txt').read_text()
def write_zip(archive,entries):
 """Write one top-level folder per skill. Only Personal skills are zipped here; the app zips upstream ones."""
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for folder,name in entries:
   for p in sorted(folder.rglob('*')):
    if p.is_file(): z.write(p,Path(name)/p.relative_to(folder))
def frontmatter(text):
 parts=text.split('---',2)
 meta=parts[1] if len(parts)==3 else ''
 body=parts[2].strip() if len(parts)==3 else text.strip()
 def field(key):
  match=re.search(r'^'+key+r':\s*(.+)$',meta,re.M)
  return match.group(1).strip().strip('"\'') if match else ''
 return field,body
def read_skill(path):
 text=path.read_text(); field,body=frontmatter(text)
 name=field('name') or path.parent.name
 refs=[]
 for p in sorted(path.parent.rglob('*.md')):
  if p!=path: refs.append({'path':p.relative_to(path.parent).as_posix(),'text':p.read_text()})
 # Markdown references are shown and copied in the app. The agent export also needs everything else.
 extras=[{'path':p.relative_to(path.parent).as_posix(),'text':p.read_text()} for p in sorted(path.parent.rglob('*')) if p.is_file() and p.suffix!='.md']
 ident='personal-'+name
 archive=OUT/'downloads'/f'{ident}.zip'
 folders[ident]=(path.parent,name)
 write_zip(archive,[folders[ident]])
 return {'id':ident,'name':name,'description':field('description'),'kind':'Skill','source':'Personal','version':field('version') or '1.0.0','updated':field('updated') or '','models':field('models') or field('model') or '','text':body,'raw':text,'references':refs,'extras':extras,'download':'downloads/'+archive.name,'url':''}
def index_upstream(skill_path):
 """Keep only what the library needs to list a skill and to fetch and check its files."""
 field,body=frontmatter(upstream[skill_path])
 folder=skill_path.rsplit('/',1)[0]
 name=field('name') or folder.rsplit('/',1)[1]
 files=[{'path':p[len(folder)+1:],'sha256':digest} for p,digest in lock.items() if p.startswith(folder+'/')]
 scan[f'matt-{name}']=[body]+[upstream[p] for p in lock if p.startswith(folder+'/') and p.endswith('.md') and p!=skill_path]
 return {'id':'matt-'+name,'name':name,'description':field('description'),'kind':'Skill','source':'Matt Pocock','version':field('version') or '1.0.0','updated':field('updated') or '','models':field('models') or field('model') or '','remote':raw_base(sources['commit'])+folder+'/','files':files,'download':'','url':f'https://github.com/mattpocock/skills/tree/{sources["commit"]}/{folder}'}
scan={}
for p in sorted((ROOT/'skills').glob('*/SKILL.md')): items.append(read_skill(p))
for skill_path in lock:
 if skill_path.endswith('/SKILL.md') and skill_path.count('/')==3: items.append(index_upstream(skill_path))
# Skills depend on each other through an explicit "call the Skill tool" instruction
# (see .agents/invocation.md upstream). A bare /skill-name is only a
# label for a person to choose from, so it does not count.
skills={i['id']:i for i in items}
def find_calls(item):
 found=[]
 for text in scan.get(item['id']) or [item['text']]+[r['text'] for r in item['references']]:
  for line in text.splitlines():
   call=re.search(r'\bcall(?:s|ing)? the Skill tool\b(.*)',line,re.I)
   if not call: continue
   for name in re.findall(r'["`]([a-z0-9]+(?:-[a-z0-9]+)*)["`]',call[1]):
    matches=[i for i in skills.values() if i['name']==name]
    if not matches: print(f'Warning: {item["id"]} calls unknown skill "{name}"'); continue
    target=next((i for i in matches if i['source']==item['source']),matches[0])['id']
    if target!=item['id'] and target not in found: found.append(target)
 return found
for item in skills.values(): item['requires']=find_calls(item)
for item in skills.values():
 # Follow calls made by the called skills too. Appending while iterating is intentional.
 queue=list(item['requires'])
 for ident in queue:
  queue.extend(n for n in skills[ident]['requires'] if n!=item['id'] and n not in queue)
 item['dependencies']=queue
 item['bundle']=''
 # A bundle containing upstream skills is zipped by the app.
 if queue and all(n in folders for n in [item['id']]+queue):
  archive=OUT/'downloads'/f'{item["id"]}-with-dependencies.zip'
  write_zip(archive,[folders[n] for n in [item['id']]+queue])
  item['bundle']='downloads/'+archive.name
for p in sorted((ROOT/'prompts').glob('*.md')):
 raw=p.read_text().strip(); field,text=frontmatter(raw)
 items.append({'id':'prompt-'+p.stem,'name':field('name') or p.stem,'description':field('description') or text.splitlines()[0],'kind':'Prompt','source':field('source') or 'Personal','version':field('version') or '1.0.0','updated':field('updated') or '','models':field('models') or field('model') or '','text':text,'raw':raw,'references':[],'download':'','url':''})
# Plain-chat tags live outside the skill files so the upstream snapshot stays unmodified.
compatibility=json.loads((ROOT/'compatibility.json').read_text())
for item in items:
 tag=compatibility.get(item['id'],{})
 if tag and tag.get('chat') not in ('ready','limited','agent'): raise ValueError(f'Invalid chat tag for {item["id"]} in compatibility.json')
 if not tag: print(f'Warning: {item["id"]} has no chat tag in compatibility.json')
 item['chat']=tag.get('chat',''); item['chatNote']=tag.get('note','')
for ident in sorted(compatibility.keys()-{i['id'] for i in items}): print(f'Warning: compatibility.json lists unknown item "{ident}"')
# Categories also live outside the skill files. The first category listed for an item is its primary one.
categories=json.loads((ROOT/'categories.json').read_text())
category_ids=[c['id'] for c in categories['categories']]
if len(set(category_ids))!=len(category_ids): raise ValueError('Duplicate category ID in categories.json')
for item in items:
 tags=categories['items'].get(item['id'])
 if tags is None: print(f'Warning: {item["id"]} has no categories in categories.json'); tags=[]
 elif not tags: raise ValueError(f'Empty category list for {item["id"]} in categories.json')
 if len(set(tags))!=len(tags): raise ValueError(f'Duplicate category for {item["id"]} in categories.json')
 for tag in tags:
  if tag not in category_ids: raise ValueError(f'Unknown category "{tag}" for {item["id"]} in categories.json')
 item['categories']=tags
for ident in sorted(categories['items'].keys()-{i['id'] for i in items}): print(f'Warning: categories.json lists unknown item "{ident}"')
data={'categories':categories['categories'],'items':items,'license':license_text,'system':(ROOT/'adapters/base-system.txt').read_text(),'source':sources}
(OUT/'catalog.js').write_text('window.LIBRARY = '+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n')
(OUT/'.nojekyll').touch()
wanted={i[key] for i in items for key in ('download','bundle') if i.get(key)}
for p in (OUT/'downloads').glob('*.zip'):
 if 'downloads/'+p.name not in wanted: p.unlink()
print(f'Built {len(items)} entries, {len(folders)} skill ZIPs, and {sum(bool(i["bundle"]) for i in skills.values())} ZIPs with dependencies.')

# Give each asset an immutable URL. A cached pre-update script must never
# be reused with a new HTML layout that removed the script's controls.
assets=OUT/'assets'
assets.mkdir(exist_ok=True)
index=(OUT/'index.html').read_text()
built=set()
for name in ('styles.css','catalog.js','app.js'):
 content=(OUT/name).read_bytes()
 digest=hashlib.sha256(content).hexdigest()[:16]
 stem,extension=name.rsplit('.',1)
 url=f'assets/{stem}.{digest}.{extension}'
 (OUT/url).write_bytes(content)
 built.add(Path(url).name)
 pattern=r'((?:src|href)=")(?:(?:assets/)?'+re.escape(stem)+r'(?:\.[0-9a-f]+)?\.'+extension+r')(?:\?[^" ]*)?(")'
 index,count=re.subn(pattern,lambda m:m[1]+url+m[2],index)
 if count!=1: raise ValueError(f'Expected one asset reference for {name}; found {count}')
(OUT/'index.html').write_text(index)
print('Versioned CSS, catalog, and application assets by content hash.')

# Remove old copies, keeping this build's files and the ones the published page
# (origin/main) uses, so pages cached before an update keep working.
def published_assets():
 try: page=subprocess.run(['git','show','origin/main:docs/index.html'],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',check=True).stdout
 except (OSError,subprocess.CalledProcessError): return set()
 return set(re.findall(r'(?:src|href)="assets/([^"?]+)"',page))
published=published_assets()
if published:
 old=[p for p in assets.iterdir() if re.fullmatch(r'(?:styles|catalog|app)\.[0-9a-f]{16}\.(?:css|js)',p.name) and p.name not in built|published]
 for p in old: p.unlink()
 print(f'Removed {len(old)} old asset file(s).')
else: print('Could not read the published page from origin/main; kept all old asset files.')
