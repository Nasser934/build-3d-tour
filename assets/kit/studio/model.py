from math import *
import numpy as np, json, random, os
from functools import lru_cache
random.seed(32)
aerial_lod=os.environ.get('TOUR_LOD')=='1'
vs=[];fs=[];nv=0; lamps=[]; collide=[]; paths=[]; stops=[];entries=[]
mirrors=[]; F=0; Z=0; step=float(os.getenv('STEP','.108'))
ivory='f0e7d7';wall='e7dece';oak='926043';dark='422d23';bronze='b88a52';iron='282729';clay='b35e39';cream='ead7bc';sage='455b50';linen='d7c3a6';stone='c6ae90';white='faf6ec';slate='303839';glass='23333a';tile='c7b69e';fac='d8c19f'
@lru_cache(None)
def rgb(col):return np.array([pow(int(col[i:i+2],16)/255,2.2) for i in (0,2,4)])
@lru_cache(None)
def rot(r):return np.array([[cos(r),sin(r),0],[-sin(r),cos(r),0],[0,0,1]])
def mesh(p,n,uv,f,col,m,r,x,y,z):
 global nv
 P=np.empty((len(p),12),'f');P[:,:3]=p@rot(r)+[x,y,z+Z];P[:,3:6]=n@rot(r);P[:,6:9]=rgb(col);P[:,9:11]=uv;P[:,11]=m
 vs.append(P);fs.append(f+nv);nv+=len(p)
@lru_cache(None)
def faces(w,h):
 a=np.arange(w*h,dtype='i').reshape(h,w)[:-1,:-1].reshape(-1,1)
 return (a+np.array([0,1,w,w,1,w+1],dtype='i')).reshape(-1,3)
def coords(l,be,s):
 a=l/2; k=max(1,ceil((l-2*be)/s));t=np.linspace(-a+be,a-be,k+1)
 if not be:return t
 return np.r_[-a,-a+be*.45,t,a-be*.45,a]
@lru_cache(2800)
def block(w,d,h,be,s,m):
 sizes=np.array([w,d,h]);pp=[];nn=[];tt=[];ff=[];k=0
 for i,j,l in [(0,1,2),(1,2,0),(2,0,1)]:
  a=coords(sizes[i],be,s);b=coords(sizes[j],be,s)
  for sign in [-1,1]:
   u,v=np.meshgrid(a*sign,b);p=np.empty((u.size,3));p[:,i]=u.ravel();p[:,j]=v.ravel();p[:,l]=sign*sizes[l]/2
   n=np.zeros_like(p);n[:,l]=sign
   if be:
    c=np.clip(p,-sizes/2+be,sizes/2-be);n=p-c;n/=np.linalg.norm(n,axis=1)[:,None];p=c+n*be
   uv=p[:,[0,1] if l==2 else [1,2] if l==0 else [0,2]]
   if m==11:uv[:,1]*=-1
   if m in [4,11]:uv=uv/(sizes[[0,1] if l==2 else [1,2] if l==0 else [0,2]])+[.5,.5]
   else:uv=uv/{1:1.8,2:1.45,3:.8,5:2.1,8:.90,12:2,13:.72}.get(m,1)
   ff.append(faces(len(a),len(b))+k);pp.append(p);nn.append(n);tt.append(uv);k+=len(p)
 return np.vstack(pp),np.vstack(nn),np.vstack(tt),np.vstack(ff)
def B(x,y,z,w,d,h,c=wall,m=1,be=0,r=0,solid=False,s=0):
 if aerial_lod:be=0
 if min(w,d,h)<.00001:return
 if not s:s=step if w*d+w*h+h*d>1.25 else max(.16,step)
 p,n,uv,f=block(w,d,h,min(be,w*.475,d*.475,h*.475),s,m)
 if m in [5,8,13,2]:uv=uv+[(x if w>d or m in [8,13] else y)/(.9 if m==8 else .72 if m==13 else 2.1),((y if m in [8,13] else z+h/2)/(.90 if m==8 else .72 if m==13 else 2.1))]
 mesh(p,n,uv,f,c,m,r,x,y,z+h/2)
 if solid:collide.append([F,x,y,w,d,r])
def cyl(x,y,z,rad,h,c=bronze,m=10,top=None,k=24):
 if aerial_lod:k=min(k,8 if rad<.25 else 12)
 R=top if top!=None else rad
 a=np.linspace(0,2*pi,k+1);v=np.stack((np.cos(a),np.sin(a),a*0),1)
 levels=max(2,ceil(h/.18)+1);t=np.linspace(0,1,levels)
 p=np.vstack([v*.00001,v*rad]+[v*(rad+(R-rad)*q)+[0,0,q*h] for q in t]+[v*R+[0,0,h],v*.00001+[0,0,h]])
 n=np.vstack([v*0-[0,0,1]]*2+[(v+[0,0,(rad-R)/h])/hypot(1,(rad-R)/h)]*levels+[v*0+[0,0,1]]*2)
 mesh(p,n,p[:,:2],faces(k+1,levels+4),c,m,0,x,y,z)
