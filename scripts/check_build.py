"""Check that the committed docs/ output matches the sources. Does not change the repository."""
from pathlib import Path
import shutil,subprocess,sys,tempfile,zipfile
ROOT=Path(__file__).resolve().parents[1]
def zip_contents(path):
 """ZIPs record file times, which differ in every checkout, so compare what is inside them."""
 with zipfile.ZipFile(path) as z:
  return sorted((i.filename,z.read(i),bool((i.external_attr>>16)&0o111)) for i in z.infolist())
def same(built,committed):
 if built.suffix!='.zip': return built.read_bytes()==committed.read_bytes()
 try: return zip_contents(built)==zip_contents(committed)
 except zipfile.BadZipFile: return False
with tempfile.TemporaryDirectory() as temp:
 # A copy without .git, so the build there skips its old-asset cleanup.
 copy=Path(temp)/'repo'
 shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('.git','.DS_Store','__pycache__'))
 # Start with no ZIPs, so any the build no longer makes can be found.
 for p in (copy/'docs/downloads').glob('*.zip'): p.unlink()
 build=subprocess.run([sys.executable,str(copy/'scripts/build.py')],capture_output=True,text=True)
 print(build.stdout,end='')
 if build.returncode:
  print(build.stderr,end='',file=sys.stderr)
  sys.exit('The build failed.')
 problems=[]
 for built in sorted((copy/'docs').rglob('*')):
  if not built.is_file(): continue
  name=built.relative_to(copy)
  committed=ROOT/name
  if not committed.is_file(): problems.append(f'missing: {name.as_posix()}')
  elif not same(built,committed): problems.append(f'out of date: {name.as_posix()}')
 for p in sorted((ROOT/'docs/downloads').glob('*.zip')):
  if not (copy/p.relative_to(ROOT)).is_file(): problems.append(f'no longer built: {p.relative_to(ROOT).as_posix()}')
# Older copies in docs/assets are expected and are not reported.
if problems:
 print('\nThe generated files do not match the sources:')
 for line in problems: print('  '+line)
 sys.exit('\nRun "git fetch", then "python3 scripts/build.py", and commit all changes under docs/. Delete any ZIP listed as no longer built.')
print('The generated files match the sources.')
