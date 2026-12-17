// Project coordinates are east, depth, elevation in metres.
const vertex=`#version 300 es
precision highp float;
layout(location=0) in vec3 p;
layout(location=1) in vec3 n;
layout(location=2) in vec3 light;
layout(location=3) in vec2 uv;
layout(location=4) in vec3 nocturne;
uniform vec3 origin,fw,rt,up;
uniform vec2 scale;
uniform highp int mode;
uniform highp float phase;
out vec3 ray;
out vec3 N;
out vec3 C;
out vec2 tc;
void main(){
 if(mode<0){
  vec2 q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
  gl_Position=vec4(q,1.,1.);ray=fw+q.x*scale.x*rt+q.y*scale.y*up;
  N=up;C=vec3(1.);tc=q;
 }else{
  ray=p/512.+vec3(0,8,3)-origin;
  float w=dot(fw,ray);
  gl_Position=vec4(dot(rt,ray)/scale.x,dot(up,ray)/scale.y,1.00072*w-.08603,w);
  N=n;C=mix(light*light,nocturne*nocturne,phase)/(127.*127.);tc=uv/1024.;
 }
}`
const fragment=`#version 300 es
precision highp float;
in vec3 ray;
in vec3 N;
in vec3 C;
in vec2 tc;
uniform sampler2D tex,env,mirror;
uniform vec4 plane;
uniform vec2 screen;
uniform int reflection;
uniform highp int mode;
uniform highp float phase;
uniform vec3 origin;
out vec4 outColor;
vec3 displayColor(vec3 c){
 vec3 x=c*mix(.735,.94,phase);return pow(clamp(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0.,1.),vec3(.454545));
}
vec3 sky(vec3 v){
 float k=pow(clamp(v.z*1.25,0.,1.),.52);
 float a=max(dot(v,normalize(vec3(.64,-.84,.77))),0.);
 if(phase>.5)return mix(vec3(.27,.173,.24),vec3(.009,.024,.094),k)+vec3(.29,.142,.053)*pow(max(0.,-v.y),5.)*(1.-k);
 return mix(vec3(1.22,1.35,1.48),vec3(.085,.27,.61),k)+vec3(1,.85,.65)*(1.7*pow(a,14.)+21.*pow(a,700.));
}
void main(){
 vec3 view=normalize(ray);vec3 normal=normalize(N);
 if(mode<0){outColor=vec4(displayColor(sky(view)),1.);return;}
 float dist=dot(plane,vec4(origin+ray,1.));
 if(reflection==1 && dist<.014)discard;
 vec3 c=C;
 if(mode!=0&&mode!=6&&mode!=7&&mode!=9&&mode!=10)c*=texture(tex,tc).rgb*(255./175.);
 vec3 col=displayColor(c);
 float alpha=1.;
 if(mode==7||mode==9||mode==10||mode==8||mode==2){
  vec3 R=reflect(view,normal);
  vec2 st=vec2(.5+atan(R.x,R.y)*.15915494,.5-asin(clamp(R.z,-1.,1.))*.31830989);
  float fres=pow(1.-abs(dot(view,normal)),4.);
  float weight=mode==7?.27:mode==9?.8:mode==10?.31:mode==8?.04:.046;
  vec3 ref=textureLod(env,st,mode==9?0.8:mode==7?1.6:mode==10?3.6:5.).rgb;
  if(mode==9&&reflection==2&&abs(dist)<.036){ref=texture(mirror,gl_FragCoord.xy/screen).rgb;weight=.93;}
  col=mix(col,ref,min(1.,weight+.16*fres));
  if(mode==7)alpha=.28+.18*fres;
 }
 outColor=vec4(col,alpha);
}`
export async function createEngine(gl,asset){
 const program=gl.createProgram()
 for(const [type,source] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){
  const sh=gl.createShader(type);gl.shaderSource(sh,source);gl.compileShader(sh)
  if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh))
  gl.attachShader(program,sh)
 }
 gl.linkProgram(program)
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program))
 gl.useProgram(program)
 const u=Object.fromEntries(['origin','fw','rt','up','scale','mode','phase','tex','env','mirror','plane','screen','reflection'].map(k=>[k,gl.getUniformLocation(program,k)]))
 gl.uniform1i(u.env,1);gl.uniform1i(u.mirror,2)
 const aniso=gl.getExtension('EXT_texture_filter_anisotropic')
 const texture=(im,repeat=true)=>{
  const t=gl.createTexture()
  gl.bindTexture(gl.TEXTURE_2D,t)
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im)
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)
  if(!repeat)gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)
  if(aniso&&repeat)gl.texParameterf(gl.TEXTURE_2D,aniso.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)))
  gl.generateMipmap(gl.TEXTURE_2D);return t
 }
 const textures={},meshes=[]
 const ready=Promise.all([1,2,3,4,5,8,11,12,13].map(async i=>{
  let im=new Image();im.src=asset('t'+i+'.webp');await im.decode()
  textures[i]=texture(im)
 }))
 const groups=window.bounds||await fetch(asset('bounds.json')).then(r=>r.json()).catch(()=>null)
 const file=await fetch(asset('scene.dat'));if(!file.ok)throw Error('geometry')
 let buf=await file.arrayBuffer()
 if(new Uint8Array(buf)[0]===31&&new Uint8Array(buf)[1]===139)buf=await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 let off=0
 for(let i=0;i<14;i++){
  const [nv,count]=new Uint32Array(buf,off,2);off+=8
  const vao=gl.createVertexArray();gl.bindVertexArray(vao)
  for(const [kind,len] of [[gl.ARRAY_BUFFER,20*nv],[gl.ELEMENT_ARRAY_BUFFER,count*4]]){
   gl.bindBuffer(kind,gl.createBuffer());gl.bufferData(kind,new Uint8Array(buf,off,len),gl.STATIC_DRAW);off+=len
  }
  for(const [j,n,t,o] of [[0,3,gl.SHORT,0],[1,3,gl.BYTE,6],[2,3,gl.UNSIGNED_BYTE,9],[3,2,gl.SHORT,12],[4,3,gl.UNSIGNED_BYTE,16]]){
   gl.vertexAttribPointer(j,n,t,false,20,o);gl.enableVertexAttribArray(j)
  }
  if(count)meshes.push({i,count,vao})
 }
 if(off!==buf.byteLength)throw Error('size')
 await ready
 meshes.sort((a,b)=>(a.i===7)-(b.i===7))
 let previous=null,env
 gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL)
 gl.enable(gl.CULL_FACE);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
 if(gl.getError()!==gl.NO_ERROR)throw Error('WebGL resources')
 // Each plane faces into its room. Render the nearest visible mirror from a virtual camera.
 const mirrors=window.plan.mirrors
 const mirror=gl.createTexture(),target=gl.createFramebuffer(),depth=gl.createRenderbuffer()
 let mw=0,mh=0
 function prepare(w,h){
  gl.bindFramebuffer(gl.FRAMEBUFFER,target)
  if(mw===w&&mh===h)return true
  gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,mirror)
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null)
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)
  for(const key of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,key,gl.CLAMP_TO_EDGE)
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,mirror,0)
  gl.bindRenderbuffer(gl.RENDERBUFFER,depth)
  gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT16,w,h)
  gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,depth)
  gl.activeTexture(gl.TEXTURE0)
  if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)return false
  mw=w;mh=h;return true
 }
 return function render(p,yaw,pitch,fov,im,night){
  gl.uniform1f(u.phase,night?1:0)
  const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight
  const [sa,ca,sb,cb]=[Math.sin(yaw),Math.cos(yaw),Math.sin(pitch),Math.cos(pitch)]
  const k=Math.tan(fov/2);gl.uniform2f(u.scale,k*w/h,k)
  gl.uniform2f(u.screen,w,h)
  if(previous!==im){
   gl.activeTexture(gl.TEXTURE1)
   if(env)gl.deleteTexture(env)
   env=texture(im,false);previous=im
   gl.activeTexture(gl.TEXTURE0)
  }
  let best=2.65,plane
  for(const [x,y,z,nx,ny] of mirrors){
   const dx=p.x-x,dy=p.y-y,dz=p.eye-z,d=Math.hypot(dx,dy,dz)
   if(d<best&&dx*nx+dy*ny>.025&&Math.abs(dz)<1.65&&dx*sa*cb+dy*ca*cb+dz*sb<.63){
    best=d;plane=[nx,ny,0,-x*nx-y*ny]
   }
  }
  const draw=(pass,nx=0,ny=0,t=0)=>{
   const basis=(u,x,y,z)=>{const scale=2*(x*nx+y*ny);const v=[x-scale*nx,y-scale*ny,z];gl.uniform3f(u,...v);return v}
   const fw=basis(u.fw,sa*cb,ca*cb,sb),rt=basis(u.rt,ca,-sa,0),up=basis(u.up,-sa*sb,-ca*sb,cb)
   const d=2*(nx*p.x+ny*p.y+t)
   const ox=p.x-d*nx,oy=p.y-d*ny
   gl.uniform3f(u.origin,ox,oy,p.eye)
   const side=(axis,sign,scale)=>fw.map((v,i)=>v*scale+axis[i]*sign)
   const planes=[side(rt,1,k*w/h),side(rt,-1,k*w/h),side(up,1,k),side(up,-1,k)]
   function visible([offset,length,x,y,z,a,b,c]){
    for(const [l,m,n] of planes)if((x-ox)*l+(y-oy)*m+(z-p.eye)*n+a*Math.abs(l)+b*Math.abs(m)+c*Math.abs(n)<0)return false
    return true
   }
   gl.uniform1i(u.reflection,pass)
   gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,pass===2?mirror:textures[1]);gl.activeTexture(gl.TEXTURE0)
   gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
   gl.frontFace(gl.CCW)
  gl.bindTexture(gl.TEXTURE_2D,textures[1]);gl.bindVertexArray(null)
  gl.uniform1i(u.mode,-1);gl.drawArrays(gl.TRIANGLES,0,3)
  if(pass===1)gl.frontFace(gl.CW)
  for(const {i,vao,count} of meshes){
   if(pass===1&&i===9)continue
   if(i===7)gl.enable(gl.BLEND)
   gl.bindVertexArray(vao);gl.uniform1i(u.mode,i)
   gl.bindTexture(gl.TEXTURE_2D,textures[i]||textures[1])
   const chunks=groups?.[i]
   if(!chunks?.length||chunks.at(-1)[0]+chunks.at(-1)[1]!==count){gl.drawElements(gl.TRIANGLES,count,gl.UNSIGNED_INT,0);continue}
   let offset=0,length=0
   for(const chunk of chunks){
    if(visible(chunk)){if(!length)offset=chunk[0];length+=chunk[1]}
    else if(length){gl.drawElements(gl.TRIANGLES,length,gl.UNSIGNED_INT,offset*4);length=0}
   }
   if(length)gl.drawElements(gl.TRIANGLES,length,gl.UNSIGNED_INT,offset*4)
  }
  gl.disable(gl.BLEND)
  }
  let live=false
  if(plane){
   const ratio=Math.min(1,1152/Math.max(w,h))
   gl.uniform4fv(u.plane,plane)
   live=prepare(Math.max(1,Math.round(w*ratio)),Math.max(1,Math.round(h*ratio)))
   if(live){gl.viewport(0,0,mw,mh);draw(1,plane[0],plane[1],plane[3])}
   gl.bindFramebuffer(gl.FRAMEBUFFER,null)
  }
  gl.viewport(0,0,w,h);draw(live?2:0)
 }
}
// Software 360 renderer. Interpolate the projection across small blocks and sample with bilinear filtering.
export function panorama(canvas){
 const ctx=canvas.getContext('2d',{alpha:false})
 let pixels,old,w,h,frame
 return function paint(im,yaw,pitch,fov,moving,quality){
  if(old!==im){
   const c=document.createElement('canvas');w=c.width=im.naturalWidth;h=c.height=im.naturalHeight
   const d=c.getContext('2d',{willReadFrequently:true})
   d.drawImage(im,0,0);pixels=d.getImageData(0,0,w,h).data;old=im;c.width=c.height=1
  }
  const scale=Math.min(devicePixelRatio,Math.sqrt((moving?515000:quality?3850000:1260000)/(innerWidth*innerHeight)))
  const W=Math.floor(innerWidth*scale),H=Math.floor(innerHeight*scale)
  if(W!==canvas.width||H!==canvas.height||!frame){canvas.width=W;canvas.height=H;frame=ctx.createImageData(W,H)}
  const out=frame.data,tan=Math.tan(fov*.5)*2/H,cp=Math.cos(pitch),sp=Math.sin(pitch),mid=(.5+yaw/(2*Math.PI))*w
  for(let y=0,o=0;y<H;y++){
   const s=(H/2-y-.5)*tan,z=sp+s*cp,r=cp-s*sp
   for(let x=0;x<W;x++,o+=4){
    const a=(x-W/2+.5)*tan
    const u=mid+w*Math.atan2(a,r)/(2*Math.PI),v=Math.max(0,Math.min(h-1.001,h*(.5-Math.atan2(z,Math.sqrt(r*r+a*a))/Math.PI)))
    const ix=Math.floor(u),iy=v|0,left=ix&(w-1),p=(iy*w+left)*4
    if(moving){out[o]=pixels[p];out[o+1]=pixels[p+1];out[o+2]=pixels[p+2]}
    else{
     const t=u-ix,b=v-iy,q=left===w-1?p-4*(w-1):p+4,row=4*w
     for(let k=0;k<3;k++)out[o+k]=(pixels[p+k]*(1-t)+pixels[q+k]*t)*(1-b)+(pixels[p+k+row]*(1-t)+pixels[q+k+row]*t)*b
    }
    out[o+3]=255
   }
  }
  ctx.putImageData(frame,0,0)
 }
}
