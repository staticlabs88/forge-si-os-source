"""Run in a clean checkout with a local directory of the five source assets."""
import zipfile,hashlib,sys,csv,io,json
from pathlib import Path as P
assert __debug__
manifest=P(__file__).parent
expected={s[66:]:s[:64]for s in (manifest/'SHA256SUMS').read_text().splitlines()}
assert len(expected)==5
files={}
for base in map(P,sys.argv[1:]):
 for n in expected:
  if (base/n).is_file():files[n]=base/n
assert set(files)==set(expected)
def sha(f):return hashlib.file_digest(f,'sha256').hexdigest()
def verify(z,items):
 assert len(items)==len(z.namelist())and set(items)==set(z.namelist())
 for n in items:
  assert not n.startswith('/') and '..'not in P(n).parts and '\\'not in n and ':'not in n
  with z.open(n)as f:assert sha(f)==items[n],n
for n,p in files.items():
 with p.open('rb')as f:assert sha(f)==expected[n],n
 print('Archive OK',n,flush=True)
with zipfile.ZipFile(files['Integration.zip'])as z:
 data=z.read('SHA256SUMS')
 items={l[66:]:l[:64]for l in data.decode().splitlines()}
 items['SHA256SUMS']=hashlib.sha256(data).hexdigest()
 verify(z,items)
 assert z.read('Release-ISO.sha256').decode().split()[0]==(manifest/'ISO.sha256').read_text().split()[0]
 rows=list(csv.DictReader(io.StringIO(z.read('Binary-map.csv').decode())))
 assert len(rows)==1889
 for row in rows:
  assert 'Notices/Packages/'+row['noticeDigest']in items
  if row['container']=='Integration.zip':
   if row['sourceMember'].startswith('Waydroid/'):assert items[row['sourceMember']]==row['sourceSHA256']
   else:assert row['component'] in ('amd64-microcode','intel-microcode')
  else:assert row['container']in files
 index=json.loads((manifest/'source-members.json').read_text())
 for row in rows:
  if row['container']!='Integration.zip':
   assert index[row['container']][row['sourceMember']]==row['sourceSHA256']
 for vol,listing in index.items():
  with zipfile.ZipFile(files[vol])as chunk:verify(chunk,listing)
 print('Verified',len(rows),'package records,',sum(map(len,index.values())),'source members and',len(items),'supplement members. Source completeness remains a separate review.')