@lru_cache(None)
def sph(k):
 u,t=np.meshgrid(np.linspace(0,2*pi,k+1),np.linspace(-pi/2,pi/2,k//2+1));u=u.ravel();t=t.ravel()
 n=np.stack((np.cos(u)*np.cos(t),np.sin(u)*np.cos(t),np.sin(t)),1)
 return n,faces(k+1,k//2+1)
def ball(x,y,z,w,d,h,c,m=1,r=0,k=14,tilt=0):
 if aerial_lod:k=4 if min(w,d,h)<.10 else min(k,8)
 a,f=sph(k);sz=[w/2,d/2,h/2];n=a/sz;n/=np.linalg.norm(n,axis=1)[:,None];T=np.array([[cos(tilt),0,sin(tilt)],[0,1,0],[-sin(tilt),0,cos(tilt)]])
 mesh(a*sz@T,n@T,a[:,:2],f,c,m,r,x,y,z)
def L(x,y,z,w=2,r=.64,color=(1,.736,.49)):lamps.append([x,y,z+Z,*[v*w for v in color],r])
def local(x,y,r):
 def t(a,b):return x+a*cos(r)-b*sin(r),y+a*sin(r)+b*cos(r)
 def b(a,d,z,w,l,h,c=wall,m=1,be=0,rr=0,solid=False):B(*t(a,d),z,w,l,h,c,m,be,r+rr,solid)
 return b,t
def floor(n):
 global F,Z
 F=n;Z=levels[n]['z']
def rect(x1,x2,y1,y2,z,h,c=tile,m=8):B((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,h,c,m)
def wallrun(vertical,p,a,b,op=(),ex=0,height=3.23,th=.154):
 # positive ex offsets finish to positive X or Y
 def panel(l,u,z,h,off=0,t=th,c=wall,m=1,solid=False):
  mid=(l+u)/2;length=u-l
  if vertical:B(p+off,mid,z,t,length,h,c,m,0,0,solid)
  else:B(mid,p+off,z,length,t,h,c,m,0,0,solid)
 def piece(l,u,z,h):
  if u-l<.001 or h<.001:return
  panel(l,u,z,h,solid=(z<1.78))
  if ex:panel(l,u,z,h,ex*(th/2+.012),.022,fac,5)
  if z==0 and height>2:
   for side in [-1,1]:
    if side!=ex:panel(l,u,.002,.092,side*(th/2+.007),.014,'a38c74',2)
 if height>0:paths.append([F,vertical,p,a,b,op])
 for mid,w,bot,top,kind in op:
  l=mid-w/2;u=mid+w/2
  piece(a,l,0,height);piece(l,u,0,bot);piece(l,u,top,height-top);a=u
  x,y=(p,mid) if vertical else (mid,p)
  rot0=pi/2 if vertical else 0
  b0,t=local(x,y,rot0)
  if kind=="gap":continue
  window=kind=='win'; frame=white if ex else dark
  for j in [-1,1]:
   b0(j*(w/2-.024),0,bot,.051,.195,top-bot,frame,2 if not ex else 0)
   b0(j*(w/2+.018),0,bot,.053,.185,top-bot,frame,2 if not ex else 0)
  b0(0,0,top-.047,w+.083,.196,.055,frame,0)
  if window:
   b0(0,0,bot,w+.1,.255,.07,white,12)
   for j in range(1,3 if w>1.9 else 2):b0(-w/2+w*j/(3 if w>1.9 else 2),0,bot,.055,.14,top-bot,white,0)
   b0(0,0,bot+.07,w-.1,.009,top-bot-.12,glass,7)
   if top-bot>1.6:b0(0,0,bot+.52,w,.135,.047,white,0)
   if top>2.25 and w>1.1 and levels[F].get('curtains',False):
    off=ex if vertical else -ex
    for j in [-1,1]:
     for k in range(10):
      tx=j*(w*.5+.25-k*.055)
      b0(tx,off*(.208+.034*cos(k*pi)),.029,.092,.099,min(3.073,height-.06),['d9c9b3','ece1cd'][k%2],3,.043)
  elif kind=='gap':pass
  else:
   stile=.047;h=top-.058
   # jamb axes u = X on Y-walls, u = Y on X-walls, local +v toward +Y or -X
   if isinstance(kind,str) and kind.startswith('slider'):
    sign=-1 if kind=='slider-' else 1
    for i in [-1,1]:
     u=sign*(w*.25-.023)
     v=.041*i
     length=w*.5-.045
     b0(u,v,.044,length-.068,.01,h-.083,'6a929e',7)
     for j in [-1,1]:b0(u+j*(length-.041)*.5,v,.02,.041,.048,h,white,0,.005)
     for z in [.021,h-.045]:b0(u,v,z,length,.046,.066,white,0,.004)
     for z in [.003,h+.02]:b0(0,v,z,w-.09,.038,.015,iron,10)
     b0(.074*sign,i*.083,.886,.028,.035,.32,bronze,10,.009)
    cx,cy=t(u,0)
    collide.append([F,cx,cy,length,.128,rot0])
    entries.append([F,vertical,p,mid,w,kind,mid-sign*w*.25,0,0])
   else:
    if kind=='portal':
     entries.append([F,vertical,p,mid,w,kind,mid,0,0])
     continue
    hinge,opening,finish=kind
    length=w-.136
    pivot=hinge*(w/2-.086)
    # Swing to a full right angle around a pin just proud of the jamb.
    pin=.104*opening
    c=white if finish=='white' else '915e3e'
    for z in [.175,1.083,2.06]:
     cx,cy=t(pivot+hinge*.024,pin)
     cyl(cx,cy,z,.013,.162,bronze,10,k=12)
     b0(pivot+hinge*.02,pin,z,.052,.022,.151,bronze,10,.004)
    b0(pivot,pin+opening*length/2,.015,.048,length,h-.013,c,0 if finish=='white' else 2,.009,solid=True)
    for side in [-1,1]:
     for z in [.355,.872,1.389,1.906]:
      b0(pivot+side*.024,pin+opening*length/2,z,.002,length-.03,.006,'c9c5b9' if finish=='white' else dark,2)
     at=pin+opening*(length-.081)
     b0(pivot+side*.03,at,.936,.015,.059,.172,bronze,10,.005)
     b0(pivot+side*.055,at,1.029,.057,.032,.031,bronze,10,.005)
     b0(pivot+side*.08,at-opening*.055,1.029,.024,.144,.027,bronze,10,.008)
    entries.append([F,vertical,p,mid,w,finish,mid,mid+pivot,opening*(-1 if vertical else 1)])
 piece(a,b,0,height)
def X(p,a,b,op=(),ex=0,**kw):wallrun(True,p,a,b,op,ex,**kw)
def Y(p,a,b,op=(),ex=0,**kw):wallrun(False,p,a,b,op,ex,**kw)
def door(a,w=1.03,hinge=-1,opening=1,c='oak'):return a,w,0,2.45,(hinge,opening,c)
def slider(a,w,sign='+'):return a,w,0,2.45,'slider'+sign
def portal(a,w):return a,w,0,2.45,'portal'
def win(a,w=1.45,h=.68,t=2.65):return a,w,h,t,'win'
def ceiling(x,y,w,d,style=True):
 # inset cove and spots
 for j in (-1,1):
  B(x+j*(w/2-.14),y,3.07,.28,d,.153,ivory)
  B(x,y+j*(d/2-.14),3.07,w-.56,.28,.153,ivory)
  B(x+j*(w/2-.29),y,3.125,.024,d-.55,.055,'ffcd83',6)
  B(x,y+j*(d/2-.29),3.125,w-.56,.024,.055,'ffcd83',6)
  for k in (-1,1):
   a=x+j*(w/2-.15);b=y+k*(d*.29)
   cyl(a,b,3.058,.069,.012,iron,0);cyl(a,b,3.053,.048,.006,'ffe2a4',6)
   L(a-j*.05,b,2.96,.58,.14)
 L(x,y,2.88,2.5,.78)
 if style=='cluster':
  for j in range(15):
   a=j*2.4;r=.3+.052*(j%6);u=x+r*cos(a);v=y+r*sin(a);z=2.17+.25*sin(j*2.018)
   cyl(u,v,z,.006,3.23-z,bronze,10,k=6)
   cyl(u,v,z,.046,.084,bronze,10)
   ball(u,v,z-.04,.16,.16,.187,'ffecbc',6,k=18)
 elif style=='ring':
  cyl(x,y,3.185,.152,.043,bronze,10)
  for j in range(3):
   a=j*2*pi/3
   cyl(x+.41*cos(a),y+.41*sin(a),2.573,.006,.658,bronze,10,k=6)
  cyl(x,y,2.468,.573,.225,'d1b087' if F!=2 else sage,3,.526,56)
  cyl(x,y,2.457,.542,.015,'ffe7ae',6,k=56)
  cyl(x,y,2.446,.128,.013,bronze,10,k=36)
 elif style:
  for j in [-1,1]:cyl(x+j*.38,y,2.46,.009,.77,iron,0,k=8)
  B(x,y,2.43,1.31,.054,.055,bronze,10,.015)
  for i in range(7):
   q=x+(i-3)*.19;z=2.19+.11*sin(i*4)
   cyl(q,y,z,.012,2.46-z);ball(q,y,z,.155,.155,.155,'ffedcc',6,k=20)
def plant(x,y,z=0,scale=1):
 collide.append([F,x,y,.35*scale,.35*scale,0])
 s=scale
 cyl(x,y,z,.165*s,.36*s,'af8365',1,.224*s);cyl(x,y,z+.356*s,.206*s,.01,dark,1)
 for i in range(5):
  a=i*2.4;u=x+.118*s*cos(a);v=y+.118*s*sin(a);h=random.uniform(.52,1.26)*s
  cyl(u,v,z+.33*s,.016*s,h,'614930',2,.005*s,7)
  for j in range(19):
   r=j*2.39+a;b=.12*s*random.uniform(.55,1.5)
   ball(u+cos(r)*b,v+sin(r)*b,z+.32*s+h*(.26+.74*j/18),s*.307,s*.078,s*.021,random.choice(['54663e','657345','354523','7c8852']),0,r,8,.27+j*.02)
def book(x,y,z,r=0):
 for i,c in enumerate([dark,ivory,clay]):
  B(x,y,z+.033*i,.27,.19,.032,c,0,.003,r+i*.108)
def vase(x,y,z,s=1):
 ball(x,y,z+.16*s,.25*s,.25*s,.32*s,'a86440',1,k=20);cyl(x,y,z+.26*s,.061*s,.1*s,'a86440',1,.052*s)
 cyl(x,y,z+.36*s,.045*s,.004,dark,0)
 for i in range(5):
  a=i*2.4;u=x+.039*s*cos(a);v=y+.039*s*sin(a);h=(.2+i*.04)*s
  cyl(u,v,z+.31*s,.0035*s,h,sage,0,k=6)
  for j in range(4):
   t=j*2.4+a;ball(u+cos(t)*.055*s,v+sin(t)*.055*s,z+.33*s+h*(.4+j*.2),.17*s,.045*s,.014*s,sage,1,t,8,.58)
def art(x,y,r=0,w=1.34):
 b,t=local(x,y,r)
 b(0,0,1.6-w*.44,w,.052,w*.94,dark,2)
 b(0,-.029,1.63-w*.44,w-.06,.015,w*.94-.06,white,11)
def rug(x,y,w,d,c='b6997b'):B(x,y,.005,w,d,.018,c,4,.005)
def sofa(x,y,r,length=2.9,c='e0cfb7'):
 b,t=local(x,y,r);l=length
 b(0,0,.045,l-.18,.78,.16,dark,2,.035,solid=True);b(0,0,.135,l,.9,.244,c,3,.09)
 b(0,.335,.28,l,.266,.62,c,3,.105)
 for j in [-1,1]:b(j*(l/2-.115),-.02,.225,.23,.89,.454,c,3,.092)
 n=max(1,round(l/.97));w=(l-.42)/n
 for i in range(n):
  a=(i-(n-1)/2)*w
  b(a,-.115,.297,w-.007,.73,.204,c,3,.078)
  b(a,.224,.457,w-.015,.25,.51,c,3,.112)
 for j in [-1,1] if n>1 else [1]:
  b((l/2-.44)*j,-.048,.472,.43,.195,.43,clay if j<0 else sage,3,.09,.25*j)
  if n>2:b((l/2-.74)*j,-.087,.48,.38,.187,.32,'f0deba',3,.087,-j*.12)
def coffee(x,y):
 for i in [-1,1]:
  a=x+i*.235;b=y+i*.27;h=.33+.118*(i>0)
  cyl(a,b,.022,.28,h,dark,2,.22,40);cyl(a,b,h,.431,.061,ivory if i==1 else oak,12 if i==1 else 2,k=56)
  if i>0:vase(a,b,h+.062,.76)
  else:book(a,b,h+.062,.38)
 collide.append([F,x,y,1.03,1.13,0])
def tv(x,y,r,w=2.9):
 b,t=local(x,y,r)
 b(0,0,0,w,.07,3.09,oak,2)
 for i in range(12):b(-w*.5+.03+i*.053,-.047,.12,.029,.042,2.91,dark,2)
 b(.2,-.054,.37,w-.7,.083,2.53,'bbab99',12)
 b(.2,-.118,1.015,1.68,.08,.973,iron,0,.024)
 b(.2,-.16,1.038,1.635,.008,.927,'14191d',7)
 b(0,-.22,.181,w-.1,.417,.332,dark,2,.019,solid=True)
 for j in range(4):b((j-1.5)*(w-.1)/4,-.43,.2,(w-.1)/4-.01,.03,.291,oak,2)
 b(0,-.39,.144,w-.18,.02,.025,'ffc575',6);book(*t(.58,-.275),.513);vase(*t(-.92,-.28),.513,.79)
 L(*t(0,-.392),.126,.37,.15)
def bowl(x,y,z,w,d,r):
 # Lathed bowl. Profile runs from the underside around the lip to the recessed drain.
 a=np.linspace(0,2*pi,49)
 rings=[(.4,0),(.72,.015),(.96,.099),(1,.133),(.984,.143),(.929,.142),(.89,.119),(.72,.063),(.47,.036),(.1,.019),(.01,.018)]
 p=np.array([np.stack([k*w*np.cos(a),k*d*np.sin(a),np.full_like(a,h)],axis=1) for k,h in rings])
 du=np.roll(p[:,:-1],-1,1)-np.roll(p[:,:-1],1,1)
 n=np.cross(du,np.gradient(p[:,:-1],axis=0));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),.00001)
 n=np.concatenate([n,n[:,:1]],axis=1).reshape(-1,3);p=p.reshape(-1,3)
 mesh(p,n,p[:,:2],faces(49,len(rings)),white,0,r,x,y,z)
 cyl(x,y,z+.018,.022,.006,bronze,10)
def fixture(x,y,r,wide=1.0):
 mirrors.append([x-.156*sin(r),y+.156*cos(r),Z+1.72,sin(r),-cos(r)])
 b,t=local(x,y,r)
 b(0,0,.28,wide,.46,.55,oak,2,.025,solid=True)
 b(0,0,.83,wide+.02,.49,.07,ivory,12,.017)
 bowl(*t(0,-.032),.903,.265,.168,r)
 cyl(*t(0,.13),.88,.02,.305)
 b(0,.033,1.162,.037,.211,.041,bronze,10,.01)
 b(0,.198,1.12,wide*.87,.029,1.21,'ffd596',6,.012)
 b(0,.173,1.15,wide*.82,.034,1.15,slate,9,.015)
 L(*t(0,-.13),2.32,.64)
def wc(x,y,r=0):
 b,t=local(x,y,r)
 b(0,.2,.05,.398,.186,.766,white,1,.064,solid=True)
 ball(x,y,.259,.415,.618,.407,white,12,r)
 b(0,-.08,.438,.415,.543,.061,white,0,.03)
def bedroom(x,y,r,w,c,n):
 b,t=local(x,y,r)
 b(0,.02,.02,w+.31,2.14,.297,'8b735e',3,.11,solid=True)
 b(0,.84,.008,w+1.48,.108,2.67,oak,2)
 for i in range(10):b((i-4.5)*(w+1.41)/10,.738,.162,(w+1.41)/10-.011,.142,1.37,c,3,.047)
 b(0,.759,1.525,w+1.4,.03,.033,'ffda93',6)
 b(0,-.076,.281,w+.14,2.06,.367,white,3,.133)
 b(0,-.414,.444,w+.235,1.49,.236,{1:ivory,2:'cbd4bd',4:'97a8b4',5:'dcc2a8'}.get(n,cream),3,.105)
 b(0,-.78,.593,w+.276,.536,.087,c,3,.042)
 for j in range(8):b(0,-1.02+.066*j,.669,w+.24,.053,.017,cream if j in (1,6) and n in (2,5) else c,3,.008)
 if n==4:
  for j in range(11):b((j-5)*.15,-.775,.681,.021,.518,.008,white,3)
 for j in [-1,1]:
  b(j*w*.24,.459,.597,w*.474,.461,.203,white,3,.098,j*.067)
  b(j*w*.21,.32,.699,w*.41,.372,.17,cream,3,.081,-j*.09)
  b(j*w*.20,.166,.641,w*.34,.221,.207,c,3,.094)
  u=j*(w/2+.427);b(u,.429,.04,.49,.462,.511,dark,2,.027,solid=True)
  b(u,.191,.178,.45,.021,.314,oak,2);b(u,.176,.35,.17,.03,.024,bronze,10)
  a,d=t(u,.39);cyl(a,d,.55,.113,.04);cyl(a,d,.59,.016,.294)
  cyl(a,d,.857,.172,.216,'ffdc98',6,.108)
  L(a,d,1.126,.58,.18)
 if n==1:
  for q in [-.49,.49]:
   b(q,.739,1.698,.87,.052,.712,dark,2)
   b(q,.71,1.731,.802,.017,.642,ivory,11)
 elif n==4:
  for j in range(22):b((j-10.5)*.109,.769,1.62,.036,.064,1.016,dark,2)
 else:
  b(0,.758,1.665,1.601,.15,.042,dark,2)
  vase(*t(.421,.74),1.708,.67);book(*t(-.461,.742),1.709,r)

 rug(x,y,2.915 if not r else 2.72,2.74,'b1987b')
def closet(x,y,r,l):
 b,t=local(x,y,r);b(0,0,0,l,.56,2.82,dark,2,solid=True)
 for i in range(4):
  q=l*(i-1.5)/4
  b(q,-.29,.081,l/4-.012,.054,2.66,oak,2,.01)
  b(q+(-1 if i%2 else 1)*(l/8-.061),-.33,.79,.018,.03,1.13,bronze,10)

def stop(name,f,x,y,tx,ty,p=-.135,h=1.585):
 stops.append([name,f,x,y,atan2(tx-x,ty-y),p,h+levels[f]["z"]])

def rod(a,b,r,c,m=0,top=None,k=9):
 if aerial_lod:k=5
 a,b=np.array(a),np.array(b);d=b-a;axis=d/np.linalg.norm(d)
 u=np.cross(axis,[0,0,1] if abs(axis[2])<.96 else [0,1,0]);u/=np.linalg.norm(u);v=np.cross(axis,u)
 t=np.linspace(0,2*pi,k+1)[:,None];n=u*np.cos(t)+v*np.sin(t)
 R=top if top!=None else r
 lv=max(2,ceil(np.linalg.norm(d)/.17)+1)
 p=np.vstack([a+d*q+n*(r+q*(R-r)) for q in np.linspace(0,1,lv)])
 mesh(p,np.tile(n,(lv,1)),p[:,[0,2]],faces(k+1,lv),c,m,0,0,0,0)

def tree(x,y,h=3.5):
 collide.append([F,x,y,.28,.28,0])
 rod([x,y,-.04],[x+.085,y,h*.575],.122,'624a33',2,.077,12)
 for i in range(11):
  a=i*2.4; r=h*random.uniform(.1,.295);u=x+r*cos(a);v=y+r*sin(a)
  z=h*(.56+i*.04)
  rod([x+.06,y,h*(.32+.02*i)],[u,v,z],.051,'705739',2,.017)
  for k in range(5):
   ang=k*2.39;ax=u+.355*cos(ang);ay=v+.355*sin(ang);az=z+random.uniform(-.12,.35)
   rod([u,v,z],[ax,ay,az],.017,'755c3a',2,.004,6)
   for j in range(29):
    t=j*2.4;w=random.uniform(.045,.38)
    ball(ax+w*cos(t),ay+w*sin(t),az+random.uniform(-.21,.19),.34,.101,.031,random.choice(['5f712d','889342','6b7d3e','384529','515e2e']),0,t,6,random.uniform(-.3,.82))

def bush(x,y,s=1):
 for i in range(14):
  a=i*2.39
  ball(x+.115*s*cos(a),y+.115*s*sin(a),s*.166,.51*s,.09*s,.039*s,random.choice(['56622d','7f974c','89874d','3f5629']),0,a,6,.45+i*.069)

def lawn(a,b,c,d):
 rect(a,b,c,d,-.052,.052,'728048',3)
 for j in range(0,int((d-c)*2)):
  B((a+b)/2,c+j*.5+.25,.0009,b-a,.499,.002,['76854a','718045'][j%2],3,s=.45)

def bollard(x,y):
 B(x,y,0,.112,.112,.45,iron,0,.012)
 B(x,y,.45,.096,.096,.096,'ffde91',6)
 B(x,y,.546,.117,.117,.034,iron,0)
 L(x,y,.531,.75,.16)

def vehicle(x,y):
 # Compact pearl saloon with tapered body and panoramic glazing
 shell='b9bdba';tyre='17191a';rim='a7a69f'
 collide.append([F,x,y,1.88,4.49,0])
 def profile(rows,c,m,k=36):
  pts=[]
  for z,front,end,r in rows:
   for a in np.linspace(0,2*pi,k+1):
    ox=copysign(abs(cos(a))**.52,cos(a));oy=copysign(abs(sin(a))**.52,sin(a))
    pts.append([ox*r*(1-.052*abs(oy)**3),(front+end)*.5+oy*(end-front)*.5,z])
  p=np.array(pts).reshape(-1,k+1,3)
  U=np.roll(p[:,:k],-1,1)-np.roll(p[:,:k],1,1)
  n=np.cross(U,np.gradient(p[:,:k],axis=0));n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),.0001)
  n=np.concatenate([n,n[:,:1]],axis=1)
  v=p.reshape(-1,3)
  mesh(v,n.reshape(-1,3),v[:,:2],faces(k+1,len(rows)),c,m,0,x,y,0)
 profile([(.16,-2,2,.74),(.209,-2.18,2.146,.856),(.347,-2.262,2.198,.911),(.565,-2.227,2.19,.933),(.739,-2.123,2.231,.918),(.842,-1.64,2.18,.883),(.924,-.966,1.79,.864),(.944,-.766,1.328,.831),(.955,-.71,1.23,.05)],shell,8)
 profile([(.856,-1.333,1.76,.866),(.932,-1.19,1.681,.874),(1.236,-.74,1.186,.783),(1.374,-.464,.913,.73),(1.431,-.298,.743,.664),(1.456,-.06,.538,.52),(1.462,.12,.34,.035)],'1a2933',7)
 B(x,y+.204,1.347,1.411,1.234,.106,shell,8,.052)
 B(x,y+.22,1.443,1.114,.926,.028,'192327',7,.013)
 for j in [-1,1]:
  for k in [-1,1]:
   a=x+j*.859;b=y+k*1.421
   rod([a-j*.094,b,.325],[a+j*.119,b,.325],.354,tyre,0,k=38)
   for q,r,col,m in [(.119,.349,tyre,0),(.126,.256,rim,10),(.133,.223,iron,0),(.151,.077,rim,10)]:
    ball(a+j*q,b,.325,.013,r*2,r*2,col,m,0,32)
   for t in np.arange(10)*pi/5:
    rod([a+j*.147,b+.046*cos(t),.325+.046*sin(t)],[a+j*.143,b+.243*cos(t+.18),.325+.243*sin(t+.18)],.019,rim,10,.011)
  B(x+j*.922,y,.216,.039,2.102,.047,iron,10,.012)
  rod([x+j*.871,y+.18,.912],[x+j*.736,y+.21,1.398],.037,iron)
  rod([x+j*.868,y-1.128,.903],[x+j*.65,y-.394,1.406],.027,shell,8)
  rod([x+j*.855,y+1.555,.9],[x+j*.673,y+.811,1.4],.046,shell,8)
  for k in [-.143,.857]:B(x+j*.922,y+k,.771,.049,.192,.034,rim,10,.011)
  ball(x+j*.974,y-.863,.995,.253,.286,.131,shell,8,0,20)
  B(x+j*.548,y-2.137,.566,.474,.107,.129,'3f4648',7,.044,j*.154)
  B(x+j*.548,y-2.191,.626,.439,.038,.037,'f0f7ff',6,.009,j*.154)
  B(x+j*.531,y+2.174,.655,.512,.092,.145,'912323',8,.038,-j*.205)
  B(x+j*.527,y+2.227,.692,.452,.034,.028,'dc4131',6,.01,-j*.205)
 B(x,y-2.215,.253,.862,.101,.331,tyre,0,.04)
 for j in range(6): B(x,y-2.272,.268+j*.05,.815,.028,.012,slate,10)
 B(x,y+2.221,.413,.487,.034,.153,'c3c1b3',1,.005)

