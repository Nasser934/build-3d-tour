from model import *
from pathlib import Path
import struct,io
from PIL import Image
data=bytearray()
doc=dict(asset=dict(version='2.0',generator='Plan Tour'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],images=[],textures=[],materials=[],buffers=[],bufferViews=[],accessors=[],extensionsUsed=['KHR_materials_unlit'])
def add(k,obj):
 a=doc[k];a.append(obj);return len(a)-1
def buf(b):
 while len(data)%4:data.append(0)
 r=add('bufferViews',dict(buffer=0,byteOffset=len(data),byteLength=len(b)));data.extend(b);return r
def attr(a,t,kind,**other):return add('accessors',dict(bufferView=buf(a.tobytes()),componentType=kind,count=len(a),type=t,**other))
names=['Detail','Limestone','Walnut','Linen','Rug','Facade','Light','Glass','Porcelain','Mirror','Bronze','Art','Marble','Pavers']
for i,name in enumerate(names):
 mat=dict(name=name,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=1),extensions=dict(KHR_materials_unlit={}))
 if i in (1,2,3,4,5,8,11,12,13):
  im=Image.open('t%d.png'%i)
  img=Image.fromarray(np.minimum(np.asarray(im).astype('f')*1.17,255).astype('uint8'))
  o=io.BytesIO();img.save(o,format='JPEG',quality=96)
  tex=add('textures',dict(source=add('images',dict(bufferView=buf(o.getvalue()),mimeType='image/jpeg'))))
  mat['pbrMetallicRoughness']['baseColorTexture']=dict(index=tex)
 if i==7:
  mat.update(alphaMode='BLEND',doubleSided=True)
  mat['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,.62]
 add('materials',mat)
v=np.vstack(vs);f=np.vstack(fs);l=np.load('baked.npy')
x=l*v[:,6:9]*.79;color=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
part=np.zeros(len(v),'i')
n=0
for a in vs:
 center=a[:,:3].mean(0)
 group=max([0]+[i+1 for i,lev in enumerate(levels) if center[2]>=lev['z']-.20])
 part[n:n+len(a)]=group;n+=len(a)
for j,name in enumerate(['Site']+[str(t['name']) for t in levels]):
 parent=add('nodes',dict(name=name,children=[]));doc['scenes'][0]['nodes'].append(parent)
 for m in range(14):
  faces=f[(v[f[:,0],11]==m)&(part[f[:,0]]==j)]
  if not len(faces):continue
  ind,idx=np.unique(faces.ravel(),return_inverse=True)
  pos=v[ind,:3][:,[0,2,1]].copy();pos[:,2]*=-1
  normals=v[ind,3:6][:,[0,2,1]].copy();normals[:,2]*=-1
  c=np.ones((len(ind),4),'B')*255
  c[:,:3]=np.rint(np.minimum(1,color[ind]*(1.54 if m in [1,2,3,4,5,8,11,12,13] else 1))*255)
  attrs=dict(POSITION=attr(pos,'VEC3',5126,min=pos.min(0).tolist(),max=pos.max(0).tolist()),NORMAL=attr(normals,'VEC3',5126),TEXCOORD_0=attr(v[ind,9:11],'VEC2',5126),COLOR_0=attr(c,'VEC4',5121,normalized=True))
  prim=dict(attributes=attrs,material=m,indices=attr(idx.astype('uint32'),'SCALAR',5125))
  key=name+' '+names[m];obj=add('nodes',dict(mesh=add('meshes',dict(name=key,primitives=[prim])),name=key));doc['nodes'][parent]['children'].append(obj)
doc['buffers']=[dict(byteLength=len(data))]
j=json.dumps(doc,separators=(',',':')).encode()
j+=b' '*(-len(j)%4);data.extend(b'\0'*(-len(data)%4))
Path('../scene.glb').write_bytes(struct.pack('<4s4I4s',b'glTF',2,28+len(j)+len(data),len(j),0x4E4F534A,j[:4])+j[4:]+struct.pack('<II',len(data),0x004e4942)+data)
