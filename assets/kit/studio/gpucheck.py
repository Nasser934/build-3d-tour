from ctypes import *
from pathlib import Path
from PIL import Image
from math import *
import re,gzip,struct,json
D=Path('../dist')
E=CDLL('libEGL.so.1');G=CDLL('libGLESv2.so.2')
I=c_int;P=c_void_p;U=c_uint;F=c_float
def arr(*args):return (I*len(args))(*args)
def ep(s,*args):
 f=getattr(E,'egl'+s);f.restype=P
 return P(f(*args))
W=704;H=416
d=ep('GetPlatformDisplay',0x31DD,None,None)
assert E.eglInitialize(d,None,None)
cfg=P();num=I()
assert E.eglChooseConfig(d,arr(0x3033,1,0x3040,64,0x3024,8,0x3023,8,0x3022,8,0x3025,24,0x3038),byref(cfg),1,byref(num)) and num.value
ctx=ep('CreateContext',d,cfg,None,arr(0x3098,3,0x3038))
s=ep('CreatePbufferSurface',d,cfg,arr(0x3057,W,0x3056,H,0x3038))
assert E.eglMakeCurrent(d,s,s,ctx)
p=G.glCreateProgram()
for k,source in zip([0x8B31,0x8B30],re.findall(r'=`(#version[^`]+)`',(D/'engine.mjs').read_text())):
 sh=G.glCreateShader(k);buf=c_char_p(source.encode());G.glShaderSource(sh,1,byref(buf),None);G.glCompileShader(sh)
 log=create_string_buffer(2000);G.glGetShaderInfoLog(sh,2000,None,log);print('shader',log.value);G.glAttachShader(p,sh)
G.glLinkProgram(p);G.glGetProgramInfoLog(p,2000,None,log);print('link',log.value)
G.glUseProgram(p)
def u(k):return G.glGetUniformLocation(p,k.encode())
G.glUniform1i(u('env'),1)
def tex(file):
 a=U();G.glGenTextures(1,byref(a));G.glBindTexture(3553,a);im=Image.open(file).convert('RGB')
 G.glTexImage2D(3553,0,6407,*im.size,0,6407,5121,im.tobytes())
 G.glGenerateMipmap(3553);return a
ts={i:tex(D/('t%d.webp'%i)) for i in (1,2,3,4,5,8,11,12,13)}
mesh=[]
with gzip.open(D/'scene.dat') as inp:
 for i in range(14):
  nv,count=struct.unpack('<II',inp.read(8));vao=U();G.glGenVertexArrays(1,byref(vao));G.glBindVertexArray(vao)
  for kind,n in [(34962,20*nv),(34963,4*count)]:
   b=U();G.glGenBuffers(1,byref(b));G.glBindBuffer(kind,b);G.glBufferData(kind,n,inp.read(n),35044)
  for j,n,t,o in [(0,3,5122,0),(1,3,5120,6),(2,3,5121,9),(3,2,5122,12),(4,3,5121,16)]:
   G.glVertexAttribPointer(j,n,t,0,20,P(o));G.glEnableVertexAttribArray(j)
  mesh.append((i,vao,count))
 assert not inp.read()
G.glEnable(2929);G.glDepthFunc(515);G.glEnable(2884);G.glBlendFunc(770,771)
G.glViewport(0,0,W,H)
for jtest in [0,100]:
 i=jtest%100;G.glUniform1f(u('phase'),F(jtest>=100))
 name,f,x,y,a,b,z=json.loads((D/'plan.json').read_text())['stops'][i]
 G.glActiveTexture(33985);env=tex(D/(('n' if jtest>=100 else 'p')+str(i)+'.jpg'));G.glActiveTexture(33984)
 G.glClear(16640)
 for key,v in [('fw',(sin(a)*cos(b),cos(a)*cos(b),sin(b))),('rt',(cos(a),-sin(a),0)),('up',(-sin(a)*sin(b),-cos(a)*sin(b),cos(b))),('origin',(x,y,z))]:
  G.glUniform3f(u(key),*map(F,v))
 G.glUniform2f(u('scale'),F(tan(.663225)*W/H),F(tan(.663225)))
 G.glBindVertexArray(0);G.glBindTexture(3553,ts[1]);G.glUniform1i(u('mode'),-1);G.glDrawArrays(4,0,3)
 for j,vao,count in sorted(mesh,key=lambda e:e[0]==7):
  if j==7:G.glEnable(3042)
  G.glBindVertexArray(vao);G.glUniform1i(u('mode'),j);G.glBindTexture(3553,ts.get(j,ts[1]))
  G.glDrawElements(4,count,5125,None)
 G.glDisable(3042);a=create_string_buffer(4*W*H);G.glReadPixels(0,0,W,H,6408,5121,a)
 print(i,name,'GL error',G.glGetError())
 Image.frombytes('RGBA',(W,H),a.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB').save('gl%03d.jpg'%jtest,quality=95)
 G.glDeleteTextures(1,byref(env))