def shower(x,y,r=0):
 b,t=local(x,y,r)
 b(0,0,.014,.749,.671,.044,'aea28f',12,.016)
 b(0,.268,.057,.218,.065,.009,iron,10)
 b(0,.282,1.012,.389,.09,.084,bronze,10,.021)
 cyl(*t(0,.26),1.05,.018,1.163,bronze,10)
 b(0,.084,2.173,.035,.396,.047,bronze,10)
 cyl(*t(0,-.074),2.148,.129,.038,bronze,10)
 b(.329,.102,.058,.017,.442,2.101,'809998',7)
 b(.329,-.119,.058,.029,.029,2.11,bronze,10)

def handle(x,y,z=1.01,r=0):
 b,t=local(x,y,r)
 b(0,0,z,.063,.079,.214,bronze,10,.009)
 b(.062,0,z+.117,.16,.109,.036,bronze,10,.011)

# Project assembly. Keep private source notes out of the web plan.
from pathlib import Path
project=json.loads(Path('../project.json').read_text('utf8'))
levels=project['levels']
if project.get('units')!='m':raise ValueError('Normalize to metres first')
if not levels or levels[0]['z']!=0:raise ValueError('Ground datum must be 0')
checks=[];publicLevels=[];viewIds=[];areas=[]
def require(value,msg):
 if not value:raise ValueError(msg)
