"""Rebuild the static catalog and skill downloads using only Python's standard library."""
from pathlib import Path
import json,re,zipfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs'; OUT.mkdir(exist_ok=True)
(OUT/'downloads').mkdir(exist_ok=True)
items=[]
def read_skill(path,source):
 text=path.read_text(); parts=text.split('---',2)
 meta=parts[1] if len(parts)==3 else ''; body=parts[2].strip() if len(parts)==3 else text
 def field(key):
  match=re.search(r'^'+key+r':\s*(.+)$',meta,re.M)
  return match.group(1).strip().strip('"\'') if match else ''
 name=field('name') or path.parent.name
 refs=[]
 for p in sorted(path.parent.rglob('*.md')):
  if p!=path: refs.append({'path':p.relative_to(path.parent).as_posix(),'text':p.read_text()})
 ident=('personal-' if source=='Personal' else 'matt-')+name
 archive=OUT/'downloads'/f'{ident}.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(path.parent.rglob('*')):
   if p.is_file(): z.write(p,Path(name)/p.relative_to(path.parent))
  if source!='Personal': z.write(ROOT/'vendor/mattpocock-skills/LICENSE',Path(name)/'LICENSE')
 return {'id':ident,'name':name,'description':field('description'),'kind':'Skill','source':source,'text':body,'raw':text,'references':refs,'download':'downloads/'+archive.name,'url':('https://github.com/mattpocock/skills/tree/'+json.loads((ROOT/'sources.lock.json').read_text())['mattpocock-skills']['commit']+'/'+path.parent.relative_to(ROOT/'vendor/mattpocock-skills').as_posix()) if source!='Personal' else ''}
for p in sorted((ROOT/'skills').glob('*/SKILL.md')): items.append(read_skill(p,'Personal'))
for category in ('engineering','productivity'):
 for p in sorted((ROOT/f'vendor/mattpocock-skills/skills/{category}').glob('*/SKILL.md')): items.append(read_skill(p,'Matt Pocock'))
for p in sorted((ROOT/'prompts').glob('*.md')):
 text=p.read_text().strip()
 items.append({'id':'prompt-'+p.stem,'name':p.stem,'description':text.splitlines()[0],'kind':'Prompt','source':'Personal','text':text,'raw':text,'references':[],'download':'','url':''})
data={'items':items,'system':(ROOT/'adapters/base-system.txt').read_text(),'source':json.loads((ROOT/'sources.lock.json').read_text())['mattpocock-skills']}
(OUT/'catalog.js').write_text('window.LIBRARY = '+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n')
(OUT/'.nojekyll').touch()
print(f'Built {len(items)} entries and {sum(i["kind"]=="Skill" for i in items)} skill ZIPs.')
