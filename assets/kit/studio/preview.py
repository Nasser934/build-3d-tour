"""Simple, deterministic preview lighting and a lower-detail CPU mesh."""
import os
from pathlib import Path
import numpy as np
from PIL import Image
import model
v=np.vstack(model.vs);f=np.vstack(model.fs)
day=np.maximum(0,v[:,3:6]@np.array([.49,-.65,.59]))[:,None]
dst=Path('../dist')
ls=[]
for night in (0,1):
 l=np.tile(np.array([.12,.14,.21]) if night else np.array([.55,.55,.53]),(len(v),1))
 l+=day*(.1 if night else 1.06)
 for x,y,z,r,g,b,rad in model.lamps:
  delta=[x,y,z]-v[:,:3]
  dist=(delta**2).sum(1)
  l+=np.array([r,g,b])*(.2 if not night else .74)*(np.maximum(0,(v[:,3:6]*delta).sum(1))/(.36+dist)**1.5)[:,None]
 l[v[:,11]==6]=[2.9,2.5,2.]
 ls.append(l)
 if not model.aerial_lod:
  np.save(['baked','night'][night]+'.npy',l.astype('f'))
  a=np.zeros((128,256,3),'uint8')
  a[:]=np.linspace([30,42,76] if night else [77,142,195],[87,71,46] if night else [233,212,180],128)[:,None,:]
  Image.fromarray(a).save(dst/('sky%d.jpg'%night))
if model.aerial_lod:
 buf=np.zeros((len(v),12),'u1')
 buf[:,:6]=np.rint((v[:,:3]-[0,8,3])*384).astype('<i2').view('B')
 for j,L in enumerate(ls):
  q=v[:,6:9]*L*(.94 if j else .735)
  q=np.clip(q*(2.51*q+.03)/(q*(2.43*q+.59)+.14),0,1)**(1/2.2)
  q[v[:,11]==7]=np.array([.32,.45,.56])*(.65 if j else 1)
  buf[:,6+3*j:9+3*j]=np.rint(255*q).astype('B')
 with (dst/'flight.bin').open('wb') as g:
  g.write(np.array([len(v),len(f)],'<u4').tobytes());g.write(buf.tobytes());g.write(f.astype('<u4').tobytes())
else:
 for i in (1,2,3,4,5,8,11,12,13):
  Image.open('t%d.png'%i).save(dst/('t%d.webp'%i),quality=91)