def slab(box,z,thick,m=8):
 a,b,c,d=box
 require(c>a and d>b,'Slabs need increasing bounds')
 rect(a,c,b,d,z,thick,tile if m==8 else ivory,m)
def object_at(item):
 kind,x,y,*args=item
 if kind=='box':
  z,w,d,h,color,material,solid,*rotation=args
  B(x,y,z,w,d,h,color,material,.012,radians(rotation[0] if rotation else 0),solid)
 elif kind in ('tree','plant','light','vehicle','bollard','bush','rug','coffee'):
  {'tree':tree,'plant':plant,'light':L,'vehicle':vehicle,'bollard':bollard,'bush':bush,'rug':rug,'coffee':coffee}[kind](x,y,*args)
 else:
  r=radians(args.pop(0))
  if kind=='bed':bedroom(x,y,r,*args)
  elif kind in ('sofa','art','tv','closet','sink','wc','shower'):
   {'sofa':sofa,'art':art,'tv':tv,'closet':closet,'sink':fixture,'wc':wc,'shower':shower}[kind](x,y,r,*args)
  elif kind=='counter':
   w=args[0];b,t=local(x,y,r)
   b(0,0,.035,w,.63,.83,oak,2,.018,solid=True)
   b(0,0,.865,w+.04,.674,.052,ivory,12,.012)
   for i in range(ceil(w/.6)):
    u=w*((i+.5)/ceil(w/.6)-.5)
    b(u,-.323,.09,w/ceil(w/.6)-.015,.034,.754,sage,2,.008)
    b(u,-.36,.72,.226,.024,.028,bronze,10)
  else:raise ValueError('Unknown asset '+kind)
