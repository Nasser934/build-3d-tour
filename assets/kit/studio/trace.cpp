#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std;
using P=void*;
extern "C" {
P rtcNewDevice(const char*);P rtcNewScene(P);P rtcNewGeometry(P,unsigned);
void rtcSetSharedGeometryBuffer(P,int,unsigned,int,const void*,size_t,size_t,size_t);
void rtcCommitGeometry(P); unsigned rtcAttachGeometry(P,P);void rtcCommitScene(P);void rtcIntersect1(P,P,P);void rtcOccluded1(P,P,P);int rtcGetDeviceError(P);
}
struct V {
 float x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float f)const{return {x*f,y*f,z*f};}
 V operator*(V b)const{return {x*b.x,y*b.y,z*b.z};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V norm()const{return *this*(1/sqrtf(max(.000000001f,dot(*this))));}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
struct alignas(16) Ray{V p;float near;V d;float t;float far;unsigned mask,id,flags;};
struct alignas(16) Hit{Ray r; V ng;float u,v;unsigned prim,gid,extra[32];};
struct Face{int a,b,c;};
struct Vert{V pos,n,col;float u,v,m;};
struct Light{V pos,rgb;float radius;};
P scene; Vert*vs;Face*fs;V*L;
extern "C" int init(Vert*v,int nv,Face*f,int nf,V*l){
 vs=v;fs=f;L=l;P dev=rtcNewDevice(nullptr);scene=rtcNewScene(dev);P geom=rtcNewGeometry(dev,0);
 rtcSetSharedGeometryBuffer(geom,1,0,0x9003,v,0,sizeof(Vert),nv);
 rtcSetSharedGeometryBuffer(geom,0,0,0x5003,f,0,sizeof(Face),nf);
 rtcCommitGeometry(geom);rtcAttachGeometry(scene,geom);rtcCommitScene(scene); return rtcGetDeviceError(dev);
}
inline float hit(V p,V d,float end,Hit &h){
 h.r={p,.001f,d,0,end,~0u,0,0};h.gid=~0u;rtcIntersect1(scene,&h,nullptr);return h.r.far;
}
inline bool blocked(V p,V d,float end){
 Ray r={p,.001f,d,0,end,~0u,0,0};rtcOccluded1(scene,&r,nullptr);return r.far<0;
}
static bool night=false;
extern "C" void dusk(int v){night=v;}
static V sun=V{.64,-.84,.77}.norm();
inline float sat(float a){return max(0.f,min(1.f,a));}
inline float rand1(unsigned &s){s^=s<<13;s^=s>>17;s^=s<<5;return s*(1.f/4294967296.f);}
extern "C" void bake(int count,int rays,Light*lamps,int nl){
 #pragma omp parallel for schedule(dynamic,128) num_threads(8)
 for(int i=0;i<count;i++){
  Vert v=vs[i];V n=v.n,p=v.pos+n*.003f;
  if(v.m==6){L[i]={2.9f,2.5f,2.f};continue;}
  V a=(abs(n.z)<.91?V{0,0,1}:V{1,0,0}).cross(n).norm(),b=n.cross(a);unsigned seed=i*32549713u+452;
  float ao=0,sky=0,bleed=0;V bounce={};
  float angle=rand1(seed)*6.2831853f;
  for(int j=0;j<rays;j++){
    float u=(j+.5f)/rays,phi=j*2.3999632f+angle;V d=n*sqrtf(u)+(a*cosf(phi)+b*sinf(phi))*sqrtf(1-u);
    Hit h;float t=hit(p,d,35,h);ao+=t/(t+.36f);
    if(h.gid==~0u){sky+=.45f+.55f*max(0.f,d.z);continue;}
    V np=h.ng.norm();float cosi=np.dot(sun);
    if(cosi>.001f && !blocked(p+d*t+np*.003f,sun,35))bounce=bounce+vs[fs[h.prim].a].col*cosi;
  }
  ao/=rays;sky/=rays;bounce=bounce*(1.f/rays);
  float occ=.055f+.945f*powf(ao,1.85f);
  V light=V{.32,.293,.267}*occ+V{.38,.62,1.02}*sky+bounce*V{1.08,.92,.77};
  float direct=max(0.f,sun.dot(n));
  if(night)light=V{.046,.063,.125}*occ+V{.033,.102,.32}*sky;
  if(!night && direct>0){
    float vis=0;
    for(int k=0;k<5;k++)if(!blocked(p,sun+V{rand1(seed)-.5f,rand1(seed)-.5f,rand1(seed)-.5f}*.018f,40))vis+=.2f;
    light=light+V{2.55,2.14,1.64}*(vis*direct);
  }
  for(int l=0;l<nl;l++){
    Light q=lamps[l];V d=q.pos-p;float r=d.dot(d);if(r>25||d.dot(n)<-.05)continue;
    float visibility=0; int kmax=6;
    for(int k=0;k<kmax;k++){
      V j=d+V{rand1(seed)-.5f,rand1(seed)-.5f,rand1(seed)-.5f}*q.radius;
      if(!blocked(p,j,.998f))visibility+=max(0.f,n.dot(j.norm()));
    }
    light=light+q.rgb*(night?1.48f:.79f)*(visibility*(1-r/25)/kmax/(.34f+r));
  }
  L[i]=light;
 }
}
inline V skycolor(V d){
 float k=powf(sat(d.z*1.25f),.52f);if(night)return V{.27,.173,.24}*(1-k)+V{.009,.024,.094}*k+V{.29,.142,.053}*powf(max(0.f,-d.y),5)*(1-k);return V{1.22,1.35,1.48}*(1-k)+V{.085,.27,.61}*k+V{1,.85,.65}*(1.7f*powf(sat(d.dot(sun)),14.f)+21*powf(sat(d.dot(sun)),700));
}
inline float tone(float x){return sat(x*(2.51f*x+.03f)/(x*(2.43f*x+.59f)+.14f));}
unsigned char* tex;
V trace(V p,V d,int reflect=1){
 Hit h;float t=hit(p,d,110,h);if(h.gid==~0u)return skycolor(d);
 Face f=fs[h.prim];Vert a=vs[f.a],b=vs[f.b],c=vs[f.c];float x=1-h.u-h.v,y=h.u,z=h.v;
 V n=(a.n*x+b.n*y+c.n*z).norm();V col=(L[f.a]*x+L[f.b]*y+L[f.c]*z)*a.col; int m=a.m;
 if(m>0&&m!=6&&m!=7){
   int i=int(floorf((a.u*x+b.u*y+c.u*z)*1024))&1023,j=int(floorf((a.v*x+b.v*y+c.v*z)*1024))&1023;
   auto q=tex+3*((m*1024+j)*1024+i);col=col*V{q[0]/175.f,q[1]/175.f,q[2]/175.f};
 }
 if(m==7&&reflect){
  V r=d-n*(2*d.dot(n));
  return trace(p+d*(t+.028f/max(.06f,abs(d.dot(n)))),d,0)*.73f+trace(p+d*t+r*.004f,r,0)*.20f+col*.07f;
 }
 if(reflect&&(m==7||m==8||m==9||m==2||m==10)){
  float k=m==7?.27f:m==8?.035f:m==9?.78f:m==10?.34f:.055f;
  float fres=powf(1-abs(d.dot(n)),4.f);V r=d-n*(2*d.dot(n));
  V reflected=trace(p+d*t+r*.005f,r,0);
  col=col*(1-k)+reflected*((k+fres*.19f)*(m==7?.67f:1.f));
 }
 return col;
}
extern "C" void render(unsigned char*out,unsigned char*textures,int W,int H,V p,float yaw,float pitch,float fov,int ss){
 tex=textures;
 #pragma omp parallel for schedule(dynamic,4) num_threads(8)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
 V sum={};
 for(int u=0;u<ss;u++)for(int v=0;v<ss;v++){
  float sx=(i+(u+.5f)/ss)/W-.5f,sy=.5f-(j+(v+.5f)/ss)/H;
  V d;if(fov==0){float a=sx*6.2831853,b=sy*3.14159265;d={sinf(a)*cosf(b),cosf(a)*cosf(b),sinf(b)};}
  else{float r=2*tanf(fov*.5f);float fw=cosf(pitch)-sy*r*sinf(pitch);
   d=V{sinf(yaw)*fw+cosf(yaw)*sx*r*W/H,cosf(yaw)*fw-sinf(yaw)*sx*r*W/H,sinf(pitch)+sy*r*cosf(pitch)}.norm();}
  sum=sum+trace(p,d);
 }
 sum=sum*((night?.94f:.735f)/(ss*ss));auto q=out+3*(j*W+i);
 q[0]=255*powf(tone(sum.x),.4545f);q[1]=255*powf(tone(sum.y),.4545f);q[2]=255*powf(tone(sum.z),.4545f);
 }
}
