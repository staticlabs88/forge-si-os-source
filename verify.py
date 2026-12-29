from pathlib import Path as P
import csv,hashlib,sys,subprocess,zipfile,io,re
if not __debug__:raise RuntimeError('Verification requires enabled assertions')
root=P(__file__).resolve().parent
def digest(f):return hashlib.file_digest(f,'sha256').hexdigest()
files={s[66:]:s[:64]for s in (root/'DELIVERY.sha256').read_text().splitlines()}
assert len(files)==9
assert {s[66:]:s[:64]for s in (root/'SHA256SUMS').read_text().splitlines()}.items()<=files.items()
subprocess.run([sys.executable,'-I','-B',str(root/'check-artifacts.py'),*sys.argv[1:]],check=True)
for name in ['Reader-and-Installer-Source-RC5.zip','Forge-SI-OS-U19-RC5-Licences.zip']:
 path=next(P(base)/name for base in sys.argv[1:] if (P(base)/name).is_file())
 with path.open('rb')as f:assert digest(f)==files[name]
 with zipfile.ZipFile(path)as z:
  assert z.testzip() is None
  names=z.namelist()
  assert len(set(names))==len(names) and all('..'not in P(n).parts and not n.startswith('/') and ':'not in n and '\\'not in n for n in names)
  if name.startswith('Reader'):
   checks=z.read('SHA256SUMS').decode().splitlines()
   assert len(checks)==10 and set(names)=={'SHA256SUMS'}|{s[66:]for s in checks}
   for s in checks:
    with z.open(s[66:])as f:assert digest(f)==s[:64]
  else:
   html=z.read('index.html').decode()
   assert set(re.findall('href="([^"]+)"',html))==set(names)-{'index.html'}
   items=list(csv.DictReader(io.StringIO(z.read('Notices.csv').decode())))
   docs={k for x in items for k in x['notices'].split(' | ')}
   assert docs=={k for k in names if k.startswith('Notices/')} and html.count('<article ')==len(items)
   for k in docs:
    with z.open(k)as f:assert digest(f)==P(k).stem
   print(len(items),'index entries,',len(docs),'verified notices')
  print('Archive OK',name)

import json
for name in ['Embedded-MPL.zip','Embedded-notices.zip']:
 path=next(P(base)/name for base in sys.argv[1:] if (P(base)/name).is_file())
 with path.open('rb') as f:assert digest(f)==files[name]
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  if name.startswith('Embedded-MPL'):
   crates={P(l[66:]).stem:l[:64] for l in z.read('SHA256SUMS').decode().splitlines()}
   assert all(hashlib.sha256(z.read('Upstream/'+k+'.crate')).hexdigest()==v for k,v in crates.items())
   assert set(z.namelist())=={'README.md','SHA256SUMS'}|{'Upstream/'+k+'.crate'for k in crates}
  else:
   mapping=json.loads(z.read('Index.json'))
   assert len(mapping)==218
   assert all(r['notices'] and all(hashlib.sha256(z.read('Notices/'+n+'.txt')).hexdigest()==n for n in r['notices'])for r in mapping.values())
   assert {k:r['sha256'] for k,r in mapping.items()if r['license']=='MPL-2.0'}==crates
   print(len(mapping),'detected Rust versions with notices,',len(crates),'MPL sources')
 print('Archive OK',name)