def buildwall(row):
 x,y,u,v,*opts=row
 require((x==u and v>y) or (y==v and u>x),'Use increasing axis-aligned wall coordinates')
 runs,side,th,h=(opts+[[],0,.15,height][len(opts):])
 vertical=x==u; start=y if vertical else x;end=v if vertical else u
 cursor=start;cuts=[]
 for o in runs:
  at,w,k,*a=o
  require(w>.18 and at-w/2>=cursor-.0001 and at+w/2<=end+.0001,'Bad opening '+str(o))
  cursor=at+w/2
  if k=='door':
   require(len(a)>=2 and a[0] in [-1,1] and a[1] in [-1,1] and w>.65,'Specify hinge and swing signs')
   cuts.append(door(at,w,a[0],a[1]*(-1 if vertical else 1),*a[2:]))
  elif k=='slide':
   require(a and a[0] in ['+','-'],'Specify stack side')
   cuts.append(slider(at,w,a[0]))
  elif k=='open':cuts.append(portal(at,w))
  elif k=='window':cuts.append(win(at,w,*a))
  else:raise ValueError('Unknown opening type')
  require(cuts[-1][3]<=h and 0<=cuts[-1][2]<cuts[-1][3],'Check sill and lintel')
 wallrun(vertical,x if vertical else y,start,end,cuts,side,h,th)
