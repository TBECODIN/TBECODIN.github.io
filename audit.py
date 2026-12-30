"""Offline Python 3 replay. Check time zone membership, not the offset of a whole group."""
import csv,json,sys
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
base=Path(__file__).resolve().parent
def offsets():
 if len(sys.argv)==1:return json.loads((base/'offsets.json').read_text())
 import io,zipfile,hashlib
 data=Path(sys.argv[1]).read_bytes()
 if hashlib.sha256(data).hexdigest()!='0a10eec6e13ef16b627fabed9a5f2ba61a62b1c67f327305f4e7e412a70b4aec':raise ValueError('Expected pinned PyPI tzdata 2026.6 wheel')
 z=zipfile.ZipFile(io.BytesIO(data)); ref={}
 for name in json.loads((base/'offsets.json').read_text()):
  zone=ZoneInfo.from_file(io.BytesIO(z.read('tzdata/zoneinfo/'+name)),key=name)
  ref[name]=[int(datetime(2026,m,15,12,tzinfo=timezone.utc).astimezone(zone).utcoffset().total_seconds()) for m in range(1,13)]
 if ref!=json.loads((base/'offsets.json').read_text()):raise ValueError('Offset snapshot mismatch')
 return ref
def scan(rows,ref):
 for group in rows:
  for name in group['utc']:
   values=ref.get(name,[])
   n=values.count(group['offset']*3600)
   status='unknown key' if not values else 'review' if n==0 else 'seasonal' if n<12 else 'consistent'
   yield [group['value'],name,group['offset'],n,' / '.join('%g'%(t/3600) for t in sorted(set(values))),status]
if __name__=='__main__':
 rows=list(scan(json.loads((base/'timezones.json').read_text(encoding='utf8')),offsets()))
 c=Counter(x[-1] for x in rows)
 assert len(rows)==476 and c['review']==24 and c['unknown key']==4
 assert any(r[1:] == ['Africa/Juba',3,0,'2','review'] for r in rows)
 assert any(r[1]=='Africa/Nairobi' and r[3]==12 for r in rows)
 with open(base/'results.csv','w',encoding='utf8',newline='') as f:
  w=csv.writer(f);w.writerow(['group','key','static_hours','matching_months','observed_hours','status']);w.writerows(rows)
 print(c)
