from model import *
import gzip
from pathlib import Path
out=Path('../dist')
data=public()
if __name__=='__main__':
 v=np.vstack(vs);f=np.vstack(fs);l=np.load('baked.npy')
 if np.max(np.abs(v[:,:3]-[0,8,3]))>=63.99:raise ValueError('Recenter or split the site for the 16-bit packed mesh')
 col=np.sqrt(np.clip(l*v[:,6:9],0,4))
 night=np.sqrt(np.clip(np.load("night.npy")*v[:,6:9],0,4))
 with gzip.open(out/'scene.dat','wb',compresslevel=6) as g:
  # compact positions, normal, uv, radiance. no image processing at runtime
  for i in range(14):
   face=f[v[f[:,0],11]==i]
   ind,idx=np.unique(face.ravel(),return_inverse=True)
   vert=v[ind];P=np.zeros((len(ind),20),'B')
   P[:,:6]=np.rint((vert[:,:3]-[0,8,3])*512).clip(-32767,32767).astype('<i2').view('B')
   P[:,6:9]=np.rint(vert[:,3:6]*127).astype('b').view('B')
   P[:,9:12]=np.rint(col[ind]*127).astype('B')
   P[:,12:16]=np.rint(vert[:,9:11]*1024).astype('<i2').view('B')
   P[:,16:19]=np.rint(night[ind]*127).astype("B")
   g.write(np.array([len(ind),len(idx)],'<u4').tobytes());g.write(P.tobytes());g.write(idx.astype('<u4').tobytes())
 (out/'plan.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
 print(len(v),len(f),len(collide),len(stops))