def roomcheck(room,lev):
 l,b,r,t=room['rect']
 require(l<r and b<t,'Room bounds')
 measured=[]
 for j,want in enumerate((l,b,r,t)):
  if j in room.get('open',[]):measured.append(want);continue
  edge=[]
  for a,c,d,e,*options in lev['walls']:
   if (j%2==0)!=(a==d):continue
   h=options[2] if len(options)>2 else .15
   p,lo,hi,m,n=(a,c,e,b,t) if a==d else (c,a,d,l,r)
   if min(hi,n)-max(lo,m)>.05:edge.append(p+(.5 if j<2 else -.5)*h)
  require(edge,'Missing edge '+str(room['name']))
  measured.append(min(edge,key=lambda a:abs(a-want)))
  require(abs(measured[-1]-want)<.011,'Wall-face mismatch '+str((room['name'],j,want,measured[-1])))
 width,depth=measured[2]-measured[0],measured[3]-measured[1]
 if 'size' in room:
  require(len(room['size'])==2 and max(abs(s-h) for s,h in zip(room['size'],[width,depth]))<.011,'Source dimensions disagree '+str(room['name']))
 checks.append(dict(room=room['name'],measured=[round(width,4),round(depth,4)],area=round(width*depth,3),open_edges=room.get('open',[]),reference=room.get('source','unverified'),size_verified='size' in room))
 return [round(width,3),round(depth,3)]
