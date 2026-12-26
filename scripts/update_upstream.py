"""Pin a different upstream commit: python3 scripts/update_upstream.py <full-commit-sha>

Rewrites upstream.lock.json, sources.lock.json and the published license, and lists
what changed. Read the changes on GitHub before building and publishing.
"""
from pathlib import Path,PurePosixPath
import datetime,hashlib,json,re,sys
from upstream import REPO,fetch,get
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2 or not re.fullmatch(r'[0-9a-f]{40}',sys.argv[1]): sys.exit(__doc__)
commit=sys.argv[1]
tree=json.loads(get(f'https://api.github.com/repos/{REPO}/git/trees/{commit}?recursive=1'))
if tree.get('truncated'): sys.exit('GitHub returned a partial file list.')
blobs=[t['path'] for t in tree['tree'] if t['type']=='blob' and t['mode']!='120000']
folders=sorted((PurePosixPath(p).parent for p in blobs if re.fullmatch(r'skills/(engineering|productivity)/[^/]+/SKILL\.md',p)),key=lambda f:(f.parts[1],f))
paths=[]
for folder in folders:
 paths+=[p.as_posix() for p in sorted(PurePosixPath(b) for b in blobs if b.startswith(folder.as_posix()+'/'))]
files=fetch(commit,paths+['LICENSE'])
license_text=files.pop('LICENSE')
lock={p:hashlib.sha256(files[p]).hexdigest() for p in paths}
old=json.loads((ROOT/'upstream.lock.json').read_text())
for p in sorted(old.keys()|lock.keys()):
 if old.get(p)!=lock.get(p): print('added  ' if p not in old else 'removed' if p not in lock else 'changed',p)
sources=json.loads((ROOT/'sources.lock.json').read_text())
entry=sources['mattpocock-skills']
previous=entry['commit']
if previous!=commit: entry.update(commit=commit,retrieved=datetime.date.today().isoformat())
(ROOT/'upstream.lock.json').write_text(json.dumps(lock,indent=2)+'\n')
(ROOT/'sources.lock.json').write_text(json.dumps(sources,indent=2)+'\n')
(ROOT/'docs/MATT-POCOCK-LICENSE.txt').write_bytes(license_text)
if previous!=commit: print(f'Review: https://github.com/{REPO}/compare/{previous}...{commit}')
print(f'Locked {len(lock)} files.')
