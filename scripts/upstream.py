"""Read the pinned upstream skills from GitHub into memory. Nothing is saved to disk."""
from concurrent.futures import ThreadPoolExecutor
import hashlib,urllib.request
REPO='mattpocock/skills'
def raw_base(commit): return f'https://raw.githubusercontent.com/{REPO}/{commit}/'
def get(url):
 with urllib.request.urlopen(url,timeout=30) as response: return response.read()
def fetch(commit,paths):
 """Return {path: bytes} for the files at one commit."""
 with ThreadPoolExecutor(8) as pool:
  return dict(zip(paths,pool.map(lambda p:get(raw_base(commit)+p),paths)))
def fetch_locked(commit,lock):
 """Fetch every locked file and stop if any differs from its recorded SHA-256."""
 files=fetch(commit,list(lock))
 bad=[p for p,data in files.items() if hashlib.sha256(data).hexdigest()!=lock[p]]
 if bad: raise ValueError('Upstream files do not match upstream.lock.json: '+', '.join(bad))
 return {p:data.decode('utf-8') for p,data in files.items()}