for i,lev in enumerate(levels):
 floor(i)
 if i:require(Z>levels[i-1]['z'],'Elevations must increase')
 height=lev['height'];require(2.46<=height<12,'Check wall height')
 for box in lev['slabs']:slab(box,-.18,.18)
 for box in lev.get('roofs',[]):slab(box,height,.18,1)
 for row in lev['walls']:buildwall(row)
 rooms=[]
 for room in lev['rooms']:
  dims=roomcheck(room,lev);a,b,c,d=room['rect']
  if room.get('lit',True):
   L((a+c)/2,(b+d)/2,height-.31,max(1.75,(c-a)*(d-b)*.23),.58)
   cyl((a+c)/2,(b+d)/2,height-.076,.193,.061,'ffe9c9',6)
  if room.get('ceiling'):
   require(abs(height-3.23)<.001,'Adjust authored ceiling to this clear height')
   ceiling((a+c)/2,(b+d)/2,c-a,d-b,room['ceiling'])
  rooms.append(dict(name=room['name'],rect=room['rect'],dims=dims))
 for item in lev.get('items',[]):object_at(item)
 publicLevels.append(dict(name=lev['name'],z=Z,slabs=lev['slabs'],walls=lev['walls'],rooms=rooms))
 for view in lev['views']:
  key,name,x,y,tx,ty,*extra=view
  require(isinstance(key,str) and key and key!='air' and key not in viewIds and hypot(tx-x,ty-y)>.02,'Camera id or target')
  stop(name,i,x,y,tx,ty,radians(extra[0] if extra else -9),extra[1] if len(extra)>1 else 1.59)
  viewIds.append(key)
