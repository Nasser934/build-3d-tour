# Consecutive groups in the packed vertex stream, without reordering transparent faces
from pathlib import Path
import gzip,struct,json
import numpy as np
d=Path('../dist')
batch=[]
with gzip.open(d/'scene.dat','rb') as data:
 for i in range(14):
  n,count=struct.unpack('<II',data.read(8))
  points=np.frombuffer(data.read(n*20),'<i2').reshape(n,10)[:,:3]/512+[0,8,3]
  ids=np.frombuffer(data.read(count*4),'<u4')
  assert count%3==0
  batch.append([])
  for a in range(0,count,12288):
   group=points[ids[a:a+12288]]
   low=group.min(axis=0);high=group.max(axis=0)
   mid=(low+high)*.5
   batch[i].append([a,len(group),*np.round(mid,3),*np.round(high-mid+.005,3)])
  assert sum(item[1] for item in batch[i])==count
 assert not data.read()
(d/'bounds.json').write_text(json.dumps(batch,separators=(',',':')))
