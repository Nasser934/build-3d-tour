from model import *
from ctypes import *
from PIL import Image
from pathlib import Path
import time,sys
e=CDLL('./trace.so')
def ptr(a):return c_void_p(a.ctypes.data)
class Vec(Structure):_fields_=[(k,c_float) for k in 'xyz']
v=np.vstack(vs);f=np.vstack(fs);l=np.zeros((len(v),3),'f');lights=np.array(lamps,'f')
# primary glass is excluded from shadow rays
shadow=f[v[f[:,0],11]!=7].copy()
assert e.init(ptr(v),len(v),ptr(shadow),len(shadow),ptr(l))==0
out=Path('../dist')
T=time.time()
darkmode='night' in sys.argv
e.dusk(int(darkmode))
cache='night.npy' if darkmode else 'baked.npy'
prefix='n' if darkmode else 'p'
if 'load' in sys.argv:l[:]=np.load(cache)
else:
 e.bake(len(v),int(os.getenv('RAYS','40')),ptr(lights),len(lights));np.save(cache,l)
print('bake seconds',time.time()-T,len(v),len(f),flush=True)
assert e.init(ptr(v),len(v),ptr(f),len(f),ptr(l))==0
tex=np.full((14,1024,1024,3),175,'B')
for i in (1,2,3,4,5,8,11,12,13):
 im=Image.open('t%d.png'%i);tex[i]=im
 im.save(out/('t%d.webp'%i),quality=92,method=4)
def render(i,w=480,h=288,ss=1,pano=False):
 name,floor,x,y,yaw,pitch,z=stops[i];a=np.empty((h,w,3),'B')
 e.render(ptr(a),ptr(tex),w,h,Vec(x,y,z),c_float(yaw),c_float(pitch),c_float(0 if pano else 1.135),ss)
 return Image.fromarray(a)
size=int(os.environ.get('PANO','1024'))
for i in range(len(stops)):
 render(i,size,size//2,2 if size==4096 else 1,True).save(out/(prefix+'%d.jpg'%i),quality=90,subsampling=0)
 render(i,640,380,1).save(prefix+'r%03d.jpg'%i,quality=92)