require(stops,'Add a camera')
stairs=project.get('stairs',[])
for s in stairs:
 i=s['level'];floor(i)
 x,y,u,v=s['axis'];dx=u-x;dy=v-y;length=hypot(dx,dy);w=s['width'];steps=s['steps']
 require((dx==0)!=(dy==0) and w>.65 and steps>=2,'Straight stair axis, clear width, steps')
 rise=levels[i+1]['z']-Z
 require(length/steps>.15 and rise/steps<.27,'Check stair dimensions')
 b,t=local(x,y,atan2(dy,dx))
 for j in range(steps):
  b((j+.5)*length/steps,0,(j+1)*rise/steps-.18,length/steps,w,.18,ivory,12,.007)
 for side in (-1,1):
  v0=side*(w/2-.025)
  rod((*t(0,v0),.93),(*t(length,v0),rise+.93),.035,dark,2)
  for j in range(steps+1):
   cyl(*t(length*j/steps,v0),rise*j/steps,.013,.93,iron,10,k=8)
floor(0)
if not lamps:L(0,0,2.7,2)
bb=np.array([q for l in levels for q in l['slabs']])
box=[float(min(bb[:,0])),float(min(bb[:,1])),float(max(bb[:,2])),float(max(bb[:,3]))]
top=float(max(a[:,2].max() for a in vs))
def public():
 return dict(title=project['title'],language=project.get('language','auto'),languages=project.get('languages',{}),levels=publicLevels,stops=stops,keys=viewIds,blocks=collide,entries=entries,stairs=[{k:s[k] for k in ('level','axis','width','steps')} for s in stairs],box=box,top=top,mirrors=mirrors,baked=os.environ.get('BASIC')!='1')
if __name__=='__main__':
 Path('../dist/plan.json').write_text(json.dumps(public(),ensure_ascii=False),'utf8')
 Path('../measurements.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),'utf8')
