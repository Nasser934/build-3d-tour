import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates
N=1024
rng=np.random.default_rng(114)
y,x=np.mgrid[0:N,0:N]/N
def noise(u,v=None):
 a=rng.standard_normal((v or u,u))
 return map_coordinates(a,[y*len(a),x*u],order=1,mode='grid-wrap')
def pic(i,q):
 if q.ndim==2:q=np.repeat(q[:,:,None],3,2)
 Image.fromarray(np.clip(q,0,255).astype('uint8')).save('t%d.png'%i)
def layer(*a):return sum(noise(f)*g for f,g in a)
fine=noise(N); broad=layer((4,9),(11,5),(32,3),(128,3))
pic(1,174+broad*.32+fine*5)
u=x+noise(7,3)*.012+noise(24,5)*.002
grain=10*np.sin(120*u+5*noise(8,3))+6*np.sin(413*u)+noise(328,7)*12+noise(512,50)*9
pic(2,174+grain+fine*5+noise(20,3)*14)
pic(3,174+fine*23+np.sin(x*1160)*np.sin(y*1160)*27+noise(88)*10)
ax=abs(x-.5);ay=abs(y-.5)
carpet=178+noise(86)*12+fine*22+10*np.cos(y*1210)+16*np.cos((x+y)*83)*np.cos((x-y)*83)
for d,w,s in [(.45,.003,70),(.47,.006,56),(.395,.002,90),(.407,.002,50),(.42,.005,23)]:
 carpet-=s*(abs(np.maximum(ax,ay)-d)<w)
pic(4,carpet)
t=y*43+noise(3,7)*.22+noise(19,45)*.12+noise(200,160)*.07
pic(5,174+np.sin(t*6.28)*12+noise(10,156)*12+fine*8+broad*.5)
for k in [8,13]:
 t=176+broad*(.5 if k==8 else 1)+fine*(3 if k==8 else 9)+noise(20,240)*4
 t-=np.clip(1-(.5-np.maximum(ax,ay))*240,0,1)*(74 if k==8 else 100)
 pic(k,t)
q=abs(noise(5)+noise(16)*.32+noise(68)*.13+fine*.025)
pic(12,179+broad*.5-np.exp(-q*15)*65-np.exp(-q*3)*15)
art=Image.new('RGB',(1024,1024),'#e9dac3');d=ImageDraw.Draw(art)
d.ellipse((358,150,700,492),fill='#b45934')
d.pieslice((-100,380,980,1500),180,360,fill='#ad845a')
d.ellipse((330,550,1400,1330),fill='#1c4241')
d.ellipse((-460,641,600,1630),fill='#22292a')
for j in range(24):d.arc((5+j*16,-270,895+j*16,609),77,168,fill='#f0e5d3',width=4)
pic(11,np.asarray(art)*.72+fine[:,:,None]*6)
