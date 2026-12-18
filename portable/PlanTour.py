#!/usr/bin/env python3
"""PlanTour portable toolkit. Python 3.11+.

An AI agent reads the source drawings and writes a metric project model.
Run init to inspect the code, example and field descriptions in a new folder.
The build command expects a reviewed JSON model. It never uploads files.
For a new project start with the companion English playbook.
"""
import argparse,subprocess,sys,tempfile
from pathlib import Path

def unpack(root):
    root.mkdir(parents=True,exist_ok=False)
    for rel,source in FILES.items():
        path=root/rel
        if not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(rel)
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('x',encoding='utf8',newline='') as f:
            f.write(source)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('init',help='Extract editable sources and reference notes').add_argument('folder',type=Path)
    sub.add_parser('test',help='Run geometric regressions')
    survey=sub.add_parser('survey',help='Collect evidence for AI review')
    survey.add_argument('folder',type=Path)
    survey.add_argument('files',nargs='+',type=Path)
    for kind in ('demo','build'):
        b=sub.add_parser(kind,help='Render the example' if kind=='demo' else 'Render a reviewed model')
        if kind=='build':b.add_argument('model',type=Path)
        b.add_argument('out',type=Path)
        b.add_argument('--quality',choices=['basic','check','draft','final'],default='draft')
        b.add_argument('--language',default=None)
    a=p.parse_args()
    if a.command=='init':
        unpack(a.folder)
        print('Read',a.folder/'references/model.md')
        return
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/'kit'
        unpack(root)
        if a.command=='survey':args=['survey.py',a.folder,*a.files]
        elif a.command=='test':args=['test.py']
        else:
            model=root/'assets/example.json' if a.command=='demo' else a.model
            args=['build.py',model,a.out,'--quality',a.quality,'--offline']
            if a.language:args+=['--language',a.language]
        raise SystemExit(subprocess.call([sys.executable,root/'scripts'/args[0],*args[1:]]))

# All sources below are plain text. Use init to read and edit them individually.
FILES = {
    'SECURITY.md': (
        '# Security and privacy\n'
        '\n'
        'Use a clean virtual environment with CPython 3.11 or newer and Node.js 20 or newer. Install with `python -m pip install --require-hashes -r requirements.txt`. The lock covers direct and transitive Python packages. pip selects a compatible binary wheel and checks its SHA-256 digest. If no wheel matches, choose a supported interpreter and operating system. Keep native tools and system libraries updated separately.\n'
        '\n'
        'Keep drawings, credentials and build results outside the repository. Generated folders contain a local ignore rule. Git ignores affect untracked files only. Review staged files and avoid forced additions. A published tour discloses room shapes, camera positions and paths. Share only reviewed demos.\n'
        '\n'
        'Before a release, enable email privacy and push protection in GitHub settings. Use the exact GitHub noreply address from your account settings for local commits. Verify author and committer with `git log -1 --format="%ae %ce"` before pushing. Check any third-party integration separately.\n'
        '\n'
        '## Maintainers\n'
        '\n'
        '1. Resolve in a clean workspace using `uv pip compile --universal --python-version 3.11 --generate-hashes --no-header requirements.in -o candidate.txt`. Preserve the two pip security options when replacing the lock body. Inspect package names, markers, wheels and advisories.\n'
        '2. Install the lock in each supported environment. Run `python -m pip check`, `pip-audit -r requirements.txt` from a separate audit environment, `python scripts/test.py` and the example build. Test ignored paths with `python scripts/check_privacy.py` in the repository.\n'
        '3. Refresh embedded files, the installable ZIP and checksums with `python scripts/package_skill.py` from the repository root. Confirm the manifest from a clean checkout with `sha256sum -c SHA256SUMS.txt` on Linux. The manifest intentionally excludes itself. Digests verify integrity relative to a trusted revision.\n'
    ),
    'assets/example.json': (
        '{\n'
        ' "title":{"en":"Courtyard House","ar":"بيت الفناء"},"units":"m","language":"auto",\n'
        ' "notes":["Synthetic demonstration. Wall thickness 150 mm. Furniture and elevation are design proposals."],\n'
        ' "stairs":[{"level":0,"axis":[7.85,1.35,7.85,5.6],"width":1.2,"steps":18}],\n'
        ' "levels":[\n'
        ' {"name":{"en":"Ground","ar":"الأرضي"},"z":0,"height":3.23,\n'
        ' "slabs":[[0,0,9,7],[-2,-5,11,0]],\n'
        ' "walls":[[0,0,9,0,[[2.4,1.2,"door",-1,1,"white"],[5.97,1.5,"window"]],-1],\n'
        ' [0,7,9,7,[[2.15,2.05,"window"]],1],[0,0,0,7,[[4.1,1.6,"window"]],-1],[9,0,9,7,[],1],\n'
        ' [4.5,0,4.5,7,[[2.2,1.05,"door",-1,1]]]],\n'
        ' "rooms":[{"name":{"en":"Lounge","ar":"الصالة"},"rect":[0.075,0.075,4.425,6.925],"size":[4.35,6.85],"source":"Demo A","ceiling":"ring"},\n'
        ' {"name":{"en":"Hall","ar":"الردهة"},"rect":[4.575,0.075,8.925,6.925],"size":[4.35,6.85],"source":"Demo A"}],\n'
        ' "items":[["sofa",2.25,6.26,0,3.25],["coffee",2.3,4.5],["rug",2.22,4.77,3.5,2.55],["plant",0.71,5.4],["art",2.2,6.86,0,1.7],["counter",5.94,6.55,0,2.3],["tree",-1.05,-1.5,3.8],["bollard",1.44,-1.4],["bollard",3.39,-1.4],["vehicle",7.32,-2.56]],\n'
        ' "views":[["entry",{"en":"Entrance","ar":"المدخل"},1.45,-4.62,3.63,1.7,18],["sitting",{"en":"Lounge","ar":"الصالة"},2.76,1.38,1.88,5.45],["hall",{"en":"Hall","ar":"الردهة"},6.09,0.83,7.6,4.3,7]]},\n'
        ' {"name":{"en":"Upper","ar":"الأول"},"z":3.41,"height":3.12,\n'
        ' "slabs":[[0,0,9,1.35],[0,1.35,7.25,5.6],[8.45,1.35,9,5.6],[0,5.6,9,7]],\n'
        ' "roofs":[[4.5,0,9,7]],\n'
        ' "walls":[[0,0,4.5,0,[],-1,0.15,1.08],[0,0,0,7,[],-1,0.15,1.08],[0,7,4.5,7,[],1,0.15,1.08],[4.5,0,9,0,[[5.95,1.75,"window"]],-1],[9,0,9,7,[],1],[4.5,7,9,7,[],1],[4.5,0,4.5,7,[[3.76,1.92,"slide","+"]],-1]],\n'
        ' "rooms":[{"name":{"en":"Terrace","ar":"الشرفة"},"rect":[0.075,0.075,4.425,6.925],"size":[4.35,6.85],"source":"Demo B","lit":false},{"name":{"en":"Landing","ar":"بسطة الدرج"},"rect":[4.575,0.075,7.25,6.925],"open":[2],"source":"Demo B"}],\n'
        ' "items":[["sofa",2.16,1,180,2.4],["plant",0.65,5.9],["plant",3.7,6.2],["light",2.3,1.2,2.32,2.7]],\n'
        ' "views":[["up",{"en":"Landing","ar":"بسطة الدرج"},6.52,5.86,4.5,3.3],["outside",{"en":"Terrace","ar":"الشرفة"},3.45,4.78,1.75,1.34]]}\n'
        ' ]}\n'
    ),
    'assets/kit/dist/engine.mjs': (
        '// Project coordinates are east, depth, elevation in metres.\n'
        'const vertex=`#version 300 es\n'
        'precision highp float;\n'
        'layout(location=0) in vec3 p;\n'
        'layout(location=1) in vec3 n;\n'
        'layout(location=2) in vec3 light;\n'
        'layout(location=3) in vec2 uv;\n'
        'layout(location=4) in vec3 nocturne;\n'
        'uniform vec3 origin,fw,rt,up;\n'
        'uniform vec2 scale;\n'
        'uniform highp int mode;\n'
        'uniform highp float phase;\n'
        'out vec3 ray;\n'
        'out vec3 N;\n'
        'out vec3 C;\n'
        'out vec2 tc;\n'
        'void main(){\n'
        ' if(mode<0){\n'
        '  vec2 q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);\n'
        '  gl_Position=vec4(q,1.,1.);ray=fw+q.x*scale.x*rt+q.y*scale.y*up;\n'
        '  N=up;C=vec3(1.);tc=q;\n'
        ' }else{\n'
        '  ray=p/512.+vec3(0,8,3)-origin;\n'
        '  float w=dot(fw,ray);\n'
        '  gl_Position=vec4(dot(rt,ray)/scale.x,dot(up,ray)/scale.y,1.00072*w-.08603,w);\n'
        '  N=n;C=mix(light*light,nocturne*nocturne,phase)/(127.*127.);tc=uv/1024.;\n'
        ' }\n'
        '}`\n'
        'const fragment=`#version 300 es\n'
        'precision highp float;\n'
        'in vec3 ray;\n'
        'in vec3 N;\n'
        'in vec3 C;\n'
        'in vec2 tc;\n'
        'uniform sampler2D tex,env,mirror;\n'
        'uniform vec4 plane;\n'
        'uniform vec2 screen;\n'
        'uniform int reflection;\n'
        'uniform highp int mode;\n'
        'uniform highp float phase;\n'
        'uniform vec3 origin;\n'
        'out vec4 outColor;\n'
        'vec3 displayColor(vec3 c){\n'
        ' vec3 x=c*mix(.735,.94,phase);return pow(clamp(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0.,1.),vec3(.454545));\n'
        '}\n'
        'vec3 sky(vec3 v){\n'
        ' float k=pow(clamp(v.z*1.25,0.,1.),.52);\n'
        ' float a=max(dot(v,normalize(vec3(.64,-.84,.77))),0.);\n'
        ' if(phase>.5)return mix(vec3(.27,.173,.24),vec3(.009,.024,.094),k)+vec3(.29,.142,.053)*pow(max(0.,-v.y),5.)*(1.-k);\n'
        ' return mix(vec3(1.22,1.35,1.48),vec3(.085,.27,.61),k)+vec3(1,.85,.65)*(1.7*pow(a,14.)+21.*pow(a,700.));\n'
        '}\n'
        'void main(){\n'
        ' vec3 view=normalize(ray);vec3 normal=normalize(N);\n'
        ' if(mode<0){outColor=vec4(displayColor(sky(view)),1.);return;}\n'
        ' float dist=dot(plane,vec4(origin+ray,1.));\n'
        ' if(reflection==1 && dist<.014)discard;\n'
        ' vec3 c=C;\n'
        ' if(mode!=0&&mode!=6&&mode!=7&&mode!=9&&mode!=10)c*=texture(tex,tc).rgb*(255./175.);\n'
        ' vec3 col=displayColor(c);\n'
        ' float alpha=1.;\n'
        ' if(mode==7||mode==9||mode==10||mode==8||mode==2){\n'
        '  vec3 R=reflect(view,normal);\n'
        '  vec2 st=vec2(.5+atan(R.x,R.y)*.15915494,.5-asin(clamp(R.z,-1.,1.))*.31830989);\n'
        '  float fres=pow(1.-abs(dot(view,normal)),4.);\n'
        '  float weight=mode==7?.27:mode==9?.8:mode==10?.31:mode==8?.04:.046;\n'
        '  vec3 ref=textureLod(env,st,mode==9?0.8:mode==7?1.6:mode==10?3.6:5.).rgb;\n'
        '  if(mode==9&&reflection==2&&abs(dist)<.036){ref=texture(mirror,gl_FragCoord.xy/screen).rgb;weight=.93;}\n'
        '  col=mix(col,ref,min(1.,weight+.16*fres));\n'
        '  if(mode==7)alpha=.28+.18*fres;\n'
        ' }\n'
        ' outColor=vec4(col,alpha);\n'
        '}`\n'
        'export async function createEngine(gl,asset){\n'
        ' const program=gl.createProgram()\n'
        ' for(const [type,source] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fragment]]){\n'
        '  const sh=gl.createShader(type);gl.shaderSource(sh,source);gl.compileShader(sh)\n'
        '  if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh))\n'
        '  gl.attachShader(program,sh)\n'
        ' }\n'
        ' gl.linkProgram(program)\n'
        ' if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program))\n'
        ' gl.useProgram(program)\n'
        " const u=Object.fromEntries(['origin','fw','rt','up','scale','mode','phase','tex','env','mirror','plane','screen','reflection'].map(k=>[k,gl.getUniformLocation(program,k)]))\n"
        ' gl.uniform1i(u.env,1);gl.uniform1i(u.mirror,2)\n'
        " const aniso=gl.getExtension('EXT_texture_filter_anisotropic')\n"
        ' const texture=(im,repeat=true)=>{\n'
        '  const t=gl.createTexture()\n'
        '  gl.bindTexture(gl.TEXTURE_2D,t)\n'
        '  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im)\n'
        '  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)\n'
        '  if(!repeat)gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)\n'
        '  if(aniso&&repeat)gl.texParameterf(gl.TEXTURE_2D,aniso.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)))\n'
        '  gl.generateMipmap(gl.TEXTURE_2D);return t\n'
        ' }\n'
        ' const textures={},meshes=[]\n'
        ' const ready=Promise.all([1,2,3,4,5,8,11,12,13].map(async i=>{\n'
        "  let im=new Image();im.src=asset('t'+i+'.webp');await im.decode()\n"
        '  textures[i]=texture(im)\n'
        ' }))\n'
        " const groups=window.bounds||await fetch(asset('bounds.json')).then(r=>r.json()).catch(()=>null)\n"
        " const file=await fetch(asset('scene.dat'));if(!file.ok)throw Error('geometry')\n"
        ' let buf=await file.arrayBuffer()\n'
        " if(new Uint8Array(buf)[0]===31&&new Uint8Array(buf)[1]===139)buf=await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()\n"
        ' let off=0\n'
        ' for(let i=0;i<14;i++){\n'
        '  const [nv,count]=new Uint32Array(buf,off,2);off+=8\n'
        '  const vao=gl.createVertexArray();gl.bindVertexArray(vao)\n'
        '  for(const [kind,len] of [[gl.ARRAY_BUFFER,20*nv],[gl.ELEMENT_ARRAY_BUFFER,count*4]]){\n'
        '   gl.bindBuffer(kind,gl.createBuffer());gl.bufferData(kind,new Uint8Array(buf,off,len),gl.STATIC_DRAW);off+=len\n'
        '  }\n'
        '  for(const [j,n,t,o] of [[0,3,gl.SHORT,0],[1,3,gl.BYTE,6],[2,3,gl.UNSIGNED_BYTE,9],[3,2,gl.SHORT,12],[4,3,gl.UNSIGNED_BYTE,16]]){\n'
        '   gl.vertexAttribPointer(j,n,t,false,20,o);gl.enableVertexAttribArray(j)\n'
        '  }\n'
        '  if(count)meshes.push({i,count,vao})\n'
        ' }\n'
        " if(off!==buf.byteLength)throw Error('size')\n"
        ' await ready\n'
        ' meshes.sort((a,b)=>(a.i===7)-(b.i===7))\n'
        ' let previous=null,env\n'
        ' gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL)\n'
        ' gl.enable(gl.CULL_FACE);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)\n'
        " if(gl.getError()!==gl.NO_ERROR)throw Error('WebGL resources')\n"
        ' // Each plane faces into its room. Render the nearest visible mirror from a virtual camera.\n'
        ' const mirrors=window.plan.mirrors\n'
        ' const mirror=gl.createTexture(),target=gl.createFramebuffer(),depth=gl.createRenderbuffer()\n'
        ' let mw=0,mh=0\n'
        ' function prepare(w,h){\n'
        '  gl.bindFramebuffer(gl.FRAMEBUFFER,target)\n'
        '  if(mw===w&&mh===h)return true\n'
        '  gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,mirror)\n'
        '  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null)\n'
        '  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)\n'
        '  for(const key of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,key,gl.CLAMP_TO_EDGE)\n'
        '  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,mirror,0)\n'
        '  gl.bindRenderbuffer(gl.RENDERBUFFER,depth)\n'
        '  gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT16,w,h)\n'
        '  gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,depth)\n'
        '  gl.activeTexture(gl.TEXTURE0)\n'
        '  if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)return false\n'
        '  mw=w;mh=h;return true\n'
        ' }\n'
        ' return function render(p,yaw,pitch,fov,im,night){\n'
        '  gl.uniform1f(u.phase,night?1:0)\n'
        '  const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight\n'
        '  const [sa,ca,sb,cb]=[Math.sin(yaw),Math.cos(yaw),Math.sin(pitch),Math.cos(pitch)]\n'
        '  const k=Math.tan(fov/2);gl.uniform2f(u.scale,k*w/h,k)\n'
        '  gl.uniform2f(u.screen,w,h)\n'
        '  if(previous!==im){\n'
        '   gl.activeTexture(gl.TEXTURE1)\n'
        '   if(env)gl.deleteTexture(env)\n'
        '   env=texture(im,false);previous=im\n'
        '   gl.activeTexture(gl.TEXTURE0)\n'
        '  }\n'
        '  let best=2.65,plane\n'
        '  for(const [x,y,z,nx,ny] of mirrors){\n'
        '   const dx=p.x-x,dy=p.y-y,dz=p.eye-z,d=Math.hypot(dx,dy,dz)\n'
        '   if(d<best&&dx*nx+dy*ny>.025&&Math.abs(dz)<1.65&&dx*sa*cb+dy*ca*cb+dz*sb<.63){\n'
        '    best=d;plane=[nx,ny,0,-x*nx-y*ny]\n'
        '   }\n'
        '  }\n'
        '  const draw=(pass,nx=0,ny=0,t=0)=>{\n'
        '   const basis=(u,x,y,z)=>{const scale=2*(x*nx+y*ny);const v=[x-scale*nx,y-scale*ny,z];gl.uniform3f(u,...v);return v}\n'
        '   const fw=basis(u.fw,sa*cb,ca*cb,sb),rt=basis(u.rt,ca,-sa,0),up=basis(u.up,-sa*sb,-ca*sb,cb)\n'
        '   const d=2*(nx*p.x+ny*p.y+t)\n'
        '   const ox=p.x-d*nx,oy=p.y-d*ny\n'
        '   gl.uniform3f(u.origin,ox,oy,p.eye)\n'
        '   const side=(axis,sign,scale)=>fw.map((v,i)=>v*scale+axis[i]*sign)\n'
        '   const planes=[side(rt,1,k*w/h),side(rt,-1,k*w/h),side(up,1,k),side(up,-1,k)]\n'
        '   function visible([offset,length,x,y,z,a,b,c]){\n'
        '    for(const [l,m,n] of planes)if((x-ox)*l+(y-oy)*m+(z-p.eye)*n+a*Math.abs(l)+b*Math.abs(m)+c*Math.abs(n)<0)return false\n'
        '    return true\n'
        '   }\n'
        '   gl.uniform1i(u.reflection,pass)\n'
        '   gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,pass===2?mirror:textures[1]);gl.activeTexture(gl.TEXTURE0)\n'
        '   gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)\n'
        '   gl.frontFace(gl.CCW)\n'
        '  gl.bindTexture(gl.TEXTURE_2D,textures[1]);gl.bindVertexArray(null)\n'
        '  gl.uniform1i(u.mode,-1);gl.drawArrays(gl.TRIANGLES,0,3)\n'
        '  if(pass===1)gl.frontFace(gl.CW)\n'
        '  for(const {i,vao,count} of meshes){\n'
        '   if(pass===1&&i===9)continue\n'
        '   if(i===7)gl.enable(gl.BLEND)\n'
        '   gl.bindVertexArray(vao);gl.uniform1i(u.mode,i)\n'
        '   gl.bindTexture(gl.TEXTURE_2D,textures[i]||textures[1])\n'
        '   const chunks=groups?.[i]\n'
        '   if(!chunks?.length||chunks.at(-1)[0]+chunks.at(-1)[1]!==count){gl.drawElements(gl.TRIANGLES,count,gl.UNSIGNED_INT,0);continue}\n'
        '   let offset=0,length=0\n'
        '   for(const chunk of chunks){\n'
        '    if(visible(chunk)){if(!length)offset=chunk[0];length+=chunk[1]}\n'
        '    else if(length){gl.drawElements(gl.TRIANGLES,length,gl.UNSIGNED_INT,offset*4);length=0}\n'
        '   }\n'
        '   if(length)gl.drawElements(gl.TRIANGLES,length,gl.UNSIGNED_INT,offset*4)\n'
        '  }\n'
        '  gl.disable(gl.BLEND)\n'
        '  }\n'
        '  let live=false\n'
        '  if(plane){\n'
        '   const ratio=Math.min(1,1152/Math.max(w,h))\n'
        '   gl.uniform4fv(u.plane,plane)\n'
        '   live=prepare(Math.max(1,Math.round(w*ratio)),Math.max(1,Math.round(h*ratio)))\n'
        '   if(live){gl.viewport(0,0,mw,mh);draw(1,plane[0],plane[1],plane[3])}\n'
        '   gl.bindFramebuffer(gl.FRAMEBUFFER,null)\n'
        '  }\n'
        '  gl.viewport(0,0,w,h);draw(live?2:0)\n'
        ' }\n'
        '}\n'
        '// Software 360 renderer. Interpolate the projection across small blocks and sample with bilinear filtering.\n'
        'export function panorama(canvas){\n'
        " const ctx=canvas.getContext('2d',{alpha:false})\n"
        ' let pixels,old,w,h,frame\n'
        ' return function paint(im,yaw,pitch,fov,moving,quality){\n'
        '  if(old!==im){\n'
        "   const c=document.createElement('canvas');w=c.width=im.naturalWidth;h=c.height=im.naturalHeight\n"
        "   const d=c.getContext('2d',{willReadFrequently:true})\n"
        '   d.drawImage(im,0,0);pixels=d.getImageData(0,0,w,h).data;old=im;c.width=c.height=1\n'
        '  }\n'
        '  const scale=Math.min(devicePixelRatio,Math.sqrt((moving?515000:quality?3850000:1260000)/(innerWidth*innerHeight)))\n'
        '  const W=Math.floor(innerWidth*scale),H=Math.floor(innerHeight*scale)\n'
        '  if(W!==canvas.width||H!==canvas.height||!frame){canvas.width=W;canvas.height=H;frame=ctx.createImageData(W,H)}\n'
        '  const out=frame.data,tan=Math.tan(fov*.5)*2/H,cp=Math.cos(pitch),sp=Math.sin(pitch),mid=(.5+yaw/(2*Math.PI))*w\n'
        '  for(let y=0,o=0;y<H;y++){\n'
        '   const s=(H/2-y-.5)*tan,z=sp+s*cp,r=cp-s*sp\n'
        '   for(let x=0;x<W;x++,o+=4){\n'
        '    const a=(x-W/2+.5)*tan\n'
        '    const u=mid+w*Math.atan2(a,r)/(2*Math.PI),v=Math.max(0,Math.min(h-1.001,h*(.5-Math.atan2(z,Math.sqrt(r*r+a*a))/Math.PI)))\n'
        '    const ix=Math.floor(u),iy=v|0,left=ix&(w-1),p=(iy*w+left)*4\n'
        '    if(moving){out[o]=pixels[p];out[o+1]=pixels[p+1];out[o+2]=pixels[p+2]}\n'
        '    else{\n'
        '     const t=u-ix,b=v-iy,q=left===w-1?p-4*(w-1):p+4,row=4*w\n'
        '     for(let k=0;k<3;k++)out[o+k]=(pixels[p+k]*(1-t)+pixels[q+k]*t)*(1-b)+(pixels[p+k+row]*(1-t)+pixels[q+k+row]*t)*b\n'
        '    }\n'
        '    out[o+3]=255\n'
        '   }\n'
        '  }\n'
        '  ctx.putImageData(frame,0,0)\n'
        ' }\n'
        '}\n'
    ),
    'assets/kit/dist/flight.mjs': (
        'const limit=(v,a,b)=>Math.min(b,Math.max(a,v))\n'
        '// Canvas renderer for devices without a WebGL 2 context. Vertices carry day and night radiance.\n'
        'export async function createFlightCanvas(canvas,asset){\n'
        " const res=await fetch(asset('flight.bin'))\n"
        " if(!res.ok)throw Error('Aerial mesh unavailable')\n"
        ' const buf=await res.arrayBuffer(),[n,tris]=new Uint32Array(buf,0,2)\n'
        " if(buf.byteLength!==8+n*12+12*tris)throw Error('Invalid aerial mesh')\n"
        ' const v=new Int16Array(buf,8,n*6),colors=new Uint8Array(buf,8,n*12),faces=new Uint32Array(buf,8+n*12)\n'
        ' const x=new Float32Array(n),y=new Float32Array(n),z=new Float32Array(n)\n'
        " const ctx=canvas.getContext('2d',{alpha:false})\n"
        ' let frame,depth,rgba\n'
        ' return function drawAir(p,yaw,pitch,fov,night,W,H){\n'
        '  if(!frame||canvas.width!==W||canvas.height!==H){\n'
        '   canvas.width=W;canvas.height=H;frame=ctx.createImageData(W,H)\n'
        '   depth=new Float32Array(W*H);rgba=new Uint32Array(frame.data.buffer)\n'
        '  }\n'
        '  depth.fill(0)\n'
        '  const cs=Math.cos(yaw),sn=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),k=H/2/Math.tan(fov*.5)\n'
        '  for(let row=0;row<H;row++){\n'
        '   const h=Math.sqrt(limit(sp+cp*(H/2-row)/k,0,1))\n'
        '   const r=night?116-99*h:241-145*h,g=night?79-43*h:236-79*h,b=night?104-37*h:222+9*h\n'
        '   rgba.fill(0xff000000|((b|0)<<16)|((g|0)<<8)|(r|0),row*W,(row+1)*W)\n'
        '  }\n'
        '  for(let i=0,j=0;i<n;i++,j+=6){\n'
        '   const a=v[j]/384-p.x,b=v[j+1]/384+8-p.y,h=v[j+2]/384+3-p.eye,f=sn*a+cs*b\n'
        '   const w=f*cp+h*sp\n'
        '   if(w<=.035){z[i]=0;continue}\n'
        '   z[i]=1/w\n'
        '   x[i]=W*.5+(a*cs-b*sn)*k/w\n'
        '   y[i]=H*.5-(h*cp-f*sp)*k/w\n'
        '  }\n'
        '  const offset=night?9:6\n'
        '  for(let i=0;i<faces.length;i+=3){\n'
        '   const a=faces[i],b=faces[i+1],c=faces[i+2]\n'
        '   if(!(z[a]&&z[b]&&z[c]))continue\n'
        '   const ax=x[a],ay=y[a],bx=x[b],by=y[b],cx=x[c],cy=y[c]\n'
        '   const ux=bx-ax,uy=by-ay,vx=cx-ax,vy=cy-ay,det=ux*vy-uy*vx\n'
        '   if(det>=-.0001)continue\n'
        '   const x0=Math.max(0,Math.ceil(Math.min(ax,bx,cx))),x1=Math.min(W-1,Math.floor(Math.max(ax,bx,cx)))\n'
        '   const y0=Math.max(0,Math.ceil(Math.min(ay,by,cy))),y1=Math.min(H-1,Math.floor(Math.max(ay,by,cy)))\n'
        '   if(x0>x1||y0>y1)continue\n'
        '   const d=1/det,ds=vy*d,dt=-uy*d,za=z[a],zb=z[b]-za,zc=z[c]-za\n'
        '   const A=a*12+offset,B=b*12+offset,C=c*12+offset\n'
        '   const r=colors[A],g=colors[A+1],l=colors[A+2]\n'
        '   for(let j=y0;j<=y1;j++){\n'
        '    let s=((x0-ax)*vy-(j-ay)*vx)*d,t=(ux*(j-ay)-uy*(x0-ax))*d,px=j*W+x0\n'
        '    for(let h=x0;h<=x1;h++,s+=ds,t+=dt,px++){\n'
        '     if(s<-.0001||t<-.0001||s+t>1.0001)continue\n'
        '     const q=za+s*zb+t*zc\n'
        '     if(depth[px]>=q)continue\n'
        '     depth[px]=q\n'
        '     const red=r+s*(colors[B]-r)+t*(colors[C]-r)\n'
        '     const green=g+s*(colors[B+1]-g)+t*(colors[C+1]-g)\n'
        '     const blue=l+s*(colors[B+2]-l)+t*(colors[C+2]-l)\n'
        '     rgba[px]=0xff000000|((blue|0)<<16)|((green|0)<<8)|(red|0)\n'
        '    }\n'
        '   }\n'
        '  }\n'
        '  ctx.putImageData(frame,0,0)\n'
        ' }\n'
        '}\n'
    ),
    'assets/kit/dist/index.html': (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Plan Tour</title><style>\n'
        '*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}\n'
        ':root{--ink:#122723ef;--gold:#f3d79c;--edge:clamp(9px,2vw,28px);color:#fff;font:15px/1.45 system-ui,Tahoma,sans-serif}\n'
        'body{background:#13231f;margin:0;overflow:hidden;user-select:none}\n'
        '[hidden]{display:none!important}\n'
        '#stage,canvas{position:fixed;inset:0;width:100%;height:100%;cursor:grab;touch-action:none}\n'
        'header,footer,#place,#pad,#height,#notice,#show{position:fixed}\n'
        'header,footer{display:flex;justify-content:space-between;align-items:center;gap:6px;left:max(var(--edge),env(safe-area-inset-left));right:max(var(--edge),env(safe-area-inset-right));pointer-events:none}\n'
        'header{top:calc(12px + env(safe-area-inset-top))}\n'
        'footer{bottom:calc(13px + env(safe-area-inset-bottom));justify-content:center}\n'
        'nav,#place,#brand,dialog,#notice,#height,#show{background:var(--ink);backdrop-filter:blur(12px);box-shadow:0 3px 14px #0002;border:1px solid #fff3;border-radius:22px;padding:5px}\n'
        'nav,button,select,#pad,#height{pointer-events:auto;touch-action:none}\n'
        'nav,.row{display:flex;gap:3px;align-items:center}\n'
        'button,select{border:0;font:inherit;font-size:14px;padding:8px 12px;border-radius:18px;min-height:40px;background:transparent;color:inherit;cursor:pointer;white-space:nowrap}\n'
        'option{background:#18312d}\n'
        'button:hover,button:focus-visible,select:hover{background:#ffffff24}\n'
        'button:disabled{opacity:.48}button.primary,button[aria-pressed=true]{color:#17221e;background:var(--gold);font-weight:650}\n'
        '#brand{padding:10px 16px;font-weight:650;max-width:36vw;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}\n'
        '#place{bottom:calc(78px + env(safe-area-inset-bottom));inset-inline-end:var(--edge);padding:9px 15px;max-width:54vw;pointer-events:none}\n'
        '#place strong{display:block;font-size:19px}small{color:var(--gold);font-size:13px}\n'
        '#pad{width:106px;height:106px;bottom:calc(83px + env(safe-area-inset-bottom));inset-inline-start:var(--edge);border-radius:50%;border:1px solid #fff8;background:#14221eaa;display:grid;place-items:center}\n'
        '#pad i{background:var(--gold);width:44px;height:44px;border-radius:50%;pointer-events:none}\n'
        '#height{top:28%;inset-inline-end:var(--edge);display:grid;text-align:center;font-size:12px}\n'
        '#notice{left:50%;top:17%;transform:translateX(-50%);padding:10px 18px;pointer-events:none}\n'
        '#show{bottom:18px;left:14px;padding:7px 15px}\n'
        'dialog{margin:auto;padding:18px;max-height:87dvh;width:min(880px,95vw);color:white;overflow:auto}\n'
        'dialog::backdrop{background:#07141177}.row{justify-content:space-between;gap:9px}h2{margin:0;font-size:20px}\n'
        '#floor{overflow-x:auto;display:flex;margin:10px 0}#directory{display:grid;grid-template-columns:1.4fr 1fr;gap:12px}\n'
        'svg{display:block;background:#f7f3ea;border-radius:15px;width:100%;height:46dvh;direction:ltr}\n'
        'svg g{cursor:pointer}#list{max-height:46dvh;overflow:auto}#list button{width:100%;display:flex;justify-content:space-between;gap:5px;white-space:normal;text-align:start;border-radius:10px}#list bdi{font-size:12px}#list button+button{border-top:1px solid #ffffff18}\n'
        '#guide{width:min(480px,95vw)}#guide button{background:#ffffff1c;margin:4px}input{accent-color:var(--gold)}\n'
        '@media(max-width:780px){button,select{font-size:12px;padding:6px 8px;min-height:38px}header,footer{flex-wrap:wrap}#brand{font-size:13px;padding:7px 10px;max-width:70vw}header nav{flex-wrap:wrap}footer nav{justify-content:center;flex-wrap:wrap}#place{bottom:calc(113px + env(safe-area-inset-bottom));padding:8px 12px}#pad{bottom:calc(110px + env(safe-area-inset-bottom));width:89px;height:89px}#place strong{font-size:15px}#height{top:27%}#directory{display:block}svg{height:33dvh}#list{max-height:27dvh}dialog{padding:10px}small{font-size:11px}#brand{display:none}header{justify-content:center}header nav{justify-content:center}}\n'
        '@media(max-height:480px){#place{display:none}#pad{bottom:65px}#directory{display:grid}svg,#list{max-height:57dvh;height:57dvh}}\n'
        '</style></head><body>\n'
        '<div id="stage"><canvas id="pano"></canvas><canvas id="gpu" hidden></canvas><canvas id="soft" hidden></canvas></div>\n'
        '<div id="ui">\n'
        '<header><div id="brand"></div><nav><select id="lang" aria-label="Language"></select><button id="light"></button><button id="fly"></button><button id="top"></button><button id="orbit"></button><button id="home"></button><button id="help"></button></nav></header>\n'
        '<div id="place"><small id="level"></small><strong id="room"></strong><small id="size"></small></div>\n'
        '<div id="pad" hidden><i></i></div><div id="height" hidden><button id="up"></button><span id="alt"></span><button id="down"></button></div>\n'
        '<footer><nav><button class="primary" id="map"></button><button id="prev"></button><button id="play"></button><button id="next"></button><button id="walk"></button><button id="still"></button></nav></footer></div>\n'
        '<button id="show" hidden></button><div id="notice" role="status">…</div>\n'
        '<dialog id="drawer"><div class="row"><h2 id="mapTitle"></h2><button id="close"></button></div><div id="floor"></div><div id="directory"><div><svg id="plan" preserveAspectRatio="xMidYMid meet"></svg><button id="doors"></button></div><div id="list"></div></div></dialog>\n'
        '<dialog id="guide"><h2 id="how"></h2><p id="instructions"></p><label id="zoomLabel" for="zoom"></label> <input id="zoom" min="45" max="110" type="range"> <output id="deg"></output><p><button id="invert"></button><button id="quality"></button><button id="full"></button><button id="hide"></button></p><button id="done"></button></dialog>\n'
        '<script type="module" src="tour.mjs"></script></body></html>\n'
    ),
    'assets/kit/dist/physics.mjs': (
        'export function layout(plan){\n'
        ' const solids=plan.levels.map((_,f)=>plan.blocks.filter(q=>q[0]===f).map(([,x,y,w,d,a])=>[x,y,w/2,d/2,Math.cos(a),Math.sin(a)]))\n'
        ' const ramps=plan.stairs.map(({axis:[x,y,u,v],width,level:f})=>{\n'
        '  const len=Math.hypot(u-x,v-y),a=(u-x)/len,b=(v-y)/len\n'
        '  return {f,len,width,at:(X,Y)=>[(X-x)*a+(Y-y)*b,(Y-y)*a-(X-x)*b],z:t=>plan.levels[f].z+(plan.levels[f+1].z-plan.levels[f].z)*t/len}\n'
        ' })\n'
        ' function clear(x,y,f,r=.215){\n'
        '  if(!solids[f])return false\n'
        '  for(const [u,v,w,h,c,s] of solids[f]){\n'
        '   const a=Math.max(0,Math.abs((x-u)*c+(y-v)*s)-w),b=Math.max(0,Math.abs((y-v)*c-(x-u)*s)-h)\n'
        '   if(a*a+b*b<r*r)return false\n'
        '  }\n'
        '  return true\n'
        ' }\n'
        ' const inside=(x,y,f)=>plan.levels[f].slabs.some(([a,b,c,d])=>x>=a-1e-6&&x<=c+1e-6&&y>=b-1e-6&&y<=d+1e-6)\n'
        ' function advance(p,x,y){\n'
        '  let f=p.f\n'
        '  for(let i=0;i<ramps.length;i++){\n'
        '   const r=ramps[i]\n'
        '   if(p.flight>=0&&p.flight!==i||p.flight<0&&r.f!==f&&r.f+1!==f)continue\n'
        '   const [t,v]=r.at(x,y)\n'
        '   if(t>0&&t<r.len){\n'
        '    if(Math.abs(v)>r.width/2-.21){\n'
        '     if(p.flight===i||Math.abs(v)<r.width/2+.18)return false\n'
        '     continue\n'
        '    }\n'
        '    if(p.flight!==i&&((f===r.f?t:r.len-t)>.052))return false\n'
        '    const z=r.z(t)\n'
        '    if(Math.abs(z-p.z)>.15||!clear(x,y,r.f))return false\n'
        '    Object.assign(p,{x,y,z,f:r.f+Number(t>r.len/2),flight:i});return true\n'
        '   }\n'
        '   if(p.flight===i){f=t<=0?r.f:r.f+1;break}\n'
        '  }\n'
        '  if(!inside(x,y,f)||!clear(x,y,f))return false\n'
        '  Object.assign(p,{x,y,f,z:plan.levels[f].z,flight:-1});return true\n'
        ' }\n'
        ' function move(p,x,y){\n'
        '  const n=Math.ceil(Math.hypot(x,y)/.04)\n'
        '  for(let i=0;i<n;i++){\n'
        '   if(x)advance(p,p.x+x/n,p.y)\n'
        '   if(y)advance(p,p.x,p.y+y/n)\n'
        '  }\n'
        ' }\n'
        ' return {clear,inside,advance,move}\n'
        '}\n'
    ),
    'assets/kit/dist/tour.mjs': (
        "import {layout} from './physics.mjs'\n"
        "import {createFlightCanvas} from './flight.mjs'\n"
        "import {createEngine,panorama} from './engine.mjs'\n"
        "const $=id=>document.getElementById(id),asset=k=>typeof packed==='undefined'?'./'+k:packed[k]\n"
        "const P=window.plan=await (await fetch(asset('plan.json'))).json(),{levels,stops,box,top:roof}=P,physics=layout(P)\n"
        'const words={\n'
        " en:{label:'English',language:'Language',light:'Night',day:'Day',fly:'Fly',top:'Top',orbit:'Orbit',home:'Center',help:'Help',walk:'Walk',still:'360°',up:'Rise',down:'Lower',map:'Map',prev:'Back',next:'Next',start:'First',play:'Auto',stop:'Pause',last:'Tour complete',doors:'Door swings',mapTitle:'Floor plans',done:'Done',close:'Close',full:'Full screen',how:'Controls',instructions:'Drag to look. Move with the stick, WASD or arrows. Shift speeds up. In flight use E and Q for altitude, T for top view. R resets the camera. M opens maps. H hides or restores controls. Measurements are approximate.',invert:'Invert drag',quality:'High quality',zoomLabel:'Field of view',hide:'Hide controls',show:'Show controls',error:'Could not load this view. Choose another station.',basic:'Lightweight view',stairs:'Stairs',m:'m'},\n"
        " ar:{label:'العربية',language:'اللغة',light:'المساء',day:'النهار',fly:'تحليق',top:'من فوق',orbit:'دوران',home:'توسيط',help:'التحكم',walk:'المشي',still:'بانوراما',up:'ارتفاع',down:'نزول',map:'الخريطة',prev:'السابق',next:'التالي',start:'البداية',play:'تلقائي',stop:'إيقاف',last:'اكتملت الجولة',doors:'فتحات الأبواب',mapTitle:'المخططات',done:'تم',close:'إغلاق',full:'ملء الشاشة',how:'التحكم',instructions:'اسحب للنظر. استخدم العصا أو WASD أو الأسهم للحركة وShift للتسريع. في التحليق استخدم E للارتفاع وQ للنزول وT للنظر من فوق. اضغط R للتوسيط وM للخريطة وH لإخفاء الأزرار أو إظهارها. القياسات تقريبية.',invert:'عكس السحب',quality:'جودة عالية',zoomLabel:'مجال الرؤية',hide:'إخفاء الواجهة',show:'إظهار الواجهة',error:'تعذر تحميل المشهد. اختر محطة أخرى.',basic:'عرض خفيف',stairs:'الدرج',m:'م'},...P.languages}\n"
        'const url=new URLSearchParams(location.search),langs=Object.keys(words)\n'
        "let locale=[url.get('lang'),P.language,navigator.language.split('-')[0],'en'].find(x=>langs.includes(x))\n"
        "for(const k of langs)$('lang').add(new Option(words[k].label,k))\n"
        "const tr=k=>words[locale][k]??words.en[k],name=a=>typeof a==='string'?a:a[locale]||a.en||Object.values(a)[0]\n"
        'const cap=(n,a,b)=>Math.max(a,Math.min(n,b)),place=(el,text)=>$(el).textContent=text\n'
        'const [L,B,R,T]=box,cx=(L+R)/2,cy=(B+T)/2,span=Math.hypot(R-L,T-B),rad=Math.max(6,span*.82)\n'
        "const ctx=$('gpu').getContext('webgl2',{antialias:true,alpha:false}),paint=panorama($('pano'))\n"
        "let render=null,cpu=null,im,at=0,p={},yaw=0,pitch=0,mode='',night=url.get('light')==='night',invert=false,high=true,orbit=false,angle=0,auto=false,timer,token=0,dirty=true,busy=false,doors=false,detail=false\n"
        "const keys=new Set(),surface=$('stage'),pad=$('pad'),zoom=$('zoom')\n"
        'let drag=null,stick=null,dx=0,dy=0,lift=0\n'
        "const pressed=(id,b)=>$(id).setAttribute('aria-pressed',String(b))\n"
        "function field(n){zoom.value=cap(n,45,110);place('deg',zoom.value+'°');dirty=true}\n"
        'zoom.oninput=()=>field(+zoom.value)\n'
        'function labels(){\n'
        " document.documentElement.lang=locale;document.documentElement.dir=words[locale].dir||(/^(ar|he|fa|ur)(-|$)/.test(locale)?'rtl':'ltr')\n"
        " $('lang').setAttribute('aria-label',tr('language'));$('lang').value=locale;document.title=name(P.title);place('brand',document.title)\n"
        " for(const id of 'fly top orbit home help walk still up down map prev doors mapTitle done close full how instructions invert quality zoomLabel hide show'.split(' '))place(id,tr(id))\n"
        " place('light',tr(night?'day':'light'));place('play',tr(auto?'stop':'play'));place('next',tr(at===stops.length-1?'start':'next'))\n"
        " $('prev').disabled=at===0;$('still').hidden=!P.baked;$('height').hidden=mode!=='fly';pad.hidden=mode==='still'\n"
        " for(const id of ['fly','walk','still'])pressed(id,mode===id)\n"
        ' for(const [id,b] of Object.entries({orbit,doors,quality:high,invert}))pressed(id,b)\n'
        ' info()\n'
        '}\n'
        'function info(){\n'
        ' if(!mode)return\n'
        " const air=mode==='fly',lev=levels[p.f],r=lev.rooms.find(({rect:[x,y,u,v]})=>p.x>=x&&p.x<=u&&p.y>=y&&p.y<=v)\n"
        " place('room',air?name(P.title):p.flight>=0?tr('stairs'):mode==='walk'&&r?name(r.name):name(stops[at][0]))\n"
        " place('level',air?tr('fly'):(name(lev.name)+' · '+(at+1)+' / '+stops.length))\n"
        " place('alt',p.eye.toFixed(1)+' '+tr('m'))\n"
        " place('size',air?(cpu?tr('basic'):''):p.flight>=0?'':r?r.dims.join(' × ')+' '+tr('m')+' · '+(r.dims[0]*r.dims[1]).toFixed(2)+' '+tr('m')+'²':'')\n"
        '}\n'
        'function reset(){\n'
        " if(mode==='fly'){angle=-2.55;orbit=false;spin(0);field(innerWidth<innerHeight?98:66)}\n"
        ' else{\n'
        '  let [,f,x,y,a,b,eye]=stops[at];p={f,x,y,z:levels[f].z,eye,flight:-1}\n'
        '  yaw=a;pitch=b;field(innerWidth<innerHeight?102:74)\n'
        ' }\n'
        ' labels()\n'
        '}\n'
        'function spin(dt){\n'
        ' angle+=dt*.24;p.x=cx+rad*Math.sin(angle);p.y=cy+rad*Math.cos(angle)\n'
        ' yaw=angle+Math.PI;pitch=Math.atan2(roof*.4-p.eye,rad);dirty=true\n'
        '}\n'
        'function idle(){clearTimeout(timer);auto=false;orbit=false;labels()}\n'
        "function schedule(){clearTimeout(timer);if(auto)timer=setTimeout(()=>{if(at+1===stops.length){idle();place('level',tr('last'))}else openView(at+1,P.baked?'still':'walk')},6500)}\n"
        'async function openView(i,want,keep=false,dark=night){\n'
        ' const seq=++token;busy=true;clearTimeout(timer);release()\n'
        " $('notice').hidden=false;place('notice','…')\n"
        ' try{\n'
        "  const pic=new Image();pic.src=asset(P.baked?(dark?'n':'p')+i+'.jpg':'sky'+Number(dark)+'.jpg');await pic.decode()\n"
        '  if(seq!==token)return\n'
        "  if(want!=='still'&&!render&&!cpu){\n"
        '   if(ctx&&window.DecompressionStream)try{render=await createEngine(ctx,asset)}catch(e){console.warn(e)}\n'
        "   if(!render)cpu=await createFlightCanvas($('soft'),asset)\n"
        '  }\n'
        '  if(seq!==token)return\n'
        '  at=i;night=dark;im=pic;mode=want\n'
        "  for(const id of ['pano','gpu','soft'])$(id).hidden=id!==(mode==='still'?'pano':render?'gpu':'soft')\n"
        "  if(!keep){orbit=false;if(mode==='fly')p={f:0,flight:-1,eye:roof+rad*.55};reset()}\n"
        "  labels();dirty=true;draw(false);$('notice').hidden=true;schedule()\n"
        " }catch(e){if(seq===token){idle();place('notice',tr('error'));console.warn(e)}}finally{if(seq===token)busy=false}\n"
        '}\n'
        "function jump(i,want=mode==='fly'?(P.baked?'still':'walk'):mode){if(!busy){idle();openView(i,want)}}\n"
        'async function airborne(){\n'
        ' if(busy)return false\n'
        " if(mode!=='fly'){idle();await openView(at,'fly')}\n"
        " return mode==='fly'\n"
        '}\n'
        "$('fly').onclick=()=>jump(at,'fly')\n"
        "$('top').onclick=async()=>{\n"
        ' if(!await airborne())return\n'
        ' idle();const aspect=innerWidth/innerHeight\n'
        ' const long=Math.max(R-L,T-B),short=Math.min(R-L,T-B)\n'
        ' yaw=((T-B>R-L)===(aspect>1))?Math.PI/2:0;pitch=-Math.PI/2\n'
        ' Object.assign(p,{x:cx,y:cy,eye:roof+Math.max(aspect>1?short:long,(aspect>1?long:short)/aspect)*1.14})\n'
        ' field(64);info()\n'
        '}\n'
        "$('orbit').onclick=async()=>{if(await airborne()){orbit=!orbit;labels();dirty=true}}\n"
        "$('walk').onclick=()=>jump(at,'walk');$('still').onclick=()=>jump(at,'still')\n"
        "$('home').onclick=()=>{if(mode){idle();reset()}}\n"
        "$('next').onclick=()=>jump((at+1)%stops.length);$('prev').onclick=()=>jump(Math.max(0,at-1))\n"
        "$('play').onclick=()=>{if(busy)return;if(auto)return idle();orbit=false;auto=true;openView(at===stops.length-1?0:at,P.baked?'still':'walk')}\n"
        "$('light').onclick=()=>{if(!busy)openView(at,mode,true,!night)}\n"
        "$('lang').onchange=e=>{locale=e.target.value;labels();e.target.blur()}\n"
        "$('quality').onclick=()=>{high=!high;dirty=true;labels()};$('invert').onclick=()=>{invert=!invert;labels()}\n"
        "$('full').hidden=!document.fullscreenEnabled\n"
        "$('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()\n"
        "$('hide').onclick=$('show').onclick=()=>{$('guide').close();$('ui').hidden=!$('ui').hidden;$('show').hidden=!$('ui').hidden}\n"
        'function modal(id){idle();release();$(id).showModal()}\n'
        "$('help').onclick=()=>modal('guide');$('done').onclick=()=>$('guide').close()\n"
        "$('map').onclick=()=>{if(mode){modal('drawer');map(p.f)}};$('close').onclick=()=>$('drawer').close()\n"
        'function map(f){\n'
        " const add=(parent,label,fn,active=false)=>{const b=document.createElement('button');b.textContent=label;b.onclick=fn;b.setAttribute('aria-pressed',active);$(parent).append(b);return b}\n"
        " for(const id of ['floor','list','plan'])$(id).replaceChildren()\n"
        " levels.forEach((l,i)=>add('floor',name(l.name),()=>map(i),i===f))\n"
        " const svg=$('plan'),unit=span/50\n"
        " svg.setAttribute('viewBox',[L-unit,-T-unit,R-L+2*unit,T-B+2*unit].join(' '))\n"
        " const el=(tag,a,parent=svg)=>{const node=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const k in a)node.setAttribute(k,a[k]);parent.append(node);return node}\n"
        " const line=([x,y],[u,v],color,width)=>el('line',{x1:x,y1:-y,x2:u,y2:-v,stroke:color,'stroke-width':width})\n"
        " for(const [x,y,u,v] of levels[f].slabs)el('rect',{x,y:-v,width:u-x,height:v-y,fill:'#e2d2ba'})\n"
        ' for(const [x,y,u,v,cuts=[],side=0,w=.15] of levels[f].walls){\n'
        '  const vert=x===u,pt=(a,b=0)=>vert?[x+b,a]:[a,y+b]\n'
        "  line([x,y],[u,v],'#344b43',w)\n"
        '  for(const [a,width,k,hinge,sign] of cuts){\n'
        "   line(pt(a-width/2),pt(a+width/2),k==='window'?'#78bacc':k==='slide'?'#3383c7':'#f6efd8',w+.025)\n"
        "   if(doors&&k==='door'){\n"
        '    const h=a+hinge*(width/2-.086),r=width-.136,A=pt(h),B=pt(h,sign*r)\n'
        "    line(A,B,'#ae4617',.065)\n"
        '    const arc=[]\n'
        "    for(let i=0;i<=24;i++){const t=i*Math.PI/48,[X,Y]=pt(h-hinge*r*Math.cos(t),sign*r*Math.sin(t));arc.push([X,-Y].join(','))}\n"
        "    el('polyline',{points:arc.join(' '),fill:'none',stroke:'#ae4617','stroke-width':.035})\n"
        '   }\n'
        '  }\n'
        ' }\n'
        " for(const {axis:[x,y,u,v],level,width} of P.stairs)if(level===f||level+1===f)line([x,y],[u,v],'#ad9576',width)\n"
        ' stops.forEach(([text,floor,x,y],i)=>{\n'
        '  if(floor!==f)return\n'
        "  const choose=()=>{$('drawer').close();jump(i)}\n"
        "  const b=add('list',(i+1)+' · '+name(text),choose,i===at)\n"
        '  const r=levels[f].rooms.find(({rect:[a,b,c,d]})=>x>a&&x<c&&y>b&&y<d)\n'
        "  if(r){const size=document.createElement('bdi');size.dir='ltr';size.textContent=r.dims.join(' × ')+' '+tr('m');b.append(size)}\n"
        '  if(doors)return\n'
        "  const g=el('g',{transform:'translate('+x+' '+(-y)+')'});g.onclick=choose\n"
        "  el('circle',{r:unit,fill:i===at?'#a85129':'#19443e',stroke:'white','stroke-width':.025},g)\n"
        "  el('text',{fill:'white','font-size':unit,'text-anchor':'middle',y:unit*.34},g).textContent=i+1\n"
        ' })\n'
        " $('doors').onclick=()=>{doors=!doors;pressed('doors',doors);map(f)}\n"
        '}\n'
        "function turn(x,y){if(auto||orbit)idle();yaw+=x;pitch=cap(pitch+y,-Math.PI/2,mode==='fly'?-.04:1.49);dirty=true}\n"
        'surface.onpointerdown=e=>{if(!mode||busy)return;idle();drag=[e.pointerId,e.clientX,e.clientY];surface.setPointerCapture(e.pointerId)}\n'
        'surface.onpointermove=e=>{if(drag&&drag[0]===e.pointerId){let k=(invert?-1:1)*1.57/Math.min(innerWidth,innerHeight);turn((e.clientX-drag[1])*k,(drag[2]-e.clientY)*k);drag[1]=e.clientX;drag[2]=e.clientY}}\n'
        'surface.onlostpointercapture=()=>{drag=null;dirty=true}\n'
        'surface.onwheel=e=>{e.preventDefault();field(+zoom.value+Math.sign(e.deltaY)*3)}\n'
        'function joy(e){\n'
        ' if(stick!==e.pointerId)return\n'
        ' const rect=pad.getBoundingClientRect(),u=e.clientX-rect.left-rect.width/2,v=e.clientY-rect.top-rect.height/2,k=Math.max(32,Math.hypot(u,v))\n'
        " dx=u/k;dy=-v/k;pad.firstChild.style.transform='translate('+dx*23+'px,'+(-dy*23)+'px)'\n"
        '}\n'
        'pad.onpointerdown=e=>{idle();stick=e.pointerId;pad.setPointerCapture(stick);joy(e)}\n'
        'pad.onpointermove=joy\n'
        "pad.onlostpointercapture=()=>{stick=null;dx=dy=0;pad.firstChild.style.transform='';dirty=true}\n"
        "for(const [id,v] of [['up',1],['down',-1]]){\n"
        ' $(id).onpointerdown=e=>{$(id).setPointerCapture(e.pointerId);lift=v;p.eye=cap(p.eye+v*.35,roof+1,roof+span*4);dirty=true}\n'
        ' $(id).onlostpointercapture=()=>{lift=0;dirty=true}\n'
        '}\n'
        'function release(){keys.clear();drag=null;lift=0;pad.onlostpointercapture()}\n'
        'window.onblur=release;document.onvisibilitychange=release\n'
        'window.onkeydown=e=>{\n'
        " if(!mode||busy||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]')||e.target.tagName==='SELECT')return\n"
        " if(e.code.startsWith('Arrow'))e.preventDefault()\n"
        ' if(e.repeat)return\n'
        " const action={KeyR:'home',KeyT:'top',KeyM:'map',KeyH:'hide',KeyN:'light',KeyP:mode==='walk'&&P.baked?'still':'walk',KeyF:'full'}[e.code]\n"
        ' if(action){$(action).click();return}\n'
        " if(/^Key[WASD]$/.test(e.code)&&mode==='still')jump(at,'walk')\n"
        ' keys.add(e.code)\n'
        '}\n'
        'window.onkeyup=e=>{keys.delete(e.code);dirty=true}\n'
        'window.onresize=()=>{dirty=true}\n'
        'function tick(dt){\n'
        ' const key=(a,b)=>+(keys.has(a)||keys.has(b))\n'
        " let x=dx+key('KeyD','ArrowRight')-key('KeyA','ArrowLeft'),y=dy+key('KeyW','ArrowUp')-key('KeyS','ArrowDown')\n"
        " let h=lift+key('KeyE','PageUp')-key('KeyQ','PageDown')\n"
        " try{const c=Array.from(navigator.getGamepads?.()||[]).find(c=>c&&c.mapping==='standard')\n"
        ' if(c){const [u,v,l,r]=c.axes.map(a=>Math.abs(a)>.17?a:0);x+=u;y-=v;if(l||r)turn(l*dt*2,-r*dt*1.5)}}catch{}\n'
        " if((x||y||(h&&mode==='fly'))&&(orbit||auto))idle()\n"
        " if(mode==='fly'&&h){p.eye=cap(p.eye+h*dt*5,roof+1,roof+span*4);dirty=true}\n"
        ' if(orbit)spin(dt)\n'
        ' if(auto){yaw+=dt*.054;dirty=true}\n'
        ' if(x||y){\n'
        "  if(mode==='still')turn(x*dt*1.75,y*dt)\n"
        '  else{\n'
        "   let s=dt*(mode==='fly'?6:1.8)*(key('ShiftLeft','ShiftRight')?2:1)/Math.max(1,Math.hypot(x,y))\n"
        '   const u=(x*Math.cos(yaw)+y*Math.sin(yaw))*s,v=(y*Math.cos(yaw)-x*Math.sin(yaw))*s\n'
        "   if(mode==='fly'){p.x=cap(p.x+u,L-rad,R+rad);p.y=cap(p.y+v,B-rad,T+rad)}\n"
        '   else{\n'
        '    physics.move(p,u,v);p.eye=p.z+1.59\n'
        '    const current=levels[p.f].rooms.find(({rect:[a,b,c,d]})=>p.x>=a&&p.x<=c&&p.y>=b&&p.y<=d)\n'
        '    let best=Infinity\n'
        '    stops.forEach(([,f,a,b],i)=>{if(f!==p.f)return\n'
        '     const r=current?.rect,d=Math.hypot(p.x-a,p.y-b)+(r&&(a<r[0]||b<r[1]||a>r[2]||b>r[3])?span:0)\n'
        '     if(d<best){best=d;at=i}\n'
        '    })\n'
        "    $('prev').disabled=at===0;place('next',tr(at===stops.length-1?'start':'next'))\n"
        '   }\n'
        '   dirty=true\n'
        '  }\n'
        ' }\n'
        ' return !!(orbit||auto||x||y||drag||h)\n'
        '}\n'
        'function draw(moving){\n'
        ' const fov=+zoom.value*Math.PI/180\n'
        " if(mode==='still')paint(im,yaw,pitch,fov,moving,high)\n"
        ' else{\n'
        '  const budget=render?(moving?2400000:6000000):(moving?270000:1200000)\n'
        '  const s=Math.min(devicePixelRatio,Math.sqrt(budget*(high?1:.56)/(innerWidth*innerHeight)))\n'
        '  const w=Math.max(1,Math.floor(s*innerWidth)),h=Math.max(1,Math.floor(s*innerHeight))\n'
        "  if(render){const g=$('gpu');if(g.width!==w||g.height!==h){g.width=w;g.height=h}render(p,yaw,pitch,fov,im,night)}\n"
        '  else cpu(p,yaw,pitch,fov,night,w,h)\n'
        ' }\n'
        ' info();detail=moving;dirty=false\n'
        '}\n'
        'let then=0\n'
        'function loop(ms){\n'
        ' requestAnimationFrame(loop);const dt=cap((ms-then)/1000,0,.09);then=ms\n'
        ' if(!mode||busy||document.hidden)return\n'
        " const moving=!document.querySelector('dialog[open]')&&tick(dt)\n"
        ' if(dirty||detail&&!moving)draw(moving)\n'
        '}\n'
        "$('gpu').onwebglcontextlost=e=>{e.preventDefault();render=null;if(P.baked)jump(at,'still');else {place('notice',tr('error'));$('notice').hidden=false}}\n"
        "labels();const first=Math.max(0,P.keys.indexOf(url.get('view')))\n"
        "openView(first,url.get('view')==='air'?'fly':P.baked?'still':'walk');requestAnimationFrame(loop)\n"
    ),
    'assets/kit/studio/bake.py': (
        'from model import *\n'
        'from ctypes import *\n'
        'from PIL import Image\n'
        'from pathlib import Path\n'
        'import time,sys\n'
        "e=CDLL('./trace.so')\n"
        'def ptr(a):return c_void_p(a.ctypes.data)\n'
        "class Vec(Structure):_fields_=[(k,c_float) for k in 'xyz']\n"
        "v=np.vstack(vs);f=np.vstack(fs);l=np.zeros((len(v),3),'f');lights=np.array(lamps,'f')\n"
        '# primary glass is excluded from shadow rays\n'
        'shadow=f[v[f[:,0],11]!=7].copy()\n'
        'assert e.init(ptr(v),len(v),ptr(shadow),len(shadow),ptr(l))==0\n'
        "out=Path('../dist')\n"
        'T=time.time()\n'
        "darkmode='night' in sys.argv\n"
        'e.dusk(int(darkmode))\n'
        "cache='night.npy' if darkmode else 'baked.npy'\n"
        "prefix='n' if darkmode else 'p'\n"
        "if 'load' in sys.argv:l[:]=np.load(cache)\n"
        'else:\n'
        " e.bake(len(v),int(os.getenv('RAYS','40')),ptr(lights),len(lights));np.save(cache,l)\n"
        "print('bake seconds',time.time()-T,len(v),len(f),flush=True)\n"
        'assert e.init(ptr(v),len(v),ptr(f),len(f),ptr(l))==0\n'
        "tex=np.full((14,1024,1024,3),175,'B')\n"
        'for i in (1,2,3,4,5,8,11,12,13):\n'
        " im=Image.open('t%d.png'%i);tex[i]=im\n"
        " im.save(out/('t%d.webp'%i),quality=92,method=4)\n"
        'def render(i,w=480,h=288,ss=1,pano=False):\n'
        " name,floor,x,y,yaw,pitch,z=stops[i];a=np.empty((h,w,3),'B')\n"
        ' e.render(ptr(a),ptr(tex),w,h,Vec(x,y,z),c_float(yaw),c_float(pitch),c_float(0 if pano else 1.135),ss)\n'
        ' return Image.fromarray(a)\n'
        "size=int(os.environ.get('PANO','1024'))\n"
        'for i in range(len(stops)):\n'
        " render(i,size,size//2,2 if size==4096 else 1,True).save(out/(prefix+'%d.jpg'%i),quality=90,subsampling=0)\n"
        " render(i,640,380,1).save(prefix+'r%03d.jpg'%i,quality=92)\n"
    ),
    'assets/kit/studio/bounds.py': (
        '# Consecutive groups in the packed vertex stream, without reordering transparent faces\n'
        'from pathlib import Path\n'
        'import gzip,struct,json\n'
        'import numpy as np\n'
        "d=Path('../dist')\n"
        'batch=[]\n'
        "with gzip.open(d/'scene.dat','rb') as data:\n"
        ' for i in range(14):\n'
        "  n,count=struct.unpack('<II',data.read(8))\n"
        "  points=np.frombuffer(data.read(n*20),'<i2').reshape(n,10)[:,:3]/512+[0,8,3]\n"
        "  ids=np.frombuffer(data.read(count*4),'<u4')\n"
        '  assert count%3==0\n'
        '  batch.append([])\n'
        '  for a in range(0,count,12288):\n'
        '   group=points[ids[a:a+12288]]\n'
        '   low=group.min(axis=0);high=group.max(axis=0)\n'
        '   mid=(low+high)*.5\n'
        '   batch[i].append([a,len(group),*np.round(mid,3),*np.round(high-mid+.005,3)])\n'
        '  assert sum(item[1] for item in batch[i])==count\n'
        ' assert not data.read()\n'
        "(d/'bounds.json').write_text(json.dumps(batch,separators=(',',':')))\n"
    ),
    'assets/kit/studio/doorcheck.mjs': (
        "import {readFileSync} from 'node:fs'\n"
        "import {strict as assert} from 'node:assert'\n"
        "import {layout} from '../dist/physics.mjs'\n"
        "const p=JSON.parse(readFileSync('../dist/plan.json')), {move,clear,inside}=layout(p)\n"
        'let checked=0,hinged=0\n'
        'const {abs,cos,sin,PI,hypot}=Math\n'
        'for(const [f,vertical,wall,mid,w,kind,pass,pivot,dir] of p.entries){\n'
        ' const pt=(d,a=pass)=>vertical?[wall+d,a]:[a,wall+d]\n'
        " const id=[f,vertical?'X':'Y',wall,mid].join(' ')\n"
        ' for(const side of [-1,1]){\n'
        '  let [x,y]=pt(side*.342),[tx,ty]=pt(-side*.342)\n'
        "  assert(clear(x,y,f)&&inside(x,y,f),id+' approach '+side)\n"
        '  const actor={x,y,f,z:p.levels[f].z,flight:-1}\n'
        '  move(actor,tx-x,ty-y)\n'
        "  assert(hypot(actor.x-tx,actor.y-ty)<1e-6,id+' blocked')\n"
        ' }\n'
        ' checked++\n'
        ' if(!dir)continue\n'
        ' hinged++\n'
        ' const a=Math.sign(mid-pivot),length=w-.136\n'
        ' const [hx,hy]=pt(.104*dir,pivot)\n'
        ' // Sweep the complete leaf through 0..90 degrees against every solid on its storey.\n'
        ' let own=false\n'
        ' for(const [floor,x,y,width,depth,angle] of p.blocks){\n'
        '  if(f!==floor)continue\n'
        '  const [fx,fy]=pt((.104+length/2)*dir,pivot)\n'
        '  if(hypot(fx-x,fy-y)<1e-6&&width===.048){own=true;continue}\n'
        '  if(hypot(x-hx,y-hy)>hypot(width,depth)*.5+length+.05)continue\n'
        '  const c=cos(angle),s=sin(angle)\n'
        '  for(let i=0;i<=90;i++){\n'
        '   const t=i*PI/180,u=cos(t)*a,v=sin(t)*dir\n'
        '   const l=vertical?v:u,m=vertical?u:v\n'
        '   const dx=hx+l*length/2-x,dy=hy+m*length/2-y\n'
        '   const ca=abs(l*c+m*s),sa=abs(l*s-m*c)\n'
        '   if(abs(dx*c+dy*s)>=width/2+ca*length/2+.024*sa-.00001||\n'
        '      abs(dy*c-dx*s)>=depth/2+sa*length/2+.024*ca-.00001||\n'
        '      abs(dx*l+dy*m)>=length/2+ca*width/2+sa*depth/2-.00001||\n'
        '      abs(dy*l-dx*m)>=.024+sa*width/2+ca*depth/2-.00001) continue\n'
        '   console.log("clash",id,i,x,y,width,depth);process.exitCode=1;break\n'
        '  }\n'
        ' }\n'
        ' assert(own)\n'
        '}\n'
        'assert.equal(checked,p.entries.length)\n'
        'console.log({checked,hinged,crossings:checked*2})\n'
    ),
    'assets/kit/studio/export.py': (
        'from model import *\n'
        'import gzip\n'
        'from pathlib import Path\n'
        "out=Path('../dist')\n"
        'data=public()\n'
        "if __name__=='__main__':\n"
        " v=np.vstack(vs);f=np.vstack(fs);l=np.load('baked.npy')\n"
        " if np.max(np.abs(v[:,:3]-[0,8,3]))>=63.99:raise ValueError('Recenter or split the site for the 16-bit packed mesh')\n"
        ' col=np.sqrt(np.clip(l*v[:,6:9],0,4))\n'
        ' night=np.sqrt(np.clip(np.load("night.npy")*v[:,6:9],0,4))\n'
        " with gzip.open(out/'scene.dat','wb',compresslevel=6) as g:\n"
        '  # compact positions, normal, uv, radiance. no image processing at runtime\n'
        '  for i in range(14):\n'
        '   face=f[v[f[:,0],11]==i]\n'
        '   ind,idx=np.unique(face.ravel(),return_inverse=True)\n'
        "   vert=v[ind];P=np.zeros((len(ind),20),'B')\n"
        "   P[:,:6]=np.rint((vert[:,:3]-[0,8,3])*512).clip(-32767,32767).astype('<i2').view('B')\n"
        "   P[:,6:9]=np.rint(vert[:,3:6]*127).astype('b').view('B')\n"
        "   P[:,9:12]=np.rint(col[ind]*127).astype('B')\n"
        "   P[:,12:16]=np.rint(vert[:,9:11]*1024).astype('<i2').view('B')\n"
        '   P[:,16:19]=np.rint(night[ind]*127).astype("B")\n'
        "   g.write(np.array([len(ind),len(idx)],'<u4').tobytes());g.write(P.tobytes());g.write(idx.astype('<u4').tobytes())\n"
        " (out/'plan.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))\n"
        ' print(len(v),len(f),len(collide),len(stops))\n'
    ),
    'assets/kit/studio/glb.py': (
        'from model import *\n'
        'from pathlib import Path\n'
        'import struct,io\n'
        'from PIL import Image\n'
        'data=bytearray()\n'
        "doc=dict(asset=dict(version='2.0',generator='Plan Tour'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],images=[],textures=[],materials=[],buffers=[],bufferViews=[],accessors=[],extensionsUsed=['KHR_materials_unlit'])\n"
        'def add(k,obj):\n'
        ' a=doc[k];a.append(obj);return len(a)-1\n'
        'def buf(b):\n'
        ' while len(data)%4:data.append(0)\n'
        " r=add('bufferViews',dict(buffer=0,byteOffset=len(data),byteLength=len(b)));data.extend(b);return r\n"
        "def attr(a,t,kind,**other):return add('accessors',dict(bufferView=buf(a.tobytes()),componentType=kind,count=len(a),type=t,**other))\n"
        "names=['Detail','Limestone','Walnut','Linen','Rug','Facade','Light','Glass','Porcelain','Mirror','Bronze','Art','Marble','Pavers']\n"
        'for i,name in enumerate(names):\n'
        ' mat=dict(name=name,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=1),extensions=dict(KHR_materials_unlit={}))\n'
        ' if i in (1,2,3,4,5,8,11,12,13):\n'
        "  im=Image.open('t%d.png'%i)\n"
        "  img=Image.fromarray(np.minimum(np.asarray(im).astype('f')*1.17,255).astype('uint8'))\n"
        "  o=io.BytesIO();img.save(o,format='JPEG',quality=96)\n"
        "  tex=add('textures',dict(source=add('images',dict(bufferView=buf(o.getvalue()),mimeType='image/jpeg'))))\n"
        "  mat['pbrMetallicRoughness']['baseColorTexture']=dict(index=tex)\n"
        ' if i==7:\n'
        "  mat.update(alphaMode='BLEND',doubleSided=True)\n"
        "  mat['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,.62]\n"
        " add('materials',mat)\n"
        "v=np.vstack(vs);f=np.vstack(fs);l=np.load('baked.npy')\n"
        'x=l*v[:,6:9]*.79;color=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)\n'
        "part=np.zeros(len(v),'i')\n"
        'n=0\n'
        'for a in vs:\n'
        ' center=a[:,:3].mean(0)\n'
        " group=max([0]+[i+1 for i,lev in enumerate(levels) if center[2]>=lev['z']-.20])\n"
        ' part[n:n+len(a)]=group;n+=len(a)\n'
        "for j,name in enumerate(['Site']+[str(t['name']) for t in levels]):\n"
        " parent=add('nodes',dict(name=name,children=[]));doc['scenes'][0]['nodes'].append(parent)\n"
        ' for m in range(14):\n'
        '  faces=f[(v[f[:,0],11]==m)&(part[f[:,0]]==j)]\n'
        '  if not len(faces):continue\n'
        '  ind,idx=np.unique(faces.ravel(),return_inverse=True)\n'
        '  pos=v[ind,:3][:,[0,2,1]].copy();pos[:,2]*=-1\n'
        '  normals=v[ind,3:6][:,[0,2,1]].copy();normals[:,2]*=-1\n'
        "  c=np.ones((len(ind),4),'B')*255\n"
        '  c[:,:3]=np.rint(np.minimum(1,color[ind]*(1.54 if m in [1,2,3,4,5,8,11,12,13] else 1))*255)\n'
        "  attrs=dict(POSITION=attr(pos,'VEC3',5126,min=pos.min(0).tolist(),max=pos.max(0).tolist()),NORMAL=attr(normals,'VEC3',5126),TEXCOORD_0=attr(v[ind,9:11],'VEC2',5126),COLOR_0=attr(c,'VEC4',5121,normalized=True))\n"
        "  prim=dict(attributes=attrs,material=m,indices=attr(idx.astype('uint32'),'SCALAR',5125))\n"
        "  key=name+' '+names[m];obj=add('nodes',dict(mesh=add('meshes',dict(name=key,primitives=[prim])),name=key));doc['nodes'][parent]['children'].append(obj)\n"
        "doc['buffers']=[dict(byteLength=len(data))]\n"
        "j=json.dumps(doc,separators=(',',':')).encode()\n"
        "j+=b' '*(-len(j)%4);data.extend(b'\\0'*(-len(data)%4))\n"
        "Path('../scene.glb').write_bytes(struct.pack('<4s4I4s',b'glTF',2,28+len(j)+len(data),len(j),0x4E4F534A,j[:4])+j[4:]+struct.pack('<II',len(data),0x004e4942)+data)\n"
    ),
    'assets/kit/studio/gpucheck.py': (
        'from ctypes import *\n'
        'from pathlib import Path\n'
        'from PIL import Image\n'
        'from math import *\n'
        'import re,gzip,struct,json\n'
        "D=Path('../dist')\n"
        "E=CDLL('libEGL.so.1');G=CDLL('libGLESv2.so.2')\n"
        'I=c_int;P=c_void_p;U=c_uint;F=c_float\n'
        'def arr(*args):return (I*len(args))(*args)\n'
        'def ep(s,*args):\n'
        " f=getattr(E,'egl'+s);f.restype=P\n"
        ' return P(f(*args))\n'
        'W=704;H=416\n'
        "d=ep('GetPlatformDisplay',0x31DD,None,None)\n"
        'assert E.eglInitialize(d,None,None)\n'
        'cfg=P();num=I()\n'
        'assert E.eglChooseConfig(d,arr(0x3033,1,0x3040,64,0x3024,8,0x3023,8,0x3022,8,0x3025,24,0x3038),byref(cfg),1,byref(num)) and num.value\n'
        "ctx=ep('CreateContext',d,cfg,None,arr(0x3098,3,0x3038))\n"
        "s=ep('CreatePbufferSurface',d,cfg,arr(0x3057,W,0x3056,H,0x3038))\n"
        'assert E.eglMakeCurrent(d,s,s,ctx)\n'
        'p=G.glCreateProgram()\n'
        "for k,source in zip([0x8B31,0x8B30],re.findall(r'=`(#version[^`]+)`',(D/'engine.mjs').read_text())):\n"
        ' sh=G.glCreateShader(k);buf=c_char_p(source.encode());G.glShaderSource(sh,1,byref(buf),None);G.glCompileShader(sh)\n'
        " log=create_string_buffer(2000);G.glGetShaderInfoLog(sh,2000,None,log);print('shader',log.value);G.glAttachShader(p,sh)\n"
        "G.glLinkProgram(p);G.glGetProgramInfoLog(p,2000,None,log);print('link',log.value)\n"
        'G.glUseProgram(p)\n'
        'def u(k):return G.glGetUniformLocation(p,k.encode())\n'
        "G.glUniform1i(u('env'),1)\n"
        'def tex(file):\n'
        " a=U();G.glGenTextures(1,byref(a));G.glBindTexture(3553,a);im=Image.open(file).convert('RGB')\n"
        ' G.glTexImage2D(3553,0,6407,*im.size,0,6407,5121,im.tobytes())\n'
        ' G.glGenerateMipmap(3553);return a\n'
        "ts={i:tex(D/('t%d.webp'%i)) for i in (1,2,3,4,5,8,11,12,13)}\n"
        'mesh=[]\n'
        "with gzip.open(D/'scene.dat') as inp:\n"
        ' for i in range(14):\n'
        "  nv,count=struct.unpack('<II',inp.read(8));vao=U();G.glGenVertexArrays(1,byref(vao));G.glBindVertexArray(vao)\n"
        '  for kind,n in [(34962,20*nv),(34963,4*count)]:\n'
        '   b=U();G.glGenBuffers(1,byref(b));G.glBindBuffer(kind,b);G.glBufferData(kind,n,inp.read(n),35044)\n'
        '  for j,n,t,o in [(0,3,5122,0),(1,3,5120,6),(2,3,5121,9),(3,2,5122,12),(4,3,5121,16)]:\n'
        '   G.glVertexAttribPointer(j,n,t,0,20,P(o));G.glEnableVertexAttribArray(j)\n'
        '  mesh.append((i,vao,count))\n'
        ' assert not inp.read()\n'
        'G.glEnable(2929);G.glDepthFunc(515);G.glEnable(2884);G.glBlendFunc(770,771)\n'
        'G.glViewport(0,0,W,H)\n'
        'for jtest in [0,100]:\n'
        " i=jtest%100;G.glUniform1f(u('phase'),F(jtest>=100))\n"
        " name,f,x,y,a,b,z=json.loads((D/'plan.json').read_text())['stops'][i]\n"
        " G.glActiveTexture(33985);env=tex(D/(('n' if jtest>=100 else 'p')+str(i)+'.jpg'));G.glActiveTexture(33984)\n"
        ' G.glClear(16640)\n'
        " for key,v in [('fw',(sin(a)*cos(b),cos(a)*cos(b),sin(b))),('rt',(cos(a),-sin(a),0)),('up',(-sin(a)*sin(b),-cos(a)*sin(b),cos(b))),('origin',(x,y,z))]:\n"
        '  G.glUniform3f(u(key),*map(F,v))\n'
        " G.glUniform2f(u('scale'),F(tan(.663225)*W/H),F(tan(.663225)))\n"
        " G.glBindVertexArray(0);G.glBindTexture(3553,ts[1]);G.glUniform1i(u('mode'),-1);G.glDrawArrays(4,0,3)\n"
        ' for j,vao,count in sorted(mesh,key=lambda e:e[0]==7):\n'
        '  if j==7:G.glEnable(3042)\n'
        "  G.glBindVertexArray(vao);G.glUniform1i(u('mode'),j);G.glBindTexture(3553,ts.get(j,ts[1]))\n"
        '  G.glDrawElements(4,count,5125,None)\n'
        ' G.glDisable(3042);a=create_string_buffer(4*W*H);G.glReadPixels(0,0,W,H,6408,5121,a)\n'
        " print(i,name,'GL error',G.glGetError())\n"
        " Image.frombytes('RGBA',(W,H),a.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB').save('gl%03d.jpg'%jtest,quality=95)\n"
        ' G.glDeleteTextures(1,byref(env))\n'
    ),
    'assets/kit/studio/model.py': (
        'from math import *\n'
        'import numpy as np, json, random, os\n'
        'from functools import lru_cache\n'
        'random.seed(32)\n'
        "aerial_lod=os.environ.get('TOUR_LOD')=='1'\n"
        'vs=[];fs=[];nv=0; lamps=[]; collide=[]; paths=[]; stops=[];entries=[]\n'
        "mirrors=[]; F=0; Z=0; step=float(os.getenv('STEP','.108'))\n"
        "ivory='f0e7d7';wall='e7dece';oak='926043';dark='422d23';bronze='b88a52';iron='282729';clay='b35e39';cream='ead7bc';sage='455b50';linen='d7c3a6';stone='c6ae90';white='faf6ec';slate='303839';glass='23333a';tile='c7b69e';fac='d8c19f'\n"
        '@lru_cache(None)\n'
        'def rgb(col):return np.array([pow(int(col[i:i+2],16)/255,2.2) for i in (0,2,4)])\n'
        '@lru_cache(None)\n'
        'def rot(r):return np.array([[cos(r),sin(r),0],[-sin(r),cos(r),0],[0,0,1]])\n'
        'def mesh(p,n,uv,f,col,m,r,x,y,z):\n'
        ' global nv\n'
        " P=np.empty((len(p),12),'f');P[:,:3]=p@rot(r)+[x,y,z+Z];P[:,3:6]=n@rot(r);P[:,6:9]=rgb(col);P[:,9:11]=uv;P[:,11]=m\n"
        ' vs.append(P);fs.append(f+nv);nv+=len(p)\n'
        '@lru_cache(None)\n'
        'def faces(w,h):\n'
        " a=np.arange(w*h,dtype='i').reshape(h,w)[:-1,:-1].reshape(-1,1)\n"
        " return (a+np.array([0,1,w,w,1,w+1],dtype='i')).reshape(-1,3)\n"
        'def coords(l,be,s):\n'
        ' a=l/2; k=max(1,ceil((l-2*be)/s));t=np.linspace(-a+be,a-be,k+1)\n'
        ' if not be:return t\n'
        ' return np.r_[-a,-a+be*.45,t,a-be*.45,a]\n'
        '@lru_cache(2800)\n'
        'def block(w,d,h,be,s,m):\n'
        ' sizes=np.array([w,d,h]);pp=[];nn=[];tt=[];ff=[];k=0\n'
        ' for i,j,l in [(0,1,2),(1,2,0),(2,0,1)]:\n'
        '  a=coords(sizes[i],be,s);b=coords(sizes[j],be,s)\n'
        '  for sign in [-1,1]:\n'
        '   u,v=np.meshgrid(a*sign,b);p=np.empty((u.size,3));p[:,i]=u.ravel();p[:,j]=v.ravel();p[:,l]=sign*sizes[l]/2\n'
        '   n=np.zeros_like(p);n[:,l]=sign\n'
        '   if be:\n'
        '    c=np.clip(p,-sizes/2+be,sizes/2-be);n=p-c;n/=np.linalg.norm(n,axis=1)[:,None];p=c+n*be\n'
        '   uv=p[:,[0,1] if l==2 else [1,2] if l==0 else [0,2]]\n'
        '   if m==11:uv[:,1]*=-1\n'
        '   if m in [4,11]:uv=uv/(sizes[[0,1] if l==2 else [1,2] if l==0 else [0,2]])+[.5,.5]\n'
        '   else:uv=uv/{1:1.8,2:1.45,3:.8,5:2.1,8:.90,12:2,13:.72}.get(m,1)\n'
        '   ff.append(faces(len(a),len(b))+k);pp.append(p);nn.append(n);tt.append(uv);k+=len(p)\n'
        ' return np.vstack(pp),np.vstack(nn),np.vstack(tt),np.vstack(ff)\n'
        'def B(x,y,z,w,d,h,c=wall,m=1,be=0,r=0,solid=False,s=0):\n'
        ' if aerial_lod:be=0\n'
        ' if min(w,d,h)<.00001:return\n'
        ' if not s:s=step if w*d+w*h+h*d>1.25 else max(.16,step)\n'
        ' p,n,uv,f=block(w,d,h,min(be,w*.475,d*.475,h*.475),s,m)\n'
        ' if m in [5,8,13,2]:uv=uv+[(x if w>d or m in [8,13] else y)/(.9 if m==8 else .72 if m==13 else 2.1),((y if m in [8,13] else z+h/2)/(.90 if m==8 else .72 if m==13 else 2.1))]\n'
        ' mesh(p,n,uv,f,c,m,r,x,y,z+h/2)\n'
        ' if solid:collide.append([F,x,y,w,d,r])\n'
        'def cyl(x,y,z,rad,h,c=bronze,m=10,top=None,k=24):\n'
        ' if aerial_lod:k=min(k,8 if rad<.25 else 12)\n'
        ' R=top if top!=None else rad\n'
        ' a=np.linspace(0,2*pi,k+1);v=np.stack((np.cos(a),np.sin(a),a*0),1)\n'
        ' levels=max(2,ceil(h/.18)+1);t=np.linspace(0,1,levels)\n'
        ' p=np.vstack([v*.00001,v*rad]+[v*(rad+(R-rad)*q)+[0,0,q*h] for q in t]+[v*R+[0,0,h],v*.00001+[0,0,h]])\n'
        ' n=np.vstack([v*0-[0,0,1]]*2+[(v+[0,0,(rad-R)/h])/hypot(1,(rad-R)/h)]*levels+[v*0+[0,0,1]]*2)\n'
        ' mesh(p,n,p[:,:2],faces(k+1,levels+4),c,m,0,x,y,z)\n'
        '@lru_cache(None)\n'
        'def sph(k):\n'
        ' u,t=np.meshgrid(np.linspace(0,2*pi,k+1),np.linspace(-pi/2,pi/2,k//2+1));u=u.ravel();t=t.ravel()\n'
        ' n=np.stack((np.cos(u)*np.cos(t),np.sin(u)*np.cos(t),np.sin(t)),1)\n'
        ' return n,faces(k+1,k//2+1)\n'
        'def ball(x,y,z,w,d,h,c,m=1,r=0,k=14,tilt=0):\n'
        ' if aerial_lod:k=4 if min(w,d,h)<.10 else min(k,8)\n'
        ' a,f=sph(k);sz=[w/2,d/2,h/2];n=a/sz;n/=np.linalg.norm(n,axis=1)[:,None];T=np.array([[cos(tilt),0,sin(tilt)],[0,1,0],[-sin(tilt),0,cos(tilt)]])\n'
        ' mesh(a*sz@T,n@T,a[:,:2],f,c,m,r,x,y,z)\n'
        'def L(x,y,z,w=2,r=.64,color=(1,.736,.49)):lamps.append([x,y,z+Z,*[v*w for v in color],r])\n'
        'def local(x,y,r):\n'
        ' def t(a,b):return x+a*cos(r)-b*sin(r),y+a*sin(r)+b*cos(r)\n'
        ' def b(a,d,z,w,l,h,c=wall,m=1,be=0,rr=0,solid=False):B(*t(a,d),z,w,l,h,c,m,be,r+rr,solid)\n'
        ' return b,t\n'
        'def floor(n):\n'
        ' global F,Z\n'
        " F=n;Z=levels[n]['z']\n"
        'def rect(x1,x2,y1,y2,z,h,c=tile,m=8):B((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,h,c,m)\n'
        'def wallrun(vertical,p,a,b,op=(),ex=0,height=3.23,th=.154):\n'
        ' # positive ex offsets finish to positive X or Y\n'
        ' def panel(l,u,z,h,off=0,t=th,c=wall,m=1,solid=False):\n'
        '  mid=(l+u)/2;length=u-l\n'
        '  if vertical:B(p+off,mid,z,t,length,h,c,m,0,0,solid)\n'
        '  else:B(mid,p+off,z,length,t,h,c,m,0,0,solid)\n'
        ' def piece(l,u,z,h):\n'
        '  if u-l<.001 or h<.001:return\n'
        '  panel(l,u,z,h,solid=(z<1.78))\n'
        '  if ex:panel(l,u,z,h,ex*(th/2+.012),.022,fac,5)\n'
        '  if z==0 and height>2:\n'
        '   for side in [-1,1]:\n'
        "    if side!=ex:panel(l,u,.002,.092,side*(th/2+.007),.014,'a38c74',2)\n"
        ' if height>0:paths.append([F,vertical,p,a,b,op])\n'
        ' for mid,w,bot,top,kind in op:\n'
        '  l=mid-w/2;u=mid+w/2\n'
        '  piece(a,l,0,height);piece(l,u,0,bot);piece(l,u,top,height-top);a=u\n'
        '  x,y=(p,mid) if vertical else (mid,p)\n'
        '  rot0=pi/2 if vertical else 0\n'
        '  b0,t=local(x,y,rot0)\n'
        '  if kind=="gap":continue\n'
        "  window=kind=='win'; frame=white if ex else dark\n"
        '  for j in [-1,1]:\n'
        '   b0(j*(w/2-.024),0,bot,.051,.195,top-bot,frame,2 if not ex else 0)\n'
        '   b0(j*(w/2+.018),0,bot,.053,.185,top-bot,frame,2 if not ex else 0)\n'
        '  b0(0,0,top-.047,w+.083,.196,.055,frame,0)\n'
        '  if window:\n'
        '   b0(0,0,bot,w+.1,.255,.07,white,12)\n'
        '   for j in range(1,3 if w>1.9 else 2):b0(-w/2+w*j/(3 if w>1.9 else 2),0,bot,.055,.14,top-bot,white,0)\n'
        '   b0(0,0,bot+.07,w-.1,.009,top-bot-.12,glass,7)\n'
        '   if top-bot>1.6:b0(0,0,bot+.52,w,.135,.047,white,0)\n'
        "   if top>2.25 and w>1.1 and levels[F].get('curtains',False):\n"
        '    off=ex if vertical else -ex\n'
        '    for j in [-1,1]:\n'
        '     for k in range(10):\n'
        '      tx=j*(w*.5+.25-k*.055)\n'
        "      b0(tx,off*(.208+.034*cos(k*pi)),.029,.092,.099,min(3.073,height-.06),['d9c9b3','ece1cd'][k%2],3,.043)\n"
        "  elif kind=='gap':pass\n"
        '  else:\n'
        '   stile=.047;h=top-.058\n'
        '   # jamb axes u = X on Y-walls, u = Y on X-walls, local +v toward +Y or -X\n'
        "   if isinstance(kind,str) and kind.startswith('slider'):\n"
        "    sign=-1 if kind=='slider-' else 1\n"
        '    for i in [-1,1]:\n'
        '     u=sign*(w*.25-.023)\n'
        '     v=.041*i\n'
        '     length=w*.5-.045\n'
        "     b0(u,v,.044,length-.068,.01,h-.083,'6a929e',7)\n"
        '     for j in [-1,1]:b0(u+j*(length-.041)*.5,v,.02,.041,.048,h,white,0,.005)\n'
        '     for z in [.021,h-.045]:b0(u,v,z,length,.046,.066,white,0,.004)\n'
        '     for z in [.003,h+.02]:b0(0,v,z,w-.09,.038,.015,iron,10)\n'
        '     b0(.074*sign,i*.083,.886,.028,.035,.32,bronze,10,.009)\n'
        '    cx,cy=t(u,0)\n'
        '    collide.append([F,cx,cy,length,.128,rot0])\n'
        '    entries.append([F,vertical,p,mid,w,kind,mid-sign*w*.25,0,0])\n'
        '   else:\n'
        "    if kind=='portal':\n"
        '     entries.append([F,vertical,p,mid,w,kind,mid,0,0])\n'
        '     continue\n'
        '    hinge,opening,finish=kind\n'
        '    length=w-.136\n'
        '    pivot=hinge*(w/2-.086)\n'
        '    # Swing to a full right angle around a pin just proud of the jamb.\n'
        '    pin=.104*opening\n'
        "    c=white if finish=='white' else '915e3e'\n"
        '    for z in [.175,1.083,2.06]:\n'
        '     cx,cy=t(pivot+hinge*.024,pin)\n'
        '     cyl(cx,cy,z,.013,.162,bronze,10,k=12)\n'
        '     b0(pivot+hinge*.02,pin,z,.052,.022,.151,bronze,10,.004)\n'
        "    b0(pivot,pin+opening*length/2,.015,.048,length,h-.013,c,0 if finish=='white' else 2,.009,solid=True)\n"
        '    for side in [-1,1]:\n'
        '     for z in [.355,.872,1.389,1.906]:\n'
        "      b0(pivot+side*.024,pin+opening*length/2,z,.002,length-.03,.006,'c9c5b9' if finish=='white' else dark,2)\n"
        '     at=pin+opening*(length-.081)\n'
        '     b0(pivot+side*.03,at,.936,.015,.059,.172,bronze,10,.005)\n'
        '     b0(pivot+side*.055,at,1.029,.057,.032,.031,bronze,10,.005)\n'
        '     b0(pivot+side*.08,at-opening*.055,1.029,.024,.144,.027,bronze,10,.008)\n'
        '    entries.append([F,vertical,p,mid,w,finish,mid,mid+pivot,opening*(-1 if vertical else 1)])\n'
        ' piece(a,b,0,height)\n'
        'def X(p,a,b,op=(),ex=0,**kw):wallrun(True,p,a,b,op,ex,**kw)\n'
        'def Y(p,a,b,op=(),ex=0,**kw):wallrun(False,p,a,b,op,ex,**kw)\n'
        "def door(a,w=1.03,hinge=-1,opening=1,c='oak'):return a,w,0,2.45,(hinge,opening,c)\n"
        "def slider(a,w,sign='+'):return a,w,0,2.45,'slider'+sign\n"
        "def portal(a,w):return a,w,0,2.45,'portal'\n"
        "def win(a,w=1.45,h=.68,t=2.65):return a,w,h,t,'win'\n"
        'def ceiling(x,y,w,d,style=True):\n'
        ' # inset cove and spots\n'
        ' for j in (-1,1):\n'
        '  B(x+j*(w/2-.14),y,3.07,.28,d,.153,ivory)\n'
        '  B(x,y+j*(d/2-.14),3.07,w-.56,.28,.153,ivory)\n'
        "  B(x+j*(w/2-.29),y,3.125,.024,d-.55,.055,'ffcd83',6)\n"
        "  B(x,y+j*(d/2-.29),3.125,w-.56,.024,.055,'ffcd83',6)\n"
        '  for k in (-1,1):\n'
        '   a=x+j*(w/2-.15);b=y+k*(d*.29)\n'
        "   cyl(a,b,3.058,.069,.012,iron,0);cyl(a,b,3.053,.048,.006,'ffe2a4',6)\n"
        '   L(a-j*.05,b,2.96,.58,.14)\n'
        ' L(x,y,2.88,2.5,.78)\n'
        " if style=='cluster':\n"
        '  for j in range(15):\n'
        '   a=j*2.4;r=.3+.052*(j%6);u=x+r*cos(a);v=y+r*sin(a);z=2.17+.25*sin(j*2.018)\n'
        '   cyl(u,v,z,.006,3.23-z,bronze,10,k=6)\n'
        '   cyl(u,v,z,.046,.084,bronze,10)\n'
        "   ball(u,v,z-.04,.16,.16,.187,'ffecbc',6,k=18)\n"
        " elif style=='ring':\n"
        '  cyl(x,y,3.185,.152,.043,bronze,10)\n'
        '  for j in range(3):\n'
        '   a=j*2*pi/3\n'
        '   cyl(x+.41*cos(a),y+.41*sin(a),2.573,.006,.658,bronze,10,k=6)\n'
        "  cyl(x,y,2.468,.573,.225,'d1b087' if F!=2 else sage,3,.526,56)\n"
        "  cyl(x,y,2.457,.542,.015,'ffe7ae',6,k=56)\n"
        '  cyl(x,y,2.446,.128,.013,bronze,10,k=36)\n'
        ' elif style:\n'
        '  for j in [-1,1]:cyl(x+j*.38,y,2.46,.009,.77,iron,0,k=8)\n'
        '  B(x,y,2.43,1.31,.054,.055,bronze,10,.015)\n'
        '  for i in range(7):\n'
        '   q=x+(i-3)*.19;z=2.19+.11*sin(i*4)\n'
        "   cyl(q,y,z,.012,2.46-z);ball(q,y,z,.155,.155,.155,'ffedcc',6,k=20)\n"
        'def plant(x,y,z=0,scale=1):\n'
        ' collide.append([F,x,y,.35*scale,.35*scale,0])\n'
        ' s=scale\n'
        " cyl(x,y,z,.165*s,.36*s,'af8365',1,.224*s);cyl(x,y,z+.356*s,.206*s,.01,dark,1)\n"
        ' for i in range(5):\n'
        '  a=i*2.4;u=x+.118*s*cos(a);v=y+.118*s*sin(a);h=random.uniform(.52,1.26)*s\n'
        "  cyl(u,v,z+.33*s,.016*s,h,'614930',2,.005*s,7)\n"
        '  for j in range(19):\n'
        '   r=j*2.39+a;b=.12*s*random.uniform(.55,1.5)\n'
        "   ball(u+cos(r)*b,v+sin(r)*b,z+.32*s+h*(.26+.74*j/18),s*.307,s*.078,s*.021,random.choice(['54663e','657345','354523','7c8852']),0,r,8,.27+j*.02)\n"
        'def book(x,y,z,r=0):\n'
        ' for i,c in enumerate([dark,ivory,clay]):\n'
        '  B(x,y,z+.033*i,.27,.19,.032,c,0,.003,r+i*.108)\n'
        'def vase(x,y,z,s=1):\n'
        " ball(x,y,z+.16*s,.25*s,.25*s,.32*s,'a86440',1,k=20);cyl(x,y,z+.26*s,.061*s,.1*s,'a86440',1,.052*s)\n"
        ' cyl(x,y,z+.36*s,.045*s,.004,dark,0)\n'
        ' for i in range(5):\n'
        '  a=i*2.4;u=x+.039*s*cos(a);v=y+.039*s*sin(a);h=(.2+i*.04)*s\n'
        '  cyl(u,v,z+.31*s,.0035*s,h,sage,0,k=6)\n'
        '  for j in range(4):\n'
        '   t=j*2.4+a;ball(u+cos(t)*.055*s,v+sin(t)*.055*s,z+.33*s+h*(.4+j*.2),.17*s,.045*s,.014*s,sage,1,t,8,.58)\n'
        'def art(x,y,r=0,w=1.34):\n'
        ' b,t=local(x,y,r)\n'
        ' b(0,0,1.6-w*.44,w,.052,w*.94,dark,2)\n'
        ' b(0,-.029,1.63-w*.44,w-.06,.015,w*.94-.06,white,11)\n'
        "def rug(x,y,w,d,c='b6997b'):B(x,y,.005,w,d,.018,c,4,.005)\n"
        "def sofa(x,y,r,length=2.9,c='e0cfb7'):\n"
        ' b,t=local(x,y,r);l=length\n'
        ' b(0,0,.045,l-.18,.78,.16,dark,2,.035,solid=True);b(0,0,.135,l,.9,.244,c,3,.09)\n'
        ' b(0,.335,.28,l,.266,.62,c,3,.105)\n'
        ' for j in [-1,1]:b(j*(l/2-.115),-.02,.225,.23,.89,.454,c,3,.092)\n'
        ' n=max(1,round(l/.97));w=(l-.42)/n\n'
        ' for i in range(n):\n'
        '  a=(i-(n-1)/2)*w\n'
        '  b(a,-.115,.297,w-.007,.73,.204,c,3,.078)\n'
        '  b(a,.224,.457,w-.015,.25,.51,c,3,.112)\n'
        ' for j in [-1,1] if n>1 else [1]:\n'
        '  b((l/2-.44)*j,-.048,.472,.43,.195,.43,clay if j<0 else sage,3,.09,.25*j)\n'
        "  if n>2:b((l/2-.74)*j,-.087,.48,.38,.187,.32,'f0deba',3,.087,-j*.12)\n"
        'def coffee(x,y):\n'
        ' for i in [-1,1]:\n'
        '  a=x+i*.235;b=y+i*.27;h=.33+.118*(i>0)\n'
        '  cyl(a,b,.022,.28,h,dark,2,.22,40);cyl(a,b,h,.431,.061,ivory if i==1 else oak,12 if i==1 else 2,k=56)\n'
        '  if i>0:vase(a,b,h+.062,.76)\n'
        '  else:book(a,b,h+.062,.38)\n'
        ' collide.append([F,x,y,1.03,1.13,0])\n'
        'def tv(x,y,r,w=2.9):\n'
        ' b,t=local(x,y,r)\n'
        ' b(0,0,0,w,.07,3.09,oak,2)\n'
        ' for i in range(12):b(-w*.5+.03+i*.053,-.047,.12,.029,.042,2.91,dark,2)\n'
        " b(.2,-.054,.37,w-.7,.083,2.53,'bbab99',12)\n"
        ' b(.2,-.118,1.015,1.68,.08,.973,iron,0,.024)\n'
        " b(.2,-.16,1.038,1.635,.008,.927,'14191d',7)\n"
        ' b(0,-.22,.181,w-.1,.417,.332,dark,2,.019,solid=True)\n'
        ' for j in range(4):b((j-1.5)*(w-.1)/4,-.43,.2,(w-.1)/4-.01,.03,.291,oak,2)\n'
        " b(0,-.39,.144,w-.18,.02,.025,'ffc575',6);book(*t(.58,-.275),.513);vase(*t(-.92,-.28),.513,.79)\n"
        ' L(*t(0,-.392),.126,.37,.15)\n'
        'def bowl(x,y,z,w,d,r):\n'
        ' # Lathed bowl. Profile runs from the underside around the lip to the recessed drain.\n'
        ' a=np.linspace(0,2*pi,49)\n'
        ' rings=[(.4,0),(.72,.015),(.96,.099),(1,.133),(.984,.143),(.929,.142),(.89,.119),(.72,.063),(.47,.036),(.1,.019),(.01,.018)]\n'
        ' p=np.array([np.stack([k*w*np.cos(a),k*d*np.sin(a),np.full_like(a,h)],axis=1) for k,h in rings])\n'
        ' du=np.roll(p[:,:-1],-1,1)-np.roll(p[:,:-1],1,1)\n'
        ' n=np.cross(du,np.gradient(p[:,:-1],axis=0));n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),.00001)\n'
        ' n=np.concatenate([n,n[:,:1]],axis=1).reshape(-1,3);p=p.reshape(-1,3)\n'
        ' mesh(p,n,p[:,:2],faces(49,len(rings)),white,0,r,x,y,z)\n'
        ' cyl(x,y,z+.018,.022,.006,bronze,10)\n'
        'def fixture(x,y,r,wide=1.0):\n'
        ' mirrors.append([x-.156*sin(r),y+.156*cos(r),Z+1.72,sin(r),-cos(r)])\n'
        ' b,t=local(x,y,r)\n'
        ' b(0,0,.28,wide,.46,.55,oak,2,.025,solid=True)\n'
        ' b(0,0,.83,wide+.02,.49,.07,ivory,12,.017)\n'
        ' bowl(*t(0,-.032),.903,.265,.168,r)\n'
        ' cyl(*t(0,.13),.88,.02,.305)\n'
        ' b(0,.033,1.162,.037,.211,.041,bronze,10,.01)\n'
        " b(0,.198,1.12,wide*.87,.029,1.21,'ffd596',6,.012)\n"
        ' b(0,.173,1.15,wide*.82,.034,1.15,slate,9,.015)\n'
        ' L(*t(0,-.13),2.32,.64)\n'
        'def wc(x,y,r=0):\n'
        ' b,t=local(x,y,r)\n'
        ' b(0,.2,.05,.398,.186,.766,white,1,.064,solid=True)\n'
        ' ball(x,y,.259,.415,.618,.407,white,12,r)\n'
        ' b(0,-.08,.438,.415,.543,.061,white,0,.03)\n'
        'def bedroom(x,y,r,w,c,n):\n'
        ' b,t=local(x,y,r)\n'
        " b(0,.02,.02,w+.31,2.14,.297,'8b735e',3,.11,solid=True)\n"
        ' b(0,.84,.008,w+1.48,.108,2.67,oak,2)\n'
        ' for i in range(10):b((i-4.5)*(w+1.41)/10,.738,.162,(w+1.41)/10-.011,.142,1.37,c,3,.047)\n'
        " b(0,.759,1.525,w+1.4,.03,.033,'ffda93',6)\n"
        ' b(0,-.076,.281,w+.14,2.06,.367,white,3,.133)\n'
        " b(0,-.414,.444,w+.235,1.49,.236,{1:ivory,2:'cbd4bd',4:'97a8b4',5:'dcc2a8'}.get(n,cream),3,.105)\n"
        ' b(0,-.78,.593,w+.276,.536,.087,c,3,.042)\n'
        ' for j in range(8):b(0,-1.02+.066*j,.669,w+.24,.053,.017,cream if j in (1,6) and n in (2,5) else c,3,.008)\n'
        ' if n==4:\n'
        '  for j in range(11):b((j-5)*.15,-.775,.681,.021,.518,.008,white,3)\n'
        ' for j in [-1,1]:\n'
        '  b(j*w*.24,.459,.597,w*.474,.461,.203,white,3,.098,j*.067)\n'
        '  b(j*w*.21,.32,.699,w*.41,.372,.17,cream,3,.081,-j*.09)\n'
        '  b(j*w*.20,.166,.641,w*.34,.221,.207,c,3,.094)\n'
        '  u=j*(w/2+.427);b(u,.429,.04,.49,.462,.511,dark,2,.027,solid=True)\n'
        '  b(u,.191,.178,.45,.021,.314,oak,2);b(u,.176,.35,.17,.03,.024,bronze,10)\n'
        '  a,d=t(u,.39);cyl(a,d,.55,.113,.04);cyl(a,d,.59,.016,.294)\n'
        "  cyl(a,d,.857,.172,.216,'ffdc98',6,.108)\n"
        '  L(a,d,1.126,.58,.18)\n'
        ' if n==1:\n'
        '  for q in [-.49,.49]:\n'
        '   b(q,.739,1.698,.87,.052,.712,dark,2)\n'
        '   b(q,.71,1.731,.802,.017,.642,ivory,11)\n'
        ' elif n==4:\n'
        '  for j in range(22):b((j-10.5)*.109,.769,1.62,.036,.064,1.016,dark,2)\n'
        ' else:\n'
        '  b(0,.758,1.665,1.601,.15,.042,dark,2)\n'
        '  vase(*t(.421,.74),1.708,.67);book(*t(-.461,.742),1.709,r)\n'
        '\n'
        " rug(x,y,2.915 if not r else 2.72,2.74,'b1987b')\n"
        'def closet(x,y,r,l):\n'
        ' b,t=local(x,y,r);b(0,0,0,l,.56,2.82,dark,2,solid=True)\n'
        ' for i in range(4):\n'
        '  q=l*(i-1.5)/4\n'
        '  b(q,-.29,.081,l/4-.012,.054,2.66,oak,2,.01)\n'
        '  b(q+(-1 if i%2 else 1)*(l/8-.061),-.33,.79,.018,.03,1.13,bronze,10)\n'
        '\n'
        'def stop(name,f,x,y,tx,ty,p=-.135,h=1.585):\n'
        ' stops.append([name,f,x,y,atan2(tx-x,ty-y),p,h+levels[f]["z"]])\n'
        '\n'
        'def rod(a,b,r,c,m=0,top=None,k=9):\n'
        ' if aerial_lod:k=5\n'
        ' a,b=np.array(a),np.array(b);d=b-a;axis=d/np.linalg.norm(d)\n'
        ' u=np.cross(axis,[0,0,1] if abs(axis[2])<.96 else [0,1,0]);u/=np.linalg.norm(u);v=np.cross(axis,u)\n'
        ' t=np.linspace(0,2*pi,k+1)[:,None];n=u*np.cos(t)+v*np.sin(t)\n'
        ' R=top if top!=None else r\n'
        ' lv=max(2,ceil(np.linalg.norm(d)/.17)+1)\n'
        ' p=np.vstack([a+d*q+n*(r+q*(R-r)) for q in np.linspace(0,1,lv)])\n'
        ' mesh(p,np.tile(n,(lv,1)),p[:,[0,2]],faces(k+1,lv),c,m,0,0,0,0)\n'
        '\n'
        'def tree(x,y,h=3.5):\n'
        ' collide.append([F,x,y,.28,.28,0])\n'
        " rod([x,y,-.04],[x+.085,y,h*.575],.122,'624a33',2,.077,12)\n"
        ' for i in range(11):\n'
        '  a=i*2.4; r=h*random.uniform(.1,.295);u=x+r*cos(a);v=y+r*sin(a)\n'
        '  z=h*(.56+i*.04)\n'
        "  rod([x+.06,y,h*(.32+.02*i)],[u,v,z],.051,'705739',2,.017)\n"
        '  for k in range(5):\n'
        '   ang=k*2.39;ax=u+.355*cos(ang);ay=v+.355*sin(ang);az=z+random.uniform(-.12,.35)\n'
        "   rod([u,v,z],[ax,ay,az],.017,'755c3a',2,.004,6)\n"
        '   for j in range(29):\n'
        '    t=j*2.4;w=random.uniform(.045,.38)\n'
        "    ball(ax+w*cos(t),ay+w*sin(t),az+random.uniform(-.21,.19),.34,.101,.031,random.choice(['5f712d','889342','6b7d3e','384529','515e2e']),0,t,6,random.uniform(-.3,.82))\n"
        '\n'
        'def bush(x,y,s=1):\n'
        ' for i in range(14):\n'
        '  a=i*2.39\n'
        "  ball(x+.115*s*cos(a),y+.115*s*sin(a),s*.166,.51*s,.09*s,.039*s,random.choice(['56622d','7f974c','89874d','3f5629']),0,a,6,.45+i*.069)\n"
        '\n'
        'def lawn(a,b,c,d):\n'
        " rect(a,b,c,d,-.052,.052,'728048',3)\n"
        ' for j in range(0,int((d-c)*2)):\n'
        "  B((a+b)/2,c+j*.5+.25,.0009,b-a,.499,.002,['76854a','718045'][j%2],3,s=.45)\n"
        '\n'
        'def bollard(x,y):\n'
        ' B(x,y,0,.112,.112,.45,iron,0,.012)\n'
        " B(x,y,.45,.096,.096,.096,'ffde91',6)\n"
        ' B(x,y,.546,.117,.117,.034,iron,0)\n'
        ' L(x,y,.531,.75,.16)\n'
        '\n'
        'def vehicle(x,y):\n'
        ' # Compact pearl saloon with tapered body and panoramic glazing\n'
        " shell='b9bdba';tyre='17191a';rim='a7a69f'\n"
        ' collide.append([F,x,y,1.88,4.49,0])\n'
        ' def profile(rows,c,m,k=36):\n'
        '  pts=[]\n'
        '  for z,front,end,r in rows:\n'
        '   for a in np.linspace(0,2*pi,k+1):\n'
        '    ox=copysign(abs(cos(a))**.52,cos(a));oy=copysign(abs(sin(a))**.52,sin(a))\n'
        '    pts.append([ox*r*(1-.052*abs(oy)**3),(front+end)*.5+oy*(end-front)*.5,z])\n'
        '  p=np.array(pts).reshape(-1,k+1,3)\n'
        '  U=np.roll(p[:,:k],-1,1)-np.roll(p[:,:k],1,1)\n'
        '  n=np.cross(U,np.gradient(p[:,:k],axis=0));n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),.0001)\n'
        '  n=np.concatenate([n,n[:,:1]],axis=1)\n'
        '  v=p.reshape(-1,3)\n'
        '  mesh(v,n.reshape(-1,3),v[:,:2],faces(k+1,len(rows)),c,m,0,x,y,0)\n'
        ' profile([(.16,-2,2,.74),(.209,-2.18,2.146,.856),(.347,-2.262,2.198,.911),(.565,-2.227,2.19,.933),(.739,-2.123,2.231,.918),(.842,-1.64,2.18,.883),(.924,-.966,1.79,.864),(.944,-.766,1.328,.831),(.955,-.71,1.23,.05)],shell,8)\n'
        " profile([(.856,-1.333,1.76,.866),(.932,-1.19,1.681,.874),(1.236,-.74,1.186,.783),(1.374,-.464,.913,.73),(1.431,-.298,.743,.664),(1.456,-.06,.538,.52),(1.462,.12,.34,.035)],'1a2933',7)\n"
        ' B(x,y+.204,1.347,1.411,1.234,.106,shell,8,.052)\n'
        " B(x,y+.22,1.443,1.114,.926,.028,'192327',7,.013)\n"
        ' for j in [-1,1]:\n'
        '  for k in [-1,1]:\n'
        '   a=x+j*.859;b=y+k*1.421\n'
        '   rod([a-j*.094,b,.325],[a+j*.119,b,.325],.354,tyre,0,k=38)\n'
        '   for q,r,col,m in [(.119,.349,tyre,0),(.126,.256,rim,10),(.133,.223,iron,0),(.151,.077,rim,10)]:\n'
        '    ball(a+j*q,b,.325,.013,r*2,r*2,col,m,0,32)\n'
        '   for t in np.arange(10)*pi/5:\n'
        '    rod([a+j*.147,b+.046*cos(t),.325+.046*sin(t)],[a+j*.143,b+.243*cos(t+.18),.325+.243*sin(t+.18)],.019,rim,10,.011)\n'
        '  B(x+j*.922,y,.216,.039,2.102,.047,iron,10,.012)\n'
        '  rod([x+j*.871,y+.18,.912],[x+j*.736,y+.21,1.398],.037,iron)\n'
        '  rod([x+j*.868,y-1.128,.903],[x+j*.65,y-.394,1.406],.027,shell,8)\n'
        '  rod([x+j*.855,y+1.555,.9],[x+j*.673,y+.811,1.4],.046,shell,8)\n'
        '  for k in [-.143,.857]:B(x+j*.922,y+k,.771,.049,.192,.034,rim,10,.011)\n'
        '  ball(x+j*.974,y-.863,.995,.253,.286,.131,shell,8,0,20)\n'
        "  B(x+j*.548,y-2.137,.566,.474,.107,.129,'3f4648',7,.044,j*.154)\n"
        "  B(x+j*.548,y-2.191,.626,.439,.038,.037,'f0f7ff',6,.009,j*.154)\n"
        "  B(x+j*.531,y+2.174,.655,.512,.092,.145,'912323',8,.038,-j*.205)\n"
        "  B(x+j*.527,y+2.227,.692,.452,.034,.028,'dc4131',6,.01,-j*.205)\n"
        ' B(x,y-2.215,.253,.862,.101,.331,tyre,0,.04)\n'
        ' for j in range(6): B(x,y-2.272,.268+j*.05,.815,.028,.012,slate,10)\n'
        " B(x,y+2.221,.413,.487,.034,.153,'c3c1b3',1,.005)\n"
        '\n'
        'def shower(x,y,r=0):\n'
        ' b,t=local(x,y,r)\n'
        " b(0,0,.014,.749,.671,.044,'aea28f',12,.016)\n"
        ' b(0,.268,.057,.218,.065,.009,iron,10)\n'
        ' b(0,.282,1.012,.389,.09,.084,bronze,10,.021)\n'
        ' cyl(*t(0,.26),1.05,.018,1.163,bronze,10)\n'
        ' b(0,.084,2.173,.035,.396,.047,bronze,10)\n'
        ' cyl(*t(0,-.074),2.148,.129,.038,bronze,10)\n'
        " b(.329,.102,.058,.017,.442,2.101,'809998',7)\n"
        ' b(.329,-.119,.058,.029,.029,2.11,bronze,10)\n'
        '\n'
        'def handle(x,y,z=1.01,r=0):\n'
        ' b,t=local(x,y,r)\n'
        ' b(0,0,z,.063,.079,.214,bronze,10,.009)\n'
        ' b(.062,0,z+.117,.16,.109,.036,bronze,10,.011)\n'
        '\n'
        '# Project assembly. Keep private source notes out of the web plan.\n'
        'from pathlib import Path\n'
        "project=json.loads(Path('../project.json').read_text('utf8'))\n"
        "levels=project['levels']\n"
        "if project.get('units')!='m':raise ValueError('Normalize to metres first')\n"
        "if not levels or levels[0]['z']!=0:raise ValueError('Ground datum must be 0')\n"
        'checks=[];publicLevels=[];viewIds=[];areas=[]\n'
        'def require(value,msg):\n'
        ' if not value:raise ValueError(msg)\n'
        'def slab(box,z,thick,m=8):\n'
        ' a,b,c,d=box\n'
        " require(c>a and d>b,'Slabs need increasing bounds')\n"
        ' rect(a,c,b,d,z,thick,tile if m==8 else ivory,m)\n'
        'def object_at(item):\n'
        ' kind,x,y,*args=item\n'
        " if kind=='box':\n"
        '  z,w,d,h,color,material,solid,*rotation=args\n'
        '  B(x,y,z,w,d,h,color,material,.012,radians(rotation[0] if rotation else 0),solid)\n'
        " elif kind in ('tree','plant','light','vehicle','bollard','bush','rug','coffee'):\n"
        "  {'tree':tree,'plant':plant,'light':L,'vehicle':vehicle,'bollard':bollard,'bush':bush,'rug':rug,'coffee':coffee}[kind](x,y,*args)\n"
        ' else:\n'
        '  r=radians(args.pop(0))\n'
        "  if kind=='bed':bedroom(x,y,r,*args)\n"
        "  elif kind in ('sofa','art','tv','closet','sink','wc','shower'):\n"
        "   {'sofa':sofa,'art':art,'tv':tv,'closet':closet,'sink':fixture,'wc':wc,'shower':shower}[kind](x,y,r,*args)\n"
        "  elif kind=='counter':\n"
        '   w=args[0];b,t=local(x,y,r)\n'
        '   b(0,0,.035,w,.63,.83,oak,2,.018,solid=True)\n'
        '   b(0,0,.865,w+.04,.674,.052,ivory,12,.012)\n'
        '   for i in range(ceil(w/.6)):\n'
        '    u=w*((i+.5)/ceil(w/.6)-.5)\n'
        '    b(u,-.323,.09,w/ceil(w/.6)-.015,.034,.754,sage,2,.008)\n'
        '    b(u,-.36,.72,.226,.024,.028,bronze,10)\n'
        "  else:raise ValueError('Unknown asset '+kind)\n"
        'def buildwall(row):\n'
        ' x,y,u,v,*opts=row\n'
        " require((x==u and v>y) or (y==v and u>x),'Use increasing axis-aligned wall coordinates')\n"
        ' runs,side,th,h=(opts+[[],0,.15,height][len(opts):])\n'
        ' vertical=x==u; start=y if vertical else x;end=v if vertical else u\n'
        ' cursor=start;cuts=[]\n'
        ' for o in runs:\n'
        '  at,w,k,*a=o\n'
        "  require(w>.18 and at-w/2>=cursor-.0001 and at+w/2<=end+.0001,'Bad opening '+str(o))\n"
        '  cursor=at+w/2\n'
        "  if k=='door':\n"
        "   require(len(a)>=2 and a[0] in [-1,1] and a[1] in [-1,1] and w>.65,'Specify hinge and swing signs')\n"
        '   cuts.append(door(at,w,a[0],a[1]*(-1 if vertical else 1),*a[2:]))\n'
        "  elif k=='slide':\n"
        "   require(a and a[0] in ['+','-'],'Specify stack side')\n"
        '   cuts.append(slider(at,w,a[0]))\n'
        "  elif k=='open':cuts.append(portal(at,w))\n"
        "  elif k=='window':cuts.append(win(at,w,*a))\n"
        "  else:raise ValueError('Unknown opening type')\n"
        "  require(cuts[-1][3]<=h and 0<=cuts[-1][2]<cuts[-1][3],'Check sill and lintel')\n"
        ' wallrun(vertical,x if vertical else y,start,end,cuts,side,h,th)\n'
        'def roomcheck(room,lev):\n'
        " l,b,r,t=room['rect']\n"
        " require(l<r and b<t,'Room bounds')\n"
        ' measured=[]\n'
        ' for j,want in enumerate((l,b,r,t)):\n'
        "  if j in room.get('open',[]):measured.append(want);continue\n"
        '  edge=[]\n'
        "  for a,c,d,e,*options in lev['walls']:\n"
        '   if (j%2==0)!=(a==d):continue\n'
        '   h=options[2] if len(options)>2 else .15\n'
        '   p,lo,hi,m,n=(a,c,e,b,t) if a==d else (c,a,d,l,r)\n'
        '   if min(hi,n)-max(lo,m)>.05:edge.append(p+(.5 if j<2 else -.5)*h)\n'
        "  require(edge,'Missing edge '+str(room['name']))\n"
        '  measured.append(min(edge,key=lambda a:abs(a-want)))\n'
        "  require(abs(measured[-1]-want)<.011,'Wall-face mismatch '+str((room['name'],j,want,measured[-1])))\n"
        ' width,depth=measured[2]-measured[0],measured[3]-measured[1]\n'
        " if 'size' in room:\n"
        "  require(len(room['size'])==2 and max(abs(s-h) for s,h in zip(room['size'],[width,depth]))<.011,'Source dimensions disagree '+str(room['name']))\n"
        " checks.append(dict(room=room['name'],measured=[round(width,4),round(depth,4)],area=round(width*depth,3),open_edges=room.get('open',[]),reference=room.get('source','unverified'),size_verified='size' in room))\n"
        ' return [round(width,3),round(depth,3)]\n'
        'for i,lev in enumerate(levels):\n'
        ' floor(i)\n'
        " if i:require(Z>levels[i-1]['z'],'Elevations must increase')\n"
        " height=lev['height'];require(2.46<=height<12,'Check wall height')\n"
        " for box in lev['slabs']:slab(box,-.18,.18)\n"
        " for box in lev.get('roofs',[]):slab(box,height,.18,1)\n"
        " for row in lev['walls']:buildwall(row)\n"
        ' rooms=[]\n'
        " for room in lev['rooms']:\n"
        "  dims=roomcheck(room,lev);a,b,c,d=room['rect']\n"
        "  if room.get('lit',True):\n"
        '   L((a+c)/2,(b+d)/2,height-.31,max(1.75,(c-a)*(d-b)*.23),.58)\n'
        "   cyl((a+c)/2,(b+d)/2,height-.076,.193,.061,'ffe9c9',6)\n"
        "  if room.get('ceiling'):\n"
        "   require(abs(height-3.23)<.001,'Adjust authored ceiling to this clear height')\n"
        "   ceiling((a+c)/2,(b+d)/2,c-a,d-b,room['ceiling'])\n"
        "  rooms.append(dict(name=room['name'],rect=room['rect'],dims=dims))\n"
        " for item in lev.get('items',[]):object_at(item)\n"
        " publicLevels.append(dict(name=lev['name'],z=Z,slabs=lev['slabs'],walls=lev['walls'],rooms=rooms))\n"
        " for view in lev['views']:\n"
        '  key,name,x,y,tx,ty,*extra=view\n'
        "  require(isinstance(key,str) and key and key!='air' and key not in viewIds and hypot(tx-x,ty-y)>.02,'Camera id or target')\n"
        '  stop(name,i,x,y,tx,ty,radians(extra[0] if extra else -9),extra[1] if len(extra)>1 else 1.59)\n'
        '  viewIds.append(key)\n'
        "require(stops,'Add a camera')\n"
        "stairs=project.get('stairs',[])\n"
        'for s in stairs:\n'
        " i=s['level'];floor(i)\n"
        " x,y,u,v=s['axis'];dx=u-x;dy=v-y;length=hypot(dx,dy);w=s['width'];steps=s['steps']\n"
        " require((dx==0)!=(dy==0) and w>.65 and steps>=2,'Straight stair axis, clear width, steps')\n"
        " rise=levels[i+1]['z']-Z\n"
        " require(length/steps>.15 and rise/steps<.27,'Check stair dimensions')\n"
        ' b,t=local(x,y,atan2(dy,dx))\n'
        ' for j in range(steps):\n'
        '  b((j+.5)*length/steps,0,(j+1)*rise/steps-.18,length/steps,w,.18,ivory,12,.007)\n'
        ' for side in (-1,1):\n'
        '  v0=side*(w/2-.025)\n'
        '  rod((*t(0,v0),.93),(*t(length,v0),rise+.93),.035,dark,2)\n'
        '  for j in range(steps+1):\n'
        '   cyl(*t(length*j/steps,v0),rise*j/steps,.013,.93,iron,10,k=8)\n'
        'floor(0)\n'
        'if not lamps:L(0,0,2.7,2)\n'
        "bb=np.array([q for l in levels for q in l['slabs']])\n"
        'box=[float(min(bb[:,0])),float(min(bb[:,1])),float(max(bb[:,2])),float(max(bb[:,3]))]\n'
        'top=float(max(a[:,2].max() for a in vs))\n'
        'def public():\n'
        " return dict(title=project['title'],language=project.get('language','auto'),languages=project.get('languages',{}),levels=publicLevels,stops=stops,keys=viewIds,blocks=collide,entries=entries,stairs=[{k:s[k] for k in ('level','axis','width','steps')} for s in stairs],box=box,top=top,mirrors=mirrors,baked=os.environ.get('BASIC')!='1')\n"
        "if __name__=='__main__':\n"
        " Path('../dist/plan.json').write_text(json.dumps(public(),ensure_ascii=False),'utf8')\n"
        " Path('../measurements.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),'utf8')\n"
    ),
    'assets/kit/studio/preview.py': (
        '"""Simple, deterministic preview lighting and a lower-detail CPU mesh."""\n'
        'import os\n'
        'from pathlib import Path\n'
        'import numpy as np\n'
        'from PIL import Image\n'
        'import model\n'
        'v=np.vstack(model.vs);f=np.vstack(model.fs)\n'
        'day=np.maximum(0,v[:,3:6]@np.array([.49,-.65,.59]))[:,None]\n'
        "dst=Path('../dist')\n"
        'ls=[]\n'
        'for night in (0,1):\n'
        ' l=np.tile(np.array([.12,.14,.21]) if night else np.array([.55,.55,.53]),(len(v),1))\n'
        ' l+=day*(.1 if night else 1.06)\n'
        ' for x,y,z,r,g,b,rad in model.lamps:\n'
        '  delta=[x,y,z]-v[:,:3]\n'
        '  dist=(delta**2).sum(1)\n'
        '  l+=np.array([r,g,b])*(.2 if not night else .74)*(np.maximum(0,(v[:,3:6]*delta).sum(1))/(.36+dist)**1.5)[:,None]\n'
        ' l[v[:,11]==6]=[2.9,2.5,2.]\n'
        ' ls.append(l)\n'
        ' if not model.aerial_lod:\n'
        "  np.save(['baked','night'][night]+'.npy',l.astype('f'))\n"
        "  a=np.zeros((128,256,3),'uint8')\n"
        '  a[:]=np.linspace([30,42,76] if night else [77,142,195],[87,71,46] if night else [233,212,180],128)[:,None,:]\n'
        "  Image.fromarray(a).save(dst/('sky%d.jpg'%night))\n"
        'if model.aerial_lod:\n'
        " buf=np.zeros((len(v),12),'u1')\n"
        " buf[:,:6]=np.rint((v[:,:3]-[0,8,3])*384).astype('<i2').view('B')\n"
        ' for j,L in enumerate(ls):\n'
        '  q=v[:,6:9]*L*(.94 if j else .735)\n'
        '  q=np.clip(q*(2.51*q+.03)/(q*(2.43*q+.59)+.14),0,1)**(1/2.2)\n'
        '  q[v[:,11]==7]=np.array([.32,.45,.56])*(.65 if j else 1)\n'
        "  buf[:,6+3*j:9+3*j]=np.rint(255*q).astype('B')\n"
        " with (dst/'flight.bin').open('wb') as g:\n"
        "  g.write(np.array([len(v),len(f)],'<u4').tobytes());g.write(buf.tobytes());g.write(f.astype('<u4').tobytes())\n"
        'else:\n'
        ' for i in (1,2,3,4,5,8,11,12,13):\n'
        "  Image.open('t%d.png'%i).save(dst/('t%d.webp'%i),quality=91)\n"
    ),
    'assets/kit/studio/routes.mjs': (
        "import {layout} from '../dist/physics.mjs'\n"
        "import {readFileSync} from 'node:fs'\n"
        "import assert from 'node:assert/strict'\n"
        "const p=JSON.parse(readFileSync('../dist/plan.json')), {move,clear,inside}=layout(p)\n"
        'const [l,b,r,t]=p.box\n'
        'const starts=p.stops.map(([name,f,x,y])=>{\n'
        " assert(clear(x,y,f)&&inside(x,y,f),'Camera on a solid or off slab '+JSON.stringify(name))\n"
        ' return {x,y,f,z:p.levels[f].z,flight:-1}\n'
        '})\n'
        "const key=a=>[Math.round((a.x-starts[0].x)*10),Math.round((a.y-starts[0].y)*10),a.f,a.flight].join('/')\n"
        'function explore(start){\n'
        ' const q=[start],seen=new Map([[key(start),null]])\n'
        ' for(const a of q){\n'
        '  for(const [dx,dy] of [[.1,0],[-.1,0],[0,.1],[0,-.1]]){\n'
        '   const dest={...a,x:a.x+dx,y:a.y+dy}\n'
        '   if(seen.has(key(dest)))continue\n'
        '   const z={...a};move(z,dx,dy)\n'
        '   if(Math.abs(z.x-dest.x)+Math.abs(z.y-dest.y)>.00001||seen.has(key(z)))continue\n'
        '   seen.set(key(z),a);q.push(z)\n'
        '  }\n'
        ' }\n'
        ' return {seen,q}\n'
        '}\n'
        'const {seen,q}=explore(starts[0])\n'
        'for(let i=0;i<starts.length;i++){\n'
        ' const end=starts[i]\n'
        ' const at=q.find(a=>a.f===end.f&&a.flight<0&&Math.hypot(a.x-end.x,a.y-end.y)<.105)\n'
        " assert(at,'Unreachable camera '+p.keys[i])\n"
        ' const actor={...at}\n'
        " function go(u){move(actor,u.x-actor.x,u.y-actor.y);assert(Math.hypot(actor.x-u.x,actor.y-u.y)<.0001&&actor.f===u.f,'Blocked return path '+p.keys[i])}\n"
        ' go(end);go(at)\n'
        ' let node=at\n'
        ' while(node=seen.get(key(node)))go(node)\n'
        '}\n'
        'for(const [i,s] of p.stairs.entries()){\n'
        ' const [x,y,u,v]=s.axis,d=Math.hypot(u-x,v-y),a=(u-x)/d,b=(v-y)/d\n'
        ' const actor={x:x-a*.25,y:y-b*.25,f:s.level,z:p.levels[s.level].z,flight:-1}\n'
        ' move(actor,a*(d+.5),b*(d+.5));assert.equal(actor.f,s.level+1);assert.equal(actor.flight,-1)\n'
        ' move(actor,-a*(d+.5),-b*(d+.5));assert.equal(actor.f,s.level);assert.equal(actor.flight,-1)\n'
        '}\n'
        "console.log('Round trips',starts.length,'stairs',p.stairs.length,'reachable cells',seen.size)\n"
    ),
    'assets/kit/studio/smoke.mjs': (
        "import {readFileSync,existsSync} from 'node:fs'\n"
        "import assert from 'node:assert/strict'\n"
        "import {createFlightCanvas} from '../dist/flight.mjs'\n"
        "const data=k=>readFileSync('../dist/'+k)\n"
        "const p=JSON.parse(data('plan.json'))\n"
        "if(p.baked)for(let i=0;i<p.stops.length;i++)for(let t of ['p','n'])assert(data(t+i+'.jpg').length>1000)\n"
        "assert.equal(readFileSync('../scene.glb').toString('ascii',0,4),'glTF')\n"
        'globalThis.fetch=async path=>new Response(data(path))\n'
        'let pixels\n'
        'const cv={getContext:()=>({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),putImageData:frame=>pixels=frame.data})}\n'
        'const cpu=await createFlightCanvas(cv,x=>x)\n'
        'for(const [,f,x,y,a,b,eye] of p.stops){\n'
        ' cpu({x,y,eye},a,b,1.3,false,380,230)\n'
        " assert(new Set(new Uint32Array(pixels.buffer)).size>15,'Check blank camera')\n"
        '}\n'
        "console.log('Mesh and station checks passed')\n"
    ),
    'assets/kit/studio/surfaces.py': (
        'import numpy as np\n'
        'from PIL import Image,ImageDraw\n'
        'from scipy.ndimage import map_coordinates\n'
        'N=1024\n'
        'rng=np.random.default_rng(114)\n'
        'y,x=np.mgrid[0:N,0:N]/N\n'
        'def noise(u,v=None):\n'
        ' a=rng.standard_normal((v or u,u))\n'
        " return map_coordinates(a,[y*len(a),x*u],order=1,mode='grid-wrap')\n"
        'def pic(i,q):\n'
        ' if q.ndim==2:q=np.repeat(q[:,:,None],3,2)\n'
        " Image.fromarray(np.clip(q,0,255).astype('uint8')).save('t%d.png'%i)\n"
        'def layer(*a):return sum(noise(f)*g for f,g in a)\n'
        'fine=noise(N); broad=layer((4,9),(11,5),(32,3),(128,3))\n'
        'pic(1,174+broad*.32+fine*5)\n'
        'u=x+noise(7,3)*.012+noise(24,5)*.002\n'
        'grain=10*np.sin(120*u+5*noise(8,3))+6*np.sin(413*u)+noise(328,7)*12+noise(512,50)*9\n'
        'pic(2,174+grain+fine*5+noise(20,3)*14)\n'
        'pic(3,174+fine*23+np.sin(x*1160)*np.sin(y*1160)*27+noise(88)*10)\n'
        'ax=abs(x-.5);ay=abs(y-.5)\n'
        'carpet=178+noise(86)*12+fine*22+10*np.cos(y*1210)+16*np.cos((x+y)*83)*np.cos((x-y)*83)\n'
        'for d,w,s in [(.45,.003,70),(.47,.006,56),(.395,.002,90),(.407,.002,50),(.42,.005,23)]:\n'
        ' carpet-=s*(abs(np.maximum(ax,ay)-d)<w)\n'
        'pic(4,carpet)\n'
        't=y*43+noise(3,7)*.22+noise(19,45)*.12+noise(200,160)*.07\n'
        'pic(5,174+np.sin(t*6.28)*12+noise(10,156)*12+fine*8+broad*.5)\n'
        'for k in [8,13]:\n'
        ' t=176+broad*(.5 if k==8 else 1)+fine*(3 if k==8 else 9)+noise(20,240)*4\n'
        ' t-=np.clip(1-(.5-np.maximum(ax,ay))*240,0,1)*(74 if k==8 else 100)\n'
        ' pic(k,t)\n'
        'q=abs(noise(5)+noise(16)*.32+noise(68)*.13+fine*.025)\n'
        'pic(12,179+broad*.5-np.exp(-q*15)*65-np.exp(-q*3)*15)\n'
        "art=Image.new('RGB',(1024,1024),'#e9dac3');d=ImageDraw.Draw(art)\n"
        "d.ellipse((358,150,700,492),fill='#b45934')\n"
        "d.pieslice((-100,380,980,1500),180,360,fill='#ad845a')\n"
        "d.ellipse((330,550,1400,1330),fill='#1c4241')\n"
        "d.ellipse((-460,641,600,1630),fill='#22292a')\n"
        "for j in range(24):d.arc((5+j*16,-270,895+j*16,609),77,168,fill='#f0e5d3',width=4)\n"
        'pic(11,np.asarray(art)*.72+fine[:,:,None]*6)\n'
    ),
    'assets/kit/studio/trace.cpp': (
        '#include <cmath>\n'
        '#include <cstdio>\n'
        '#include <vector>\n'
        '#include <algorithm>\n'
        '#include <omp.h>\n'
        'using namespace std;\n'
        'using P=void*;\n'
        'extern "C" {\n'
        'P rtcNewDevice(const char*);P rtcNewScene(P);P rtcNewGeometry(P,unsigned);\n'
        'void rtcSetSharedGeometryBuffer(P,int,unsigned,int,const void*,size_t,size_t,size_t);\n'
        'void rtcCommitGeometry(P); unsigned rtcAttachGeometry(P,P);void rtcCommitScene(P);void rtcIntersect1(P,P,P);void rtcOccluded1(P,P,P);int rtcGetDeviceError(P);\n'
        '}\n'
        'struct V {\n'
        ' float x,y,z;\n'
        ' V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}\n'
        ' V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}\n'
        ' V operator*(float f)const{return {x*f,y*f,z*f};}\n'
        ' V operator*(V b)const{return {x*b.x,y*b.y,z*b.z};}\n'
        ' float dot(V b)const{return x*b.x+y*b.y+z*b.z;}\n'
        ' V norm()const{return *this*(1/sqrtf(max(.000000001f,dot(*this))));}\n'
        ' V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}\n'
        '};\n'
        'struct alignas(16) Ray{V p;float near;V d;float t;float far;unsigned mask,id,flags;};\n'
        'struct alignas(16) Hit{Ray r; V ng;float u,v;unsigned prim,gid,extra[32];};\n'
        'struct Face{int a,b,c;};\n'
        'struct Vert{V pos,n,col;float u,v,m;};\n'
        'struct Light{V pos,rgb;float radius;};\n'
        'P scene; Vert*vs;Face*fs;V*L;\n'
        'extern "C" int init(Vert*v,int nv,Face*f,int nf,V*l){\n'
        ' vs=v;fs=f;L=l;P dev=rtcNewDevice(nullptr);scene=rtcNewScene(dev);P geom=rtcNewGeometry(dev,0);\n'
        ' rtcSetSharedGeometryBuffer(geom,1,0,0x9003,v,0,sizeof(Vert),nv);\n'
        ' rtcSetSharedGeometryBuffer(geom,0,0,0x5003,f,0,sizeof(Face),nf);\n'
        ' rtcCommitGeometry(geom);rtcAttachGeometry(scene,geom);rtcCommitScene(scene); return rtcGetDeviceError(dev);\n'
        '}\n'
        'inline float hit(V p,V d,float end,Hit &h){\n'
        ' h.r={p,.001f,d,0,end,~0u,0,0};h.gid=~0u;rtcIntersect1(scene,&h,nullptr);return h.r.far;\n'
        '}\n'
        'inline bool blocked(V p,V d,float end){\n'
        ' Ray r={p,.001f,d,0,end,~0u,0,0};rtcOccluded1(scene,&r,nullptr);return r.far<0;\n'
        '}\n'
        'static bool night=false;\n'
        'extern "C" void dusk(int v){night=v;}\n'
        'static V sun=V{.64,-.84,.77}.norm();\n'
        'inline float sat(float a){return max(0.f,min(1.f,a));}\n'
        'inline float rand1(unsigned &s){s^=s<<13;s^=s>>17;s^=s<<5;return s*(1.f/4294967296.f);}\n'
        'extern "C" void bake(int count,int rays,Light*lamps,int nl){\n'
        ' #pragma omp parallel for schedule(dynamic,128) num_threads(8)\n'
        ' for(int i=0;i<count;i++){\n'
        '  Vert v=vs[i];V n=v.n,p=v.pos+n*.003f;\n'
        '  if(v.m==6){L[i]={2.9f,2.5f,2.f};continue;}\n'
        '  V a=(abs(n.z)<.91?V{0,0,1}:V{1,0,0}).cross(n).norm(),b=n.cross(a);unsigned seed=i*32549713u+452;\n'
        '  float ao=0,sky=0,bleed=0;V bounce={};\n'
        '  float angle=rand1(seed)*6.2831853f;\n'
        '  for(int j=0;j<rays;j++){\n'
        '    float u=(j+.5f)/rays,phi=j*2.3999632f+angle;V d=n*sqrtf(u)+(a*cosf(phi)+b*sinf(phi))*sqrtf(1-u);\n'
        '    Hit h;float t=hit(p,d,35,h);ao+=t/(t+.36f);\n'
        '    if(h.gid==~0u){sky+=.45f+.55f*max(0.f,d.z);continue;}\n'
        '    V np=h.ng.norm();float cosi=np.dot(sun);\n'
        '    if(cosi>.001f && !blocked(p+d*t+np*.003f,sun,35))bounce=bounce+vs[fs[h.prim].a].col*cosi;\n'
        '  }\n'
        '  ao/=rays;sky/=rays;bounce=bounce*(1.f/rays);\n'
        '  float occ=.055f+.945f*powf(ao,1.85f);\n'
        '  V light=V{.32,.293,.267}*occ+V{.38,.62,1.02}*sky+bounce*V{1.08,.92,.77};\n'
        '  float direct=max(0.f,sun.dot(n));\n'
        '  if(night)light=V{.046,.063,.125}*occ+V{.033,.102,.32}*sky;\n'
        '  if(!night && direct>0){\n'
        '    float vis=0;\n'
        '    for(int k=0;k<5;k++)if(!blocked(p,sun+V{rand1(seed)-.5f,rand1(seed)-.5f,rand1(seed)-.5f}*.018f,40))vis+=.2f;\n'
        '    light=light+V{2.55,2.14,1.64}*(vis*direct);\n'
        '  }\n'
        '  for(int l=0;l<nl;l++){\n'
        '    Light q=lamps[l];V d=q.pos-p;float r=d.dot(d);if(r>25||d.dot(n)<-.05)continue;\n'
        '    float visibility=0; int kmax=6;\n'
        '    for(int k=0;k<kmax;k++){\n'
        '      V j=d+V{rand1(seed)-.5f,rand1(seed)-.5f,rand1(seed)-.5f}*q.radius;\n'
        '      if(!blocked(p,j,.998f))visibility+=max(0.f,n.dot(j.norm()));\n'
        '    }\n'
        '    light=light+q.rgb*(night?1.48f:.79f)*(visibility*(1-r/25)/kmax/(.34f+r));\n'
        '  }\n'
        '  L[i]=light;\n'
        ' }\n'
        '}\n'
        'inline V skycolor(V d){\n'
        ' float k=powf(sat(d.z*1.25f),.52f);if(night)return V{.27,.173,.24}*(1-k)+V{.009,.024,.094}*k+V{.29,.142,.053}*powf(max(0.f,-d.y),5)*(1-k);return V{1.22,1.35,1.48}*(1-k)+V{.085,.27,.61}*k+V{1,.85,.65}*(1.7f*powf(sat(d.dot(sun)),14.f)+21*powf(sat(d.dot(sun)),700));\n'
        '}\n'
        'inline float tone(float x){return sat(x*(2.51f*x+.03f)/(x*(2.43f*x+.59f)+.14f));}\n'
        'unsigned char* tex;\n'
        'V trace(V p,V d,int reflect=1){\n'
        ' Hit h;float t=hit(p,d,110,h);if(h.gid==~0u)return skycolor(d);\n'
        ' Face f=fs[h.prim];Vert a=vs[f.a],b=vs[f.b],c=vs[f.c];float x=1-h.u-h.v,y=h.u,z=h.v;\n'
        ' V n=(a.n*x+b.n*y+c.n*z).norm();V col=(L[f.a]*x+L[f.b]*y+L[f.c]*z)*a.col; int m=a.m;\n'
        ' if(m>0&&m!=6&&m!=7){\n'
        '   int i=int(floorf((a.u*x+b.u*y+c.u*z)*1024))&1023,j=int(floorf((a.v*x+b.v*y+c.v*z)*1024))&1023;\n'
        '   auto q=tex+3*((m*1024+j)*1024+i);col=col*V{q[0]/175.f,q[1]/175.f,q[2]/175.f};\n'
        ' }\n'
        ' if(m==7&&reflect){\n'
        '  V r=d-n*(2*d.dot(n));\n'
        '  return trace(p+d*(t+.028f/max(.06f,abs(d.dot(n)))),d,0)*.73f+trace(p+d*t+r*.004f,r,0)*.20f+col*.07f;\n'
        ' }\n'
        ' if(reflect&&(m==7||m==8||m==9||m==2||m==10)){\n'
        '  float k=m==7?.27f:m==8?.035f:m==9?.78f:m==10?.34f:.055f;\n'
        '  float fres=powf(1-abs(d.dot(n)),4.f);V r=d-n*(2*d.dot(n));\n'
        '  V reflected=trace(p+d*t+r*.005f,r,0);\n'
        '  col=col*(1-k)+reflected*((k+fres*.19f)*(m==7?.67f:1.f));\n'
        ' }\n'
        ' return col;\n'
        '}\n'
        'extern "C" void render(unsigned char*out,unsigned char*textures,int W,int H,V p,float yaw,float pitch,float fov,int ss){\n'
        ' tex=textures;\n'
        ' #pragma omp parallel for schedule(dynamic,4) num_threads(8)\n'
        ' for(int j=0;j<H;j++)for(int i=0;i<W;i++){\n'
        ' V sum={};\n'
        ' for(int u=0;u<ss;u++)for(int v=0;v<ss;v++){\n'
        '  float sx=(i+(u+.5f)/ss)/W-.5f,sy=.5f-(j+(v+.5f)/ss)/H;\n'
        '  V d;if(fov==0){float a=sx*6.2831853,b=sy*3.14159265;d={sinf(a)*cosf(b),cosf(a)*cosf(b),sinf(b)};}\n'
        '  else{float r=2*tanf(fov*.5f);float fw=cosf(pitch)-sy*r*sinf(pitch);\n'
        '   d=V{sinf(yaw)*fw+cosf(yaw)*sx*r*W/H,cosf(yaw)*fw-sinf(yaw)*sx*r*W/H,sinf(pitch)+sy*r*cosf(pitch)}.norm();}\n'
        '  sum=sum+trace(p,d);\n'
        ' }\n'
        ' sum=sum*((night?.94f:.735f)/(ss*ss));auto q=out+3*(j*W+i);\n'
        ' q[0]=255*powf(tone(sum.x),.4545f);q[1]=255*powf(tone(sum.y),.4545f);q[2]=255*powf(tone(sum.z),.4545f);\n'
        ' }\n'
        '}\n'
    ),
    'references/evidence.md': (
        '# From supplied drawings to a buildable model\n'
        '\n'
        '## Survey and decisions\n'
        '\n'
        '1. Make a private manifest of relative names, SHA-256 hashes, file sizes, revisions, duplicate groups, drawing numbers, units and level names. Keep originals read-only. Reject archive traversal, links, oversized expansion and executables. Read every relevant sheet, not just the first thumbnail. For an existing tour, identify the current live source and preserve rollback information.\n'
        '2. Use scripts/survey.py for PDF pages, word boxes, path counts, raster metadata and DXF model space. Review evidence/sources.json. Missing dependencies, unsupported formats or unreadable files require follow-up. Open the source through a capable viewer if extraction drops line work. Inspect sheet margins, revisions, orientation arrows, dimension chains, elevations and sections. If the title block or schedule is too small, render a crop in PyMuPDF using page coordinates, e.g. page.get_pixmap(matrix=fitz.Matrix(6,6),clip=fitz.Rect(x0,y0,x1,y1)). Redact personal information before any authorized publication.\n'
        '3. For DXF check INSUNITS, block inserts, nested transformations, LWPOLYLINE bulges, arcs, text overrides, dimensions, references, frozen layers and paper space. Preserve layer semantics for walls, apertures, fixtures and circulation. Use a trusted converter for native DWG or a native BIM tool for RVT. Prefer IFC object placement and openings where provided. For SKP use a supported exporter if available. An archive thumbnail or a group bounding box is insufficient to confirm door direction. Compare supplied neutral GLB/OBJ and Blender sources to the sheets before adopting their scale.\n'
        '4. For scanned drawings deskew, inspect resolution and rectify perspective using coplanar anchors. Use OCR as a candidate list. Confirm decimals, thousand separators, Arabic digits, unit symbols and similar glyphs visually. A phone photo supports appearance, finish, hinge side and sightline. A single oblique photograph rarely establishes depth.\n'
        '5. For reference video or a linked tour, inspect the complete accessible timeline or stations in order, then record coverage gaps, camera pose, sightlines and transitions. Use browser or video inspection when available. Use only authorized sources. Never promise complete review from a preview or reconstruct protected content from a blocked link.\n'
        '\n'
        '## Metric reconciliation\n'
        '\n'
        'Use written dimensions, verified as-built corrections and level schedules. Prefer a credible as-built observation for a confirmed change. Keep a discrepancy log when sources differ. Distinguish the proposed, designed, constructed and assumed states. For example, if the sheet shows a window but the owner confirms direct roof access, model an aperture and walkable threshold. Infer the operating type only when necessary and label that choice.\n'
        '\n'
        'For each distinct plan viewport compute scale separately. Convert 361 cm to 3.61 m, 3610 mm to 3.61 m. After rectification a 4.00 m span across 800 reference pixels yields 0.005 m per pixel. Test an independent horizontal and vertical span. Record residuals. A discrepancy exceeding drawing precision or about 1% is a reason to recheck perspective, annotation units and wall thickness. Avoid unrecorded nonuniform scaling. Align floors by two common anchors such as shaft corners plus a third independent point. Keep the same handedness. Describe stair side as seen from a specified position facing a specified landmark.\n'
        '\n'
        'Use wall-face to wall-face clear dimensions for rooms. Track gross exterior, plot, net internal, covered, open and furniture-clear areas separately. Measure concave rooms by polygon area minus holes. Never equate their bounding boxes to floor area. Split open-plan zones with documented virtual edges, and retain the undivided total to prevent double counting. A bedroom swap is a layout error even if dimensions happen to match. Recheck orientation, private versus shared bathrooms, dressing space, staff access, service rooms, all terraces and garden links.\n'
        '\n'
        '## Passes\n'
        '\n'
        'First build scale, structural envelope, openings, core, clearances and walkable ground. Then align recesses, façade steps, windows, sill heights, glazing divisions, handles, reveals, shade, lights, paving, fences, planting and vehicles to the supplied elevations. Dress the interior last. Use generous sightlines, distinct beds and textiles, believable seating, counter heights, refrigerator, oven, hood, recessed basins, drains, reflective surfaces and showers where specified. Fit accessories to actual floor space. Keep paths along doors free. Record proposed décor separately. Compare an eye-level entrance, every room, stair approach, each landing and an aerial angle against references. Fix discrepancies in geometry and rerender before tuning field of view.\n'
    ),
    'references/languages.md': (
        '# Language selection\n'
        '\n'
        'Write skill instructions and code identifiers in English. Accept any language in the request. Maintain three distinct settings.\n'
        '\n'
        "- Report language defaults to the user's language. Generate the final handoff, QA and assumptions in that language.\n"
        "- Viewer language may be auto, ar, en or an added locale. The viewer selects a supported URL lang parameter first, project preference second, browser language third, English last. Use --language ar or --language en to override the project. Test ?lang=ar and ?lang=en. Select the language using the on-screen control without reloading, losing camera pose or changing the building's handedness.\n"
        '- Source labels remain verbatim in the private evidence. Give display labels distinct translations. Keep unit codes, proper names and dimension notation intact. Translate terms in context, e.g. majlis, family lounge, pantry, service terrace and roof annex.\n'
        '\n'
        "Arabic and English ship in dist/tour.mjs. For another locale, translate every key in its English words dictionary and add the complete object under the project's languages field keyed by a BCP 47 language code. Add a label in the target language and dir equal to rtl or ltr. Add the same code on title, every floor, room and station. The renderer falls back to English for missing labels. A custom locale is complete only after detecting untranslated UI and verifying accented text or shaping. Never insert raw HTML in labels.\n"
        '\n'
        'For RTL set document language and direction, mirror HUD alignment, isolate mixed Latin letters and numbers, keep plan direction and movement axes fixed, and test the longest place name on a narrow phone. Present dimensions with the multiplication sign and square metres. Check that controls remain reachable after resizing and language changes. Translate accessibility names as well as visible text.\n'
    ),
    'references/model.md': (
        '# Project input contract\n'
        '\n'
        'Start with the supplied example for syntax. Replace all design data. Provide UTF-8 JSON without comments. Keep the source model in the private workspace. Coordinates are in metres.\n'
        '\n'
        '## Coordinates and floors\n'
        '\n'
        'Use X to the right across the frontage, Y toward the rear, Z upward. Convert a top-left drawing origin by flipping image Y once. Preserve actual orientation and north as metadata. Normalize units only after confirmation. Put the first slab at Z = 0. Recenter near the origin. The packed high-detail format allows a range of ±63.99 m relative to [0,8,3] on each axis. Subdivide large sites or adapt encoding, decoder, bounds and tests together. Use sector-local collision grids for large projects.\n'
        '\n'
        '- Root fields include `title` as localized text, `units` equal to `m`, `language`, optional `languages`, ordered `levels`, `stairs` and private `notes`. Use localized strings such as `{"en":"Office","ar":"المكتب"}` on every visible label. Use simple unique camera keys. Reserve `air` for direct flight.\n'
        '- Each level contains `name`, finished-floor elevation `z`, clear wall `height`, `slabs`, optional `roofs`, `walls`, `rooms`, `items` and `views`. Use ascending Z. The supplied wall kit accepts heights from 2.46 to under 12 m. Adapt lintels for other heights.\n'
        '- A slab or roof is [xmin,ymin,xmax,ymax]. Use several adjoining rectangles to form L shapes or leave stair/shaft voids. Include all walkable outdoor surfaces, e.g. a porch beyond the front door. Avoid overlapping coplanar faces. Upper slabs extend 0.18 m below their datum. In the example Z above equals clear height plus that thickness. The upper slab closes the floor below. Use roofs only over otherwise uncovered indoor volumes. Leave terraces open. Add perimeter walls as low parapets.\n'
        '- A room contains `name`, `rect` as the inner finished faces [left,front,right,rear], optional `size` as the two independent written clear dimensions in X,Y order, and `source` as drawing sheet, detail and evidence. Flag virtual or open sides through `open` as an array of edge indices, e.g. [2] for an open right side. Reserve this for real open zones. The check compares existing wall faces within 10 mm. A rectangular label is a nominal width × depth. Compute net polygon area separately for irregular spaces. Use `lit:false` outdoors. Optional `ceiling` values ring or cluster require 3.23 m clear height in this kit. Set `curtains:true` at level scope only where appropriate.\n'
        '\n'
        '## Walls and openings\n'
        '\n'
        'Encode each shared wall once, using increasing endpoints and a common centre line. A wall is [x1,y1,x2,y2,openings,exteriorSign,thickness,height]. Omit trailing fields for defaults [], 0, 0.15, floor clear height. For a vertical line use x1=x2, y2>y1. For a horizontal line use y1=y2, x2>x1. An exterior sign of +1 or -1 adds finish on the corresponding global normal axis (+X or -X on vertical lines, +Y or -Y on horizontal ones). Use 0 for interior partitions. Locate wall centres half a thickness outside clear room limits. Trim T junctions and avoid double returns.\n'
        '\n'
        'Use absolute coordinate along the wall for each opening centre, increasing Y on vertical lines and X on horizontal ones. Sort from low to high. Width includes frame space. Encode exactly one of these.\n'
        '\n'
        '- [centre,width,"door",hingeSign,swingSign] with optional sixth value "white". Hinge -1 means the low-coordinate jamb, +1 the high jamb. Swing +1 opens toward +X on vertical lines or +Y on horizontal ones. Use -1 for the opposite. Trace each arc from the plan. The kit renders a static 90° open leaf with hinge pins and handles. Use the actual angle in an extension if the survey shows a partial swing. Animated operation needs dynamic leaf geometry, obstruction checks and synchronized physics.\n'
        '- [centre,width,"slide","+"] stacks the glazing toward the higher coordinate. Use "-" to stack toward the lower end. Keep half the opening unobstructed. A glazed door to a roof or garden must have a walkable surface beyond the threshold.\n'
        '- [centre,width,"open"] makes a cased passage. Use only where supported. [centre,width,"window",sill,head] makes a window, e.g. [3,1.5,"window",0.86,2.32]. Leaf heads default to 2.45 m. Adjust header, leaf and collision together when evidence differs.\n'
        '\n'
        '## Cameras, assets and stairs\n'
        '\n'
        '- Each entry in `views` is [key,localizedName,x,y,targetX,targetY,pitchDegrees,eyeHeight]. Last two default to -9° and 1.585 m above floor. Positive pitch looks up. A view must be on a clear slab. The list order defines station order by level. Bind names and dimensions to enclosing room rectangles. Use a room-centre map label if the viewpoint lies just beyond the threshold.\n'
        '- Each `items` entry starts with [kind,x,y,...]. Rotation is in degrees about Z. For wall-mounted furniture at 0° the back is toward +Y and the front faces -Y. At +90° the front faces +X. Keep enough clearance at every turn. Choose intentional, varied materials. Colors are six hex digits without #.\n'
        '- Supported tails include `sofa` [angle,length,color], `bed` [angle,width,color,styleNumber], `closet` [angle,length], `counter` [angle,length], `art` [angle,width], `tv` [angle,width], `sink` [angle,width], `wc` [angle], `shower` [angle], `coffee` [], `rug` [width,depth,color], `plant` [baseZ,scale], `tree` [height], `bush` [scale], `vehicle` [], `bollard` [], `light` [z,power,radius]. Style 1 is a principal bed, 2 or 4 a secondary bed. Inspect the geometry functions for defaults. Add actual appliances, canopies and façade reveals through box assemblies and custom functions.\n'
        '- `box` [baseZ,width,depth,height,color,material,solid,angle] uses local Z and an optional final angle. Material ids are 0 plain, 1 plaster, 2 timber, 3 cloth, 4 rug, 5 exterior, 6 luminous, 7 glazing, 8 floor, 9 mirror, 10 metal, 11 art, 12 stone and 13 pavers. A light surface needs a real nearby light. Set solid false for high trim. Boxes use XY centre. Do not obstruct camera height accidentally.\n'
        '- Each root stair connects the specified zero-based `level` to the next level, with `axis` [x0,y0,x1,y1] from first riser to upper exit, `width` and integer `steps`. Include landing room beyond each end. Cut the upper slab over the entire flight. Check rise, going, handrail and head clearance against actual sections. The supplied solver handles straight axis-aligned runs. For U or L stairs, implement ordered segments with per-segment rise and level landings, see verification. Never insert artificial storeys to hide a missing connector.\n'
        '\n'
        '## Extension seam\n'
        '\n'
        'For custom geometry work on a copy of assets/kit. Add local primitives to studio/model.py, using B, mesh, cyl, ball, rod, local and L. The current Y-up GLB conversion maps XYZ to X,Z,-Y. Update dist/physics.mjs and the shared plan payload for every walkable or solid change. Add polygon support to floors, tests and SVG in the same pass. The mesh alone cannot enforce collisions. Use imported neutral geometry through a validated transform and an independent simplified collision model. Keep adapters and source in the private project archive.\n'
    ),
    'references/toolchain.md': (
        '# Tool and method catalogue\n'
        '\n'
        'Use exact available capabilities and current documentation. Names describe roles and compatible tools. Never require the original account, copy credentials or assume a service is installed.\n'
        '\n'
        '| Purpose | Tools and actions |\n'
        '|---|---|\n'
        '| Intake and recovery | ChatGPT Library search, list, read, find and authorized materialization or local project files. Retrieve the current revision. Use Python pathlib, hashlib, zipfile and tarfile to inspect content, compare inventories and recover the correct source. Keep private records outside dist. |\n'
        '| Live inspection | Browser controls, DOM and accessibility snapshots, screenshots, browser console and phone-size iframes. Inspect the old experience before making claims. Use video inspection and FFmpeg or ffprobe for an authorized reference when available. |\n'
        '| Drawings | PyMuPDF, Poppler pdfinfo, pdftotext and pdftoppm, Pillow, optional Tesseract with Arabic and English, ezdxf, IFC readers, model viewers, supported SketchUp export and Blender. Distinguish survey, geometric measurements and visual inference. |\n'
        '| Inspection and editing | Shell or file APIs, Python, JavaScript, grep, diff, CSV, JSON, ImageMagick identify and montage for QA contact sheets. Use Node.js syntax checks, assert and file APIs. Store revisions and audit logs separately. |\n'
        '| Procedural geometry | assets/kit/studio/model.py uses NumPy arrays, local coordinate frames, rounded boxes, spheres, cylinders, rods, mesh normals, UVs and reusable fixtures. Deterministic seeds keep baked and exported geometry aligned. It creates floor-aware solid rectangles, hinged leaves, sliders, portals, frames, handles, windows, lights, stairs and camera poses. |\n'
        '| Surfaces | surfaces.py uses Pillow and SciPy ndimage with NumPy to generate timber, plaster, exterior texture, fabric, rugs, tile, marble, art and paving. Inspect tiling, seams, clipping, normal direction and texture coordinate scale at actual eye height. |\n'
        '| Ray tracing | Linux x86-64, g++, OpenMP, Embree 4, ctypes, trace.cpp and bake.py. Build the shared library locally. The binding targets the Embree 4 ABI. Confirm ABI compatibility and use the official headers for other distributions. Bake shadow visibility, sky, ambient occlusion, bounce approximation, point lights, glass and reflections with separate day and night radiance arrays. Draft uses 24 rays and 1024 × 512. Final uses 192 day and 144 evening rays, four subpixel samples and 4096 × 2048 JPEG panoramas. |\n'
        '| Web assets | export.py writes little-endian positions, normals, UVs and two light states into a compressed 20-byte vertex format and indexed material batches. bounds.py builds per-group bounding boxes for frustum rejection. glb.py emits a day-lit, Y-up, unlit GLB. It is a mesh exchange file. Archive the project JSON and generator for procedural edits. |\n'
        '| Runtime | HTML, CSS and ES modules with WebGL 2 and GLSL ES 3.0. engine.mjs handles material textures, projection, depth, culling, panorama reflections and a nearby planar mirror pass. It also supplies Canvas 2D equirectangular projection with bilinear sampling at rest. No external CDNs, tracking or keys. |\n'
        '| Resilience | preview.py prepares a lower-detail 3D mesh with two approximate lighting states. flight.mjs projects its vertices with perspective, triangle coverage, a depth buffer and shaded colors on Canvas 2D. Use this for capable browsers without WebGL 2. Keep free flight independent of ground constraints. |\n'
        '| Maps | The portable viewer uses metric SVG slabs, wall segments, door arcs, glazing, stair links and camera numbers. For a photoreal plan, cast vertical rays from about 1.6 m above each finished slab, mask voids, ignore ceilings and upper storeys, apply the same XY transformation to every label and keep the aspect ratio. Do not reuse old pixel offsets. |\n'
        "| Testing | room checks in model.py, doorcheck.mjs, routes.mjs, smoke.mjs, and optional Mesa EGL with GLES via gpucheck.py. Run the latter from a traced output's studio directory to check two representative frames. Inspect all station frames at both times independently. Exercise real browser interactions when available. |\n"
        "| Delivery | Use the installed hosting connector, a user-approved static web host, or Python http.server bound to localhost for local work where allowed. Save generated standalone files in the user's approved workspace. Only deploy dist. Keep sources and customer drawings private. |\n"
        '\n'
        '## Fallback order\n'
        '\n'
        'Use the supplied full engine when available. Run the basic profile with Python, NumPy, SciPy, Pillow and Node if Embree or a compiler is unavailable. For native renderers outside this stack, preserve the camera and geometry contract. Blender/Cycles can bake equirectangular views and export GLB. Three.js or Babylon.js can consume validated GLB and implement equivalent collision, picking, maps and flight. These are options for other hosts. The bundled engine renders directly with WebGL. Run only tools you can actually call. Do not claim that a named substitute was used.\n'
        '\n'
        'For video delivery on request, record authorized camera paths from the generated scene, interpolate positions along a collision-safe spline with eased turns, render at fixed frame intervals, then encode silent frames with FFmpeg. Keep the interactive site as a separate output. On limited agents deliver the normalized input and unexecuted commands with a precise capability report.\n'
    ),
    'references/verification.md': (
        '# Acceptance and delivery\n'
        '\n'
        'Run all applicable checks on every revision. Save a private matrix with source, expected, measured, result, correction and remaining uncertainty. Count tested stations and actual views. Distinguish untested, simulated, rendered, browser-tested and measured on a device.\n'
        '\n'
        '## Model checks\n'
        '\n'
        '- Verify units and vertical datum, closed faces, plausible sill and head heights, stair voids, complete floors, landing headroom and safe boundaries in the visualization. Compare clear wall faces against every independent dimension. Inspect measurements.json. Width and depth need separate comparison even if areas agree. Open edges and missing dimensions require manual review. Review sections and photo matches. Do not use these results as a construction sign-off.\n'
        '- Inspect every entry, kitchen and bathroom relationship, window, garden portal, balcony, roof door and bedroom assignment. Confirm doors from the approach and reverse side. Keep full leaves on hinge pins. The automated check samples the panel at each degree through 90° against registered plan solids and walks through every opening in both directions. Check handles, trims, height, adjacent simultaneous door states, unregistered details and slider pockets visually. A successful sweep does not prove real hardware clearance.\n'
        '- Run node routes.mjs in the generated studio. Inspect every disconnected station. Use the same solver as the viewer. Confirm a round trip from the entrance, ascent and descent of every flight, landings in both directions, movement beside furniture, and collision with glass, vehicles, railings and outer walls. Check for gaps a camera can fall through. The search uses a 0.10 m grid and 0.215 m body radius. A narrow path can need finer sampling. Confirm true obstructions before editing architecture.\n'
        '- For a U or L stair, define a polyline along travel, the run widths and cumulative height at each landing. Project the camera onto its current segment, switch only at a joined endpoint, and interpolate elevation by run distance. Retain the previous segment until a valid transition. Keep landings level, count each riser once, generate a continuous inner rail from the same joins, block shafts, and traverse the exact waypoint list forwards and backwards. Check left and right while facing the lift from the hall. Extend model.py, physics.mjs, map rendering and tests before using this case.\n'
        '\n'
        '## Experience checks\n'
        '\n'
        '1. Inspect contact sheets of every day and night frame. Check for blank panels, cut doors, light clipping, opaque glass, mirrors showing the wrong room, floating objects, duplicate surfaces, furniture scale, closed exterior apertures and camera spawns behind walls. Use a wider portrait field of view and avoid extreme edge stretching.\n'
        '2. Test station jumps, previous, next, auto pause and a clear ending. Commit image, room title and floor together after decode. Toggle time without losing pose. Verify that shared links such as ?view=air and ?view=entry&lang=ar open the requested mode. Test a language change while moving.\n'
        '3. Check W forward, S back, A left and D right against camera heading at four angles. Test touch drag, on-screen stick, gamepad when available, Shift, reset, fullscreen, reduced resolution, map and HUD visibility. Check mobile portrait, landscape, keyboard focus, tap targets, safe areas and legibility.\n'
        '4. Select flight from a room and from a direct link. Test height, true vertical top view, manual tilt, orbit cancellation and return indoors. Flight must not snap to the street or use the ground-height solver. Test graphics fallback, network errors and recovery. Check any performance claims on a named device.\n'
        '5. Run `python "$S/scripts/test.py"` to check the synthetic house and reject obstructed approaches, mismatched dimensions, invalid hinges and collisions during a swing. A passing syntax check alone says nothing about loaded assets.\n'
        '\n'
        '## Handoff and hosting\n'
        '\n'
        'Build into clean outputs. Inspect the source model, reports, GLB structure, room count and all URLs. Check for accidental private notes, GPS, credentials and unfinished fixtures in distributable files. Offer offline HTML when suitable and test without a network. Keep the editable source package separate from the hosted dist folder.\n'
        '\n'
        "For a requested ChatGPT Sites edit, use the current installation's Sites instructions and tools. Resolve the project with get_site, read access_mode explicitly, and preserve the audience. An owner listed alone does not establish privacy. Use get_capabilities and the approved source workflow with a fresh credential, passing secret material only via the supported secure channel. Preview through the supported browser when possible. If an upload exceeds a provider's per-push allowance, use supported staged source uploads, verify the fully assembled tree against the tested build and publish only the complete version. Keep site identity and existing bindings. For owner-only access use save_version_and_deploy_private where supported. For other audiences use save_site_version then deploy_site_version. Resume any existing deployment and poll get_deployment_status only while pending. Verify the final URL and a deep link. Never use a previous project's address for a different property.\n"
        '\n'
        'On other hosts use an authorized equivalent for static serving with correct JavaScript module, WebP, JPEG, JSON and binary MIME types. Confirm the host does not rewrite mesh URLs to HTML. Return the exact verified URL or explain what remains local.\n'
    ),
    'requirements.in': (
        'numpy\n'
        'scipy\n'
        'Pillow>=13.0.0\n'
        'PyMuPDF>=1.26.7,<2\n'
        'ezdxf\n'
    ),
    'requirements.txt': (
        '# CPython 3.11+ including transitive dependencies and cross-platform wheel hashes.\n'
        '# See SECURITY.md for update steps.\n'
        '--require-hashes\n'
        '--only-binary=:all:\n'
        'ezdxf==1.4.5 \\\n'
        '    --hash=sha256:00910275480cb6eaa93b3fa77750c97df10c872f66d0bab6733d7d62f0c65169 \\\n'
        '    --hash=sha256:0b2b1bd330a4919433434585a363dc981e0d62833f3bde3582b40bedc0b31425 \\\n'
        '    --hash=sha256:134583d18a4ae33285dba0ca40031ca8a83071b4fae47ca8b42e58c4ccd1f257 \\\n'
        '    --hash=sha256:142bd1ab3abab8bc044b2fe3f4b3cfcc2f420de711070cd127cdfa37cbab1386 \\\n'
        '    --hash=sha256:1536621f04ce1b631ff03c3a17b0693f8e5a947390cf0a6ec2b591abb395ef7b \\\n'
        '    --hash=sha256:16aa81e58c240f1042fc37f5b3d708bff0c5d3e7fc59de1ea222c0d52dafb18d \\\n'
        '    --hash=sha256:1840324ebd6397b5ce188644774cc4df68efaacd56b041b61e2d51416d59abed \\\n'
        '    --hash=sha256:199c8beb057fdb90f962de4b15a8e142820ca0c3807a13fe47f241cbe8702a88 \\\n'
        '    --hash=sha256:2d16fd258953e724495be76d6545932024a182569d9672d04eacedda49c0cd9d \\\n'
        '    --hash=sha256:373e35d7dbbb977cd2cc28e3bd6d4bfa7620f929a0d29a977a35d26fa184cf24 \\\n'
        '    --hash=sha256:3b8de3e74ef5190bf5e3c59797fb2edc01f7ed3252014b51aae7c7bb40db0fb3 \\\n'
        '    --hash=sha256:3bd9d2f9789cc67012083d46d7e8b9d6432229e881678596a31867a034b1a135 \\\n'
        '    --hash=sha256:4278fe1cfe626bddda3a8eff363ce9025bafb6649f7810e992b605bda4d71a29 \\\n'
        '    --hash=sha256:4aa70a16aa5010d10f19cc098700ed2edaac9a91011ec694f4720e7c22096ca7 \\\n'
        '    --hash=sha256:500b21a3de29711ca1ac3401f482da88bded991f4872d17bebda49f85f20b5ad \\\n'
        '    --hash=sha256:5dc05eea524b1cfe7ed2171fb93b2e9463a7710e1d069120203895b925a3936e \\\n'
        '    --hash=sha256:5f6836308248ffaae7a8519a002cef569b9005c0a6361650db8ece144fb2ed0c \\\n'
        '    --hash=sha256:6dc766309c532f5a051ff469939eb49e8ab622dbabbc3678af76aa0678cab7f4 \\\n'
        '    --hash=sha256:70a79ec7d40990f60453e3c87ffe9f668907ee061cf6f4c0a3794d032ec2b40e \\\n'
        '    --hash=sha256:7f47861a184787724c618f543b6da0ba98c24543f24ea094f1f0ca4692a788a9 \\\n'
        '    --hash=sha256:7f489fa5ee0e63109d468bad715e4b25611c5849b94d61c30b9edebccb640cc0 \\\n'
        '    --hash=sha256:84261fbd571c218cf68fe05f54a88b3135a6bbc43349b678f06ff3e348cd62e6 \\\n'
        '    --hash=sha256:84643365cf1b9b91339ce226bc6773f5c520398ade2d5f8a7ee746b00c6f49d6 \\\n'
        '    --hash=sha256:86bc50eb263948cf60779ad83e6150219717d96161cb9bf37bd977e3da3d3863 \\\n'
        '    --hash=sha256:8b0a9c6484eccaada9496bcb7cfa45ddb5c911b083074a8fe53b540d8e90d6ad \\\n'
        '    --hash=sha256:991c43415fc4ad458a978dfb0f1a58abf92db3f41105d4c38389903dd769874a \\\n'
        '    --hash=sha256:a6c3bbc1a65ce764d97c5beafe6ae693d8ed14c6cdae366b50e1974a79d4a00a \\\n'
        '    --hash=sha256:aca09b7db69edd0eaf518f8d9ff1dae57bf779dc44da525fb7a4570a8d0b2276 \\\n'
        '    --hash=sha256:b5517487951a2df1bcb2f9ee2eb3b03c78dc15ea20bb91bb6f6a1aeba56870ca \\\n'
        '    --hash=sha256:b5b637c9bdb510e2ed9d49ddd841595dbf98c0181935387c5c9b841ce8418ff1 \\\n'
        '    --hash=sha256:c08e5415d826fd742cbb25e64947aba8ee424a61ce279433c7f63bed057b8272 \\\n'
        '    --hash=sha256:c95d35e65fc992d0ec1d90d8bd048708046c6bd7b6ae7ffb045f7e0b61e71b30 \\\n'
        '    --hash=sha256:cb267648afdf46c499d7d7afb09b31267bd1c2f40ffc76d936adc02b19d1cc9e \\\n'
        '    --hash=sha256:d22fd3bad579b6a190f620540df06c4fe5b6283442662041ddd104d568fa0d0b \\\n'
        '    --hash=sha256:d26ba27b2680756cc4e3f56970f2bcd97187e5cd5ed20ffdbc9368afcba3d0bc \\\n'
        '    --hash=sha256:d6c7389b1a1e1e121138e5656735d063a5f380ac52d29db18b049fca94f8d18c \\\n'
        '    --hash=sha256:d9101c2df6a937e0e8a2e9200b90c12556f6cadca5d24ff4b244b3b5a94f0806 \\\n'
        '    --hash=sha256:dadbe2e9062755c12bb3aa7efe284a267fb8310092f4696e3075b5c5d751d0c6 \\\n'
        '    --hash=sha256:e78a6b6aaac31f915026694f669cb3172636380caad9ec41007636f034013106 \\\n'
        '    --hash=sha256:e9953e6fdcac99dfa516a2ae95bc40382f2bf577658c7c0dff89d07def807969 \\\n'
        '    --hash=sha256:ed8386ca7369db27fccacd1bfef7b89839617004fdfc2632b1295e2471f92386 \\\n'
        '    --hash=sha256:ff7e9fe0e7367e6f07c99b894d03e362c5e3b94dea0760f1f1ecb5bfd8cccb5d\n'
        '    # via -r requirements.in\n'
        'fonttools==4.69.1 \\\n'
        '    --hash=sha256:017ef6361db599dd1f16c6508cc929607d690abdb66824997582819a21457b9d \\\n'
        '    --hash=sha256:02f39e7bafb18cdf77aa918501d8176c7abb085cf5caa8c6700daf37f80405a3 \\\n'
        '    --hash=sha256:0bac72578753c83e902f44be7c881b8b415569da7ce815a192603729ef30eba8 \\\n'
        '    --hash=sha256:0c5bd43871a8b763ed7c3e19320e7293cb758bf0cc3f38dfa9621e45be415f07 \\\n'
        '    --hash=sha256:10a0effa186298c2ad6f5e743d85387b7ccee3692d57c5c8a33258177f07fb8e \\\n'
        '    --hash=sha256:16360f39bff8f5180ff6fc5b1db069aeb5a5ad34f310e65703a37051974bd92e \\\n'
        '    --hash=sha256:16547febc419641e57d3630c9027db42d1d4d87870c9398d6195a643171b79f6 \\\n'
        '    --hash=sha256:168b7389527bae9c585277270714a5c733d8b1905287ab686672351379cee2a0 \\\n'
        '    --hash=sha256:1761f85fb01fbea8fee9f7d1addbcef4b4ea145941a7a371f475a62e8aa96cdc \\\n'
        '    --hash=sha256:1a5db60afd86a933a755e62bef2dcdd2156ea0d7b5c501ecfaf1fbf29d733b4a \\\n'
        '    --hash=sha256:1b7a214d39cd38e9904c4302ef3f3987c72c1a36577d91c04efa718cb61252b2 \\\n'
        '    --hash=sha256:1cc82d3dc7bbd22f5413f5f106d9bfce90e77d9eca0ae5a73d8f5bdb91476efd \\\n'
        '    --hash=sha256:1de071656a22f564cc1d2a4268120336478948ec361af9d14535fa8cf5a15975 \\\n'
        '    --hash=sha256:20df01aebde8c1a7da627f3ece9587d544814c092a4e0beb3e6ec1745f451892 \\\n'
        '    --hash=sha256:20e9dfac71694d9eeae48bb53c877bdf43b914794d69a769940728a1929cc835 \\\n'
        '    --hash=sha256:267dbdc676f388b241899d3b8475264f41cffa6cf41330b46eabe0242363e37d \\\n'
        '    --hash=sha256:2a77c569b5556ac9222bbec70330bf647f5d63279d70fc6a5b21dd13e36600db \\\n'
        '    --hash=sha256:2c1af38f6865e04303c469db43ede638a75b001103495254e7ad702f1ba43230 \\\n'
        '    --hash=sha256:2dbfc4666c94f45c573c9b55b17dca57173e3d872041bf10eed03ae719a6d134 \\\n'
        '    --hash=sha256:3c1f2c17f7b6f87abcbb89cb200386bbb48bd106483ad4250e669f5022b2460c \\\n'
        '    --hash=sha256:41130f24b457d09faaa038cb770956146ebef8040b05c17914c97ba0e864be0c \\\n'
        '    --hash=sha256:4197b60631b02a633ce99870a61817db1065e4e000f65d2747833acb0da54ea6 \\\n'
        '    --hash=sha256:42d8b7c35023553e4adeaab89266fbcf47871675bea53111c93c030e733c3160 \\\n'
        '    --hash=sha256:44d291b5ad3b142d3a10d39b9acb04da1e9e20bcc3732c543f15fd37fd8b413c \\\n'
        '    --hash=sha256:4724852d6b2e613782286f247153f0a77bcb06c2a291b129400de582f208cb4d \\\n'
        '    --hash=sha256:4b2b7fb2fb7003adcab018bca2601bdf4597df782fffe8dcdf2ba9188a1662d0 \\\n'
        '    --hash=sha256:56dae8593a36baead9c3aedf8e4f06a3f0a508dfe12eeaeca47bd4f1fa26e1ba \\\n'
        '    --hash=sha256:5fb1d0f41d7b1c1fe5f50586ae72c19d7fc801a58095c45db7eceac50c2d8c5e \\\n'
        '    --hash=sha256:6186fc88e6d2a899bf5dfc4a9f959beb4d19e6e8e1b0d64617909706851a03c9 \\\n'
        '    --hash=sha256:62f4c1a2162fb29c615c4eca17de5afda4069baa34ad7ecf679ce0da07cba672 \\\n'
        '    --hash=sha256:634d7302bd50476e9d4b880db62e4a97d93a1ff516b37ade75bd12d0284af50a \\\n'
        '    --hash=sha256:67e94b0be5657a62ee5f96fe9eaca69eaac9e7d671574fb5fcb6f6ac3facd35f \\\n'
        '    --hash=sha256:6e57b734b6e53b04995a202bc85bd6b1055c83f501e17abca61ce9ef1b4e9d37 \\\n'
        '    --hash=sha256:702578c858ee25a1ddd9b95411a7ce0cf134263e06e230a553ab2b56b96862aa \\\n'
        '    --hash=sha256:845682da756e7d04f194778a9bdde667f34ab12da9d51068fbc752043d125150 \\\n'
        '    --hash=sha256:84f2d9610b216bd13d2b9a2a26f0e7d31791f4564a7d5a8bc3048919ec2b678a \\\n'
        '    --hash=sha256:880c714c885d03be2059a1ea514be11f92ee2eb54ab9b641e701a79d72b86348 \\\n'
        '    --hash=sha256:922bb6d9c8113f8320d111c1e7d138ce80d32d7aeb290e766a9ff8c3bfb966c1 \\\n'
        '    --hash=sha256:9cb69f5a28fc736befee9ee6fc12c23681fcd6fc8b35fe3bde59861adf77dd8d \\\n'
        '    --hash=sha256:a1dedfe496cf57d0ff5f3874aaa87f618a61062e39d9cb6a8b809b87a8fe2ee9 \\\n'
        '    --hash=sha256:a489f75c71414a4c845a924a61bfdae6196e7847aa33c62f1d517c8670c3d80a \\\n'
        '    --hash=sha256:a939ef8b4bf65cbb8e7de316700e4dd0d4151c6a18882599a6f13b5c7b071c63 \\\n'
        '    --hash=sha256:ad1a471e2bf87980df95671fdf299a2d31aa8a61a44b2e8b577d062de3cd412e \\\n'
        '    --hash=sha256:ae2e9c0d727b2d0a5f8a02318107d49bb7169687f47c123eaaa665d61b5e45e5 \\\n'
        '    --hash=sha256:aefc016b617d7e860aeb139656d31382fd5239a8ac714780cdabd1f0a8ca6d96 \\\n'
        '    --hash=sha256:b0cb2e51c290ef0b9b997746745d518f611887b688eb7b5356b50cf1ed3b98ed \\\n'
        '    --hash=sha256:b5d90b9fac1989a85661c3e4b2a9d482f98b62b7fdc817178f117a26e7329118 \\\n'
        '    --hash=sha256:b8049f31d648732458a4b1c7b2e68b5ce90c7f033961990bf3dbfecfe688343c \\\n'
        '    --hash=sha256:bd0ab3278a88b8da248086236e4babc8b8b7e5a2293b47d2042323d60d7890da \\\n'
        '    --hash=sha256:bdb61f68ab0eec23c7bfd8b21ada1f81a65f0bcb82a7140b3f5b63a293265b2f \\\n'
        '    --hash=sha256:c3b749eb66ee30072e35948cdc1b4653eb7dd8bbc155406acfea65e9579a0e1f \\\n'
        '    --hash=sha256:ccf9f1afad6f0cf485f23322a100ece3c0bf12bd673d5ce9c007a2a0c766729f \\\n'
        '    --hash=sha256:ce2489d42524fecd5880eaf33a845099dfa31cf255a3b409bb0e0fbe24503b38 \\\n'
        '    --hash=sha256:d09a2ea8ed4c71ac52e789ba9313da3e26cee3f812400d7e8a8b3a38d0f98dfe \\\n'
        '    --hash=sha256:d1f2c6857c79609d3680efb63f8de06d4604752a8a57f6d684e8651b13d424f5 \\\n'
        '    --hash=sha256:d8421685945c228b9e43634a017bec8912ee43408aef5cf0d419333e9aab03d5 \\\n'
        '    --hash=sha256:d8867ec31e3e6c35a877317414999243bb9d827fca44c6cc53dcfdffed1ad6d2 \\\n'
        '    --hash=sha256:ddd3fe4dbcfad028944eabf123fa848780180bd5c52381a7b448edbe2d98062e \\\n'
        '    --hash=sha256:de09446b2cc483b04b86230f3e1d3733f044372c438a6561b523c128a9939c20 \\\n'
        '    --hash=sha256:deb1a0444dc2b460b946a0be91ce917d814ac82d830677475bb8bec9eaddcf3f \\\n'
        '    --hash=sha256:eecfdfc4ebd28fdc8938536516c50ebc241b5520ac4adede6fdd498defe1a829 \\\n'
        '    --hash=sha256:ef194c7d1be37b12201b427e6efb58bcb9479c1d1086acd67fccfda5c7a2f05d \\\n'
        '    --hash=sha256:f3e90a720ea5dcfb26fe604aba49250a174620b3fc08d7c0350e6fa999e7d5df \\\n'
        '    --hash=sha256:fc373eed76df520e33cdc37709f0e86c2b519a54faa0e84e7d9f772ce88d063a \\\n'
        '    --hash=sha256:fd54bec546f8aefa27433ede1fa351aa1d659010afba77a4051636ea3ffdb384\n'
        '    # via ezdxf\n'
        "numpy==2.4.6 ; python_full_version < '3.12' \\\n"
        '    --hash=sha256:001fbb8e08d942dd57599e781f2472269ee7f2755fae407b4f67b2f0b17da3f1 \\\n'
        '    --hash=sha256:0280e0356c0829a18d9de1cb7eee50ec22ca639878d7240307ca0943d73cd2c4 \\\n'
        '    --hash=sha256:043191bfa8eab18c776647b62723ac9dddece59743b13f49b2016094129c2b3f \\\n'
        '    --hash=sha256:06ca2f61ec4385a07a6977c55ba998a4466c123642b4a32694d3128fce18c079 \\\n'
        '    --hash=sha256:0a041d3d761dc3c35cc56ce0351506a02bcbc25f7b169f652435141a17db9096 \\\n'
        '    --hash=sha256:0ab0a9c4ffb1a6d95ef519fe4247dba8eb6b18ad93999f76b7f657039acabd47 \\\n'
        '    --hash=sha256:0c9136e14ed34a9e343a31c533d78a9813a69a3148332bce5e9821cb2f996e66 \\\n'
        '    --hash=sha256:110f8b71aacb688ec69062bb7f6938a0f8acb01b7c1c4beb453c65b6d234584d \\\n'
        '    --hash=sha256:112b06a867b235ef466ed3508ddf0238050df9c727cafb5301ac385b899189a1 \\\n'
        '    --hash=sha256:17f9ade344e7d9b464a084d69bcf18fc691cb1db67c62ed80820bf4926d78f0e \\\n'
        '    --hash=sha256:1e254a00cdf42b1e4d5b3d68d33af63268d41340d8885df2ab6470f2e1500147 \\\n'
        '    --hash=sha256:1e978ec1e8bd0e0e4de6bb75de9d30cbb74db6b6a2bb727618613703ca0167dd \\\n'
        '    --hash=sha256:25c692919ac5a01f170a3bfcd62d745b24fd095c353d50812637d6fcab442e75 \\\n'
        '    --hash=sha256:260a5d70215b61ab4fadf5c7baacd64821842975eea312125ed3c39a6391b063 \\\n'
        '    --hash=sha256:2803abfebfc990042cd494d8ce2d5f82e9d847af6d35ec486923aa19dbad5e73 \\\n'
        '    --hash=sha256:29a287e0cf63ff528da061de6b9f64a4618da591ca1046aafc54062e40ca7eab \\\n'
        '    --hash=sha256:29cb7f67d10b479ff07c17d33e39f78c07f71c40ef30d63c153d340e96cd3fb4 \\\n'
        '    --hash=sha256:3213d622a0283a39a93d188f3cf72b26862df52fbb4ca3697f51705016523d41 \\\n'
        '    --hash=sha256:33111801a01c12a8a1e3721f0a9232f8cfc8ae2c6b7098167e6f623c6073f402 \\\n'
        '    --hash=sha256:357cc07a6d7b0b182ff02249616a03742827ebb1277546b5c7cd7f7620a45698 \\\n'
        '    --hash=sha256:38efbc8de75c7a0fc1ac190162d892787f3f47b57cc291231aafee36b80982b7 \\\n'
        '    --hash=sha256:4081eb135ac24158bd51cdfbef16f1c64df7063b1143f24731387137c092bec8 \\\n'
        '    --hash=sha256:40fdc1ae7125e518ea98e53e69a4ebc27e1fd50510c47b7ea130cf21e5e1d42b \\\n'
        '    --hash=sha256:4cfe66903cc32a9921a6733d96b19bb6abf310397581bbad89c228f5abaf0ee8 \\\n'
        '    --hash=sha256:511dbaf848decaaaf4b4ca48032619fb3138710c4bf7da7617765edad1ef96b0 \\\n'
        '    --hash=sha256:55cced7c52e981362f708ad635198e97a752dfba412cc03c23bbf3bd8d5cd662 \\\n'
        '    --hash=sha256:56b39e5e0622a09a25bf5baf62f4bcf0cb8a41ae6e2819cf49bbc5a74c083f91 \\\n'
        '    --hash=sha256:5dbbdb29840ca3d91ee0fece42fc29278886d908280bfec0a5846c6f901a3eb0 \\\n'
        '    --hash=sha256:5f9fb9157b4ce2971008323afe46053787b526ef624fea915b261468a8421a0f \\\n'
        '    --hash=sha256:6180d8b35af935aed8ece3a85e0a43f87393ae0ac87c8d2c8bd2c993f7270ef3 \\\n'
        '    --hash=sha256:68a5124b13fa6cc2086764a20005d30bc0548146f7f5322f02fce212ca14317f \\\n'
        '    --hash=sha256:68bb27509ac1b9a3443094260f6326150663b06abe40b73a2f81160623da5b67 \\\n'
        '    --hash=sha256:6f41ae150c4e32db4f3310cdaf64b1593a03dbabe29eec77fc9b50fe64061df6 \\\n'
        '    --hash=sha256:7265a2f3d436e54ef9f2b52b5c937e6be778781bd97a590319d7348f1c1ca997 \\\n'
        '    --hash=sha256:72fbe16c6fac95aedf5937fa873445cec2110be35d8a4e9433d7501fd98dae6b \\\n'
        '    --hash=sha256:7d92c3819208a60205a12a245c91ad70cb0a85336659b19b834205573ac8456e \\\n'
        '    --hash=sha256:8155154c7c691289fe18f510b5d4657c68c67989f293f0535a91360392ff6538 \\\n'
        '    --hash=sha256:81a1cca95ed5bb92aa8b10dd2cdc9a0d3853a50fad926c28b5d7e8ea54389627 \\\n'
        '    --hash=sha256:89cd468399cfd2504718f0ba50e410dca55a170b61a02ad92bb18c8a65186e93 \\\n'
        '    --hash=sha256:8ad03c0965fb3c692200e74d458ca28c1dbb4ce96f9a479a8aa041ad5fabca02 \\\n'
        '    --hash=sha256:90f9849678c75fe7afa2d348ac842c168b0a4d3d61919687216dfc547976d853 \\\n'
        '    --hash=sha256:948424b06129ce883307e8cff868c31396d8dc7630a59c61d70d98dbe70f222c \\\n'
        '    --hash=sha256:9cd5ffd25db4e7ba6a375693b3fc0fc1791ec636c17db3720da19bde7180ec43 \\\n'
        '    --hash=sha256:a0df0043bdb289bde1f62da130d20df23d58b45429f752bc7a8fc5325a225ecd \\\n'
        '    --hash=sha256:a2c306dea656c12c68f51f4cea133cbe78ca7435eb28c735eac1d3ebe73be6e8 \\\n'
        '    --hash=sha256:a7830bab239b79cda9c08c2da014761cafb48da6150e1da17ac06283f43b6089 \\\n'
        '    --hash=sha256:a7c711e21628b52034bb5ab8d1bce291f752fcc5e92accc615778acee1ff4778 \\\n'
        '    --hash=sha256:aaf159caa35993cb1f56fb9b8e4610d35758e7ca005412eb1daa856a78c9c4b1 \\\n'
        '    --hash=sha256:ae506e6902902557576a26ff33eda8695e7ecb3cb36c3b573a0765dee114ebdb \\\n'
        '    --hash=sha256:b507f5c4c1d508876d1819b6bf9a49d365b96320b5d4993426b33a23ca4b8261 \\\n'
        '    --hash=sha256:bf162abab1c1a736333192707cef898e735a5ca00f38f27eeedf44b39d9e85eb \\\n'
        '    --hash=sha256:c1a2af6c6ef86344a6b0db6b97834208bf598db514f2b155042439b62605601a \\\n'
        '    --hash=sha256:c2d37ab77531417474168eb79d6d80b14f821a966818505d03013d0833edb7a8 \\\n'
        '    --hash=sha256:c4fc99836233ea196540b17ab0983aff60ed07941751930f5f4d05bc3b3b7359 \\\n'
        '    --hash=sha256:d581b735e177fdcdce6fed8e7e8880a3fb6ee4e3653a3ac6af01c6f4c03effc5 \\\n'
        '    --hash=sha256:d6da64deb6b8ed903e7560180a92f2d804ee1ba5eeb849ac2748b8c1aba1f6d7 \\\n'
        '    --hash=sha256:d8e8286dd7cea7895157318d1b91cdacac64c479f3cbc8dce548331728484751 \\\n'
        '    --hash=sha256:ddea102b48f9e339f3948bf22040944184627a30fdf7f858667673b9c5f033c8 \\\n'
        '    --hash=sha256:dfa20cc6ca228e6b155b11da03825975ce66aea520985dbbddf0f2a5a495c605 \\\n'
        '    --hash=sha256:e3e5193ef5a3dc73bceee50f7fdc2c90dbb76c42df8d8fae3d1067a583df579e \\\n'
        '    --hash=sha256:e3eeb0aabd6bd5ce64faae67e9935203a6991b4bc2a485a767fbafb2c5125f45 \\\n'
        '    --hash=sha256:e5805d5a22fd19c8ccff10a9561f9df94436b0545619ea579db2d3c35294bce2 \\\n'
        '    --hash=sha256:e85b752a1e912b70eaad4fafbd4d1238007ab221de2009b9a2f5ae7461239895 \\\n'
        '    --hash=sha256:eaf7fa2de5c0be8ae6ff8e9bea2ccd725e980541244521d8d4b5f3354a27babe \\\n'
        '    --hash=sha256:ebfb099f8dcf083deef3ac1ca4c1503f387cf76296fcb3816b66f5ecb5f54fdb \\\n'
        '    --hash=sha256:ece3d2cfe132e7d51f44a832b303895e6f2d499c5e74dfbdb06ee246147a304a \\\n'
        '    --hash=sha256:ed9749eef4cbd126da3dc1d6bcb3a57f5eb7ac6a6484146bdbf743f552dfc577 \\\n'
        '    --hash=sha256:ede83e07a75dd06bc501566c1eca2afc0d61677c1472ac9ad93fdee6e638a48d \\\n'
        '    --hash=sha256:ef4aea96ce4d3b074422cb4f2f64e216bf9e213004bb58ecfdf50ea02ea8eb9a \\\n'
        '    --hash=sha256:f3a3570c4a2a16746ac2c31a7c7c7b0c186b95ce902e33db6f28094ed7387dda \\\n'
        '    --hash=sha256:f407cb6b8e9d6d8c626bc73c945db1706035af8fd632295547bf1c9e46d092d6 \\\n'
        '    --hash=sha256:f74a575920ab21fe304421a3fc28793d82e299cae9eccb37084e9fc7f3617c20\n'
        '    # via\n'
        '    #   -r requirements.in\n'
        '    #   ezdxf\n'
        '    #   scipy\n'
        "numpy==2.5.5 ; python_full_version >= '3.12' \\\n"
        '    --hash=sha256:08f1b9abf1707fa89c125aaa17e78389c063fb20ce37a141b47821e996f4a1db \\\n'
        '    --hash=sha256:095113ee2ceab6a9501b184eff5ea806973d3a63d74a8cbc15e4911e754da9c1 \\\n'
        '    --hash=sha256:10396f7c5ebc37d8f3cbdec44e3313912ccc2dc5841cc905de5de54ebbe8e2d3 \\\n'
        '    --hash=sha256:178cb1eaed819b2cb4e398c554b0776d1499f307e30cb58b9bae1921de35dae6 \\\n'
        '    --hash=sha256:1c24be6a82f5f257afc4dbefde4c3b56dee02146dfed2be2811940e79576b237 \\\n'
        '    --hash=sha256:20145b11776d2f7570cd61351b156a51d3a341822282095baa819d87272bc710 \\\n'
        '    --hash=sha256:228e3d90e967495d61ddc79dd64e95267aae3bcf1b1c516a6186429106a0b444 \\\n'
        '    --hash=sha256:229743571f901a082f031f511dc4f926b4b4a714075d98b1ff2af62d836365ac \\\n'
        '    --hash=sha256:263b2aa236d752b18f90c5107137d24b2e3856d7db37725609f0ab5bcdb58881 \\\n'
        '    --hash=sha256:2a9c502cdb9a3050ac1686774624cc278658b11f72e11b971a3a8542d6ded357 \\\n'
        '    --hash=sha256:2abd39cfbb3d2af11e9bc8cc92b08cd089b0975fe9b1a30c8b7c740c67d397ce \\\n'
        '    --hash=sha256:2efb2ae4e0414b6bd636dde7235c158cd65dd52891ff64a320a4847a8ce7400f \\\n'
        '    --hash=sha256:31e5be6cd4b896004cb9e416741612ade530fc9a04bceca5219cf66a675113b4 \\\n'
        '    --hash=sha256:32dce94d74bb4d5bb058d65b0d9dad7fa61d07ff9375fd7695d8aa7ea82ee73d \\\n'
        '    --hash=sha256:3cedc2980b45794a6a2cfee9c8c3a80f04517082cc1d387e4cc895506c481696 \\\n'
        '    --hash=sha256:3d59ab8f6bfc4ffd29b0f558450e17922c1bc88459882e37726fbcd5834afbfd \\\n'
        '    --hash=sha256:410eab02c6718cb42d06ccbb8604659f3522d2ce06ae70cacd5042092659f5af \\\n'
        '    --hash=sha256:4302902ebf82d37f446664757be59db53587822c8b35f16368ca69fe66ec4315 \\\n'
        '    --hash=sha256:479e43c183049ec1a820eeb36549e493924f56b3e893a1d5865d0fff12abad47 \\\n'
        '    --hash=sha256:567994389edd2963b643d63d826138402a63401176f1daf84dbb3204eb838b39 \\\n'
        '    --hash=sha256:5cddc243c75114ba845f01b1f87aca1572dbf7b6c2d88636ed3e1d2bccd7f1bf \\\n'
        '    --hash=sha256:5e202d5facc9c0681834018062466d0b3eabd48c540c3570f72905c97f641a90 \\\n'
        '    --hash=sha256:704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507 \\\n'
        '    --hash=sha256:7ca51125c76817de53473dae31ddc17213776472761bea9cca68a1a0037a4827 \\\n'
        '    --hash=sha256:7da9a248f149cfbb220c6da964a59c8d051d516704f7758acfb81eb382a05d97 \\\n'
        '    --hash=sha256:7e71ac4284c700afa654e2d15b1b174166710dca932f24045e5dc92001b5bda0 \\\n'
        '    --hash=sha256:7fb87c4bcc73850ef433a0c42f096b010d3d3d284e9d00028bb030b43df3d078 \\\n'
        '    --hash=sha256:824025655df929268bfe6b47ed91a00d14209a6f760847cf150be446829e1ce4 \\\n'
        '    --hash=sha256:84dfb1611993a3525b250c955b1e2ebab6ce0ed36e4ab4dd5746432dd362fb5d \\\n'
        '    --hash=sha256:86868185bf4b6c4e5a8628ac42cfa165cd9530266c731f7dd1d11b4ad7e7cd1c \\\n'
        '    --hash=sha256:919eb420662b0b4ba34889df503f3d5329775b0c1d5f7e5f5af4fba8315b1e30 \\\n'
        '    --hash=sha256:9c3e1ac3cd5d3329f4d38709ff4c21f0621bbe8779c094d6de8ec8347246fcdc \\\n'
        '    --hash=sha256:9f44875964889bd9088cf838d191b58c04088d10b4dc9b140e9da2431ecfbb60 \\\n'
        '    --hash=sha256:a0750f2156d53446caca85663d0b65d67214e1664b9050454a731ea1418d176a \\\n'
        '    --hash=sha256:a207eb88a18e30add597c366c1db7e79f48fc94084b8e7dbd0eefb95a645db12 \\\n'
        '    --hash=sha256:a3856a97e48ed8371c680fb04120b99fbcc29f2076ebe6dc3deb34f77947c5ca \\\n'
        '    --hash=sha256:ab3ff087826c49d07953d0219eb00663ce5b1a0ef0a6b757e1ac041b09387428 \\\n'
        '    --hash=sha256:ac910558645a4b006f70596b450712b8564730c1b2ac10291fcedd656d321ec0 \\\n'
        '    --hash=sha256:ad0c8b963f9281f2eb118e283eb61964c716c8e344ed8e8c309b49c586d41ed1 \\\n'
        '    --hash=sha256:ae2b8285d0b4eed24739c3ca9ec0fa424a0247489c01e1d5fe2815a599e11d33 \\\n'
        '    --hash=sha256:ae9cfe4e985139c5f2db69d4310de7348bd0abc02cfdc06991c4419065f6fdca \\\n'
        '    --hash=sha256:b3d328eebe0056c634878c251131d73d74e0c4af317a3aea718816d6fa0bb963 \\\n'
        '    --hash=sha256:b5d08742de581c9eb61102768ccca125a2982913de399611b56981a07278de74 \\\n'
        '    --hash=sha256:b6e30929e3443f46aa7be2749fb003fefbbad6b6a1e2168bf8850a55b657914a \\\n'
        '    --hash=sha256:b6ecbc1ff292c6799067d8064a4dd35cd25ba9d1a24aa41dd635d701691a49b5 \\\n'
        '    --hash=sha256:b7dd0287b6cdd35a27d5678a56b1bc508ff206c2b78b30b4821dd5c3197b393a \\\n'
        '    --hash=sha256:b96e9ee49ccbdb5676359f852a4497f7a9c5df6c377d8877f5330d6fd3ff42e4 \\\n'
        '    --hash=sha256:bea7de36bb304a850710c1dfbb35e7cdb9a005928106a3adfc6dc3a753469dec \\\n'
        '    --hash=sha256:bf6fa5a4d73b3a9699a57b8824d4863acde7241808a5305882222843537f02a2 \\\n'
        '    --hash=sha256:c48960d420e90cf305cb1fde0d4e6082cc90512cda87a9acf0b6e04e91cf4abe \\\n'
        '    --hash=sha256:cc6eb7502facce90349b4097a26821af224aaa0ab36e78304711cdb544352882 \\\n'
        '    --hash=sha256:d0c7c0dfabdcb7cde080b7c9ef301c7533e90110198b39965141a903c7dddcf8 \\\n'
        '    --hash=sha256:d64daa409e9b1ac818b0c59e47b005f802e130c8281e40c6a2f7e70c43f75e0f \\\n'
        '    --hash=sha256:d7d9be35d50366fe5ac28188364154c9e1e22ad1b977a06c9465c0680c8eeefe \\\n'
        '    --hash=sha256:dec156cda7322bcb1479ca992794705fe226a911b0ffebe13bff97fa1f3be63c \\\n'
        '    --hash=sha256:e0608d1585557b68dcb6a70a41654f7536567960afad79d91752d2863b242b68 \\\n'
        '    --hash=sha256:e0b87886bb45621d9279dad4ab9f2d154b5db0b019d378c107b8f71527b06a4a \\\n'
        '    --hash=sha256:e0cf407a83118faf0463ade48a4533982f1737c7c58aac29e08855f7d9ad2977 \\\n'
        '    --hash=sha256:e10e81d1db6c8fa507f61bebfd1ea383971dbc40c2005ed4db88fac5538b1ef6 \\\n'
        '    --hash=sha256:e99bf8a3d54693f2063fa6c7d13955d460a9f543d9dbc80e69a92da288259b28 \\\n'
        '    --hash=sha256:ef2a874cc70e2132c1c499268bdc34e211a715e481bc33c97b8a0190f2559295 \\\n'
        '    --hash=sha256:f5e8603f0892d1b848e12124863b5b29af72383ee9b25ddc6fe4967d4c1ee6ef \\\n'
        '    --hash=sha256:f6622e32cb46c60bee3b2c7dd7f5c22bdc86fcb8630336b4822ec81c3986111a \\\n'
        '    --hash=sha256:f82a7567c590ff266f8c18fd527a0662edde074de11be256541a656e274f2b05 \\\n'
        '    --hash=sha256:fd47c92e0d1e53f9498b1a30305072434fbae6b5a305cbcab514f959e9ce0fab \\\n'
        '    --hash=sha256:ff5c1ab54a637c0adcdbb69ad10e5c4f1c4dedba69c0d1de383249b70c36908f\n'
        '    # via\n'
        '    #   -r requirements.in\n'
        '    #   ezdxf\n'
        '    #   scipy\n'
        'pillow==13.0.0 \\\n'
        '    --hash=sha256:02464da86f561f410e13b061ec37c3068a9cb557a095494157742d07b3c24a27 \\\n'
        '    --hash=sha256:04a63720f79e22fd54d897c233a68314c50ca0603360f54ce2bd5db8f0f43782 \\\n'
        '    --hash=sha256:05cd2cd39055d0b9650060e4513ef4a9a0aea870083950bd046a0d6490f93a22 \\\n'
        '    --hash=sha256:06903aac074d00c988e77a1fc435286dc498506d4ca8d6f69df9babddf4ecc15 \\\n'
        '    --hash=sha256:08b826a9bf1265c76de04a42061d61ea6b109418b7826f28ff1ecdfaa26c5502 \\\n'
        '    --hash=sha256:0d1a9cf7bc6917538b20f8d06b9ab2147e542f68849e96fc58eb66bdf6acc692 \\\n'
        '    --hash=sha256:10b5019883c98f1dd819ca48ffc6f33a91cee04948fe637c605f4345c7cafd6f \\\n'
        '    --hash=sha256:12b0fa15879fe5a9d9eebe66e4e2d74128a773b1a4448010c9c714f45e04b9d8 \\\n'
        '    --hash=sha256:12fbb851cf323cc19aac3eea1df5ad17b57e91e9fe3cfd06100dba7bb8208c13 \\\n'
        '    --hash=sha256:149a1c323ba366f90b48e6f1a6db6582eb50512df374588de56fc909abc0f0f3 \\\n'
        '    --hash=sha256:19b66ca0a4d25cc0200b381ce824c7ea090db61427315e73cfb05dbf1b35c369 \\\n'
        '    --hash=sha256:1c774b9c0ba0d0b356f71530677b39028878a2cae5a93e0a13779cfd17120f88 \\\n'
        '    --hash=sha256:20722cd5375533ad754053363a80b8fb30c79d37930a6f7228030e237ce3bd5d \\\n'
        '    --hash=sha256:20822140c9a2ba9c5e42df342b0a892ab2e102fc0e3db967a133bb9ce3f898bb \\\n'
        '    --hash=sha256:21c32061a5512dc13f87cc7303e120e4d77c2f70df89a35af0e3ce246e5ac57f \\\n'
        '    --hash=sha256:2310e2adfc13c6d457d7d0f2ffdd5c56a74a317650cf765887df8d515a647ac0 \\\n'
        '    --hash=sha256:23edf4ec4b6f4f240e8df6e4985e9ee2ced86474632433e55fb1e2548744bf40 \\\n'
        '    --hash=sha256:2d50500a4a3bc6469adcdb319cf05d688b08ca3bf0f22a05339f3b25b433a599 \\\n'
        '    --hash=sha256:2e31c4e68cffd7b1f116127626813b82fcba19edf6b940a7b0c266d6484d0055 \\\n'
        '    --hash=sha256:34fb3db1149c879343861831728c243c432d4a5afc8f1878ca7612ef8de2a033 \\\n'
        '    --hash=sha256:37290fbef0c73e2d51d594eb78fded7dc7170d1c3ad0a890269e6fd8c8c4e061 \\\n'
        '    --hash=sha256:405be6058e206a86fedce2f715ecc2343f94072d7925251632dffa2c05f70dca \\\n'
        '    --hash=sha256:40a266371ece581e5de13b6635ef78d7487824af80561b6ca27694a88c19bc0f \\\n'
        '    --hash=sha256:42d63be3af4f9b951b199b0a9d23365d37ab14687e6d77b74940432c8515c4ca \\\n'
        '    --hash=sha256:44629d4498c9cb6b2051806155f22141df0d8a929c56134b166655232dfb2f8c \\\n'
        '    --hash=sha256:49c12af515073e9bf511e4ef736743bf70d531a643668722279314b937742ba4 \\\n'
        '    --hash=sha256:4a25756244bdcce3b50580baadf320fa48297f0eeb8e114ba64139a40d4d0fc8 \\\n'
        '    --hash=sha256:4bd024d567eca931b668978d672dba914d4b8e2628e2c3073a2ad178de8a2620 \\\n'
        '    --hash=sha256:4f8db54177035a2b5f717f94475b74907e12a96dc74f6d487f3966b0a4694071 \\\n'
        '    --hash=sha256:51ebb529fc5e8abdd55302f6c3f8943037348ec2384329a3e55677f69ae2fdfc \\\n'
        '    --hash=sha256:567f20f1c75897d7663830da6ea8af719e03d712b1d9ee7f813319f9ece42e5a \\\n'
        '    --hash=sha256:5933fcea5a5ba64c686f55c886a115cbfd92f2900460784a1e79909fdbafd7b6 \\\n'
        '    --hash=sha256:5bdb38ba220b61b4ec31dd1046dea6b016d3c6850a23f43ed8b58332b2fc668e \\\n'
        '    --hash=sha256:5f56499c1a74d2b862beb0c33b8016f99d095858455df9d21583bbbc1c15b582 \\\n'
        '    --hash=sha256:67871a13cf47275201553b536c025da777f997fa562a19eb798af4ad4b97c18f \\\n'
        '    --hash=sha256:67c8d44ad89fa7eb88de5d6ef6199b1e03dd24974f85a67639fc8badb801fe79 \\\n'
        '    --hash=sha256:6a0920cb55df5a4d3f6862964908078c0bd59332bdd1bcd20d14e8c70ef27cc5 \\\n'
        '    --hash=sha256:6bce6a29c3898191f4c9998e4d4e8f69790caeabde46e54da4bc235ce5bde683 \\\n'
        '    --hash=sha256:6f38f3f885a09cafc93fd667b1173a92f379e43785d635e7983c893f0da319fb \\\n'
        '    --hash=sha256:73ee25cf8cf8b75d5a5aeed7cb6588f5e5dbfbb0fde51707b630bbb23897645c \\\n'
        '    --hash=sha256:7b999816b5850a35ada08443e6e03945f1f6488144a83afe2d37b240a552aafa \\\n'
        '    --hash=sha256:7c88c10dd432f3b39ccdafc9ed81d0c21b8fd634502574da76d1bfa4fe2c76d0 \\\n'
        '    --hash=sha256:7d5e097eabd5d4915c27ac9f6e9325bb1e01a7c94d7348b5c4451d3fc30e8521 \\\n'
        '    --hash=sha256:7e91e97a929232cdb828889ee6ad0e48d7f40f4ec38818f4e4a8968b2b1af22e \\\n'
        '    --hash=sha256:7f6299e494e46253d40c34653cac369412f44ca53b5f85d848d3f95b1ed0546c \\\n'
        '    --hash=sha256:816752a5ef76a80484c8c441c85593b7ea9304f6231fc5776ad1fbff7e773058 \\\n'
        '    --hash=sha256:83b37abd87b590acd8f47ca8a61f70893322b11834d36e07c2298dacad4d14d2 \\\n'
        '    --hash=sha256:8619685cad8efc4c38c66d3b36aad854523297c43d748b3b6f0cc03c90ba3463 \\\n'
        '    --hash=sha256:8bf295fe459343bc6093c8e5e0df60bfa189e0fcb775a22e2c2488fdeccc6c0d \\\n'
        '    --hash=sha256:8e459b613cf31f8980f584387b4fe47bf08e076e288d61aa8eba1f7fd4ddbb81 \\\n'
        '    --hash=sha256:8f36aa77f74b14a2103622b196402c71330e4e7cf4122ee45c854e9a01e0eecf \\\n'
        '    --hash=sha256:93ff9c9c3663ce23aaa5d0b6b6abac55359e2a0c06c7e30f3771829af816be63 \\\n'
        '    --hash=sha256:9a635068d9793c7f0d929f39f18b58f1bd86c236e8e7b64167b86af9232ebca0 \\\n'
        '    --hash=sha256:9dda0788a9932776a75d8bcc020076edc308ce2508b51f6739a45e3158b3fc42 \\\n'
        '    --hash=sha256:a192360d512305fe92d3053e4f7627bbad1f7708f1f4ad38cccd9336acabe9ad \\\n'
        '    --hash=sha256:a2a14cd73d5e6c927f644b0110ee81f59c4ef506259ec9183904747f2caacc81 \\\n'
        '    --hash=sha256:a625df9a2a5597fa5e5266e01aefc82604bb85d291e3547981e863560d75da6c \\\n'
        '    --hash=sha256:a6aaa7871aebca081eb5c45f83e845bbd9712ae99fa9286dbfdcee835e63f4b4 \\\n'
        '    --hash=sha256:aa694c49787040943570d61c9b8fc01271bd2a2cfdd55f0d896f8aecdce1a981 \\\n'
        '    --hash=sha256:adb3c2124c68e480f4632d06cb7caa3b48a51678475f483b4edb1c6dee29ea43 \\\n'
        '    --hash=sha256:b84be41387fc00db28c13c02e30d42b02d8d8f6a4a741a1aee6012ca7f1f6039 \\\n'
        '    --hash=sha256:bf97ba1b5542050e9b0c74e632323b6d8136cc99d64e193abebee22fe6013c76 \\\n'
        '    --hash=sha256:c3bc8ee0271387e0b1e3ad0ff893645990a656e79bf9c42f4f734a3642b11d51 \\\n'
        '    --hash=sha256:c50c80e3591e5cf9a8dfa6007d4f10732f02e32263850999286e56ccd650cfb2 \\\n'
        '    --hash=sha256:c6fd031333dedcad7ce3e03d244093f43504f209e86925ebdb2b868fa4037630 \\\n'
        '    --hash=sha256:c87a04e7f152ee4db5dbe15f0bfa3fe628a1aeedbe66b81c43b87f52c813f9ac \\\n'
        '    --hash=sha256:cdcd1ba258178f7356d74170c9a81ba4eab6a5d55748bc402a5a2a6fe6be3510 \\\n'
        '    --hash=sha256:d4737f50d23ddd11d6685faacbb9252887dde0bc7997127757247983d74399d6 \\\n'
        '    --hash=sha256:d7710eb676e9bb68965cb045be0d333b4c0d7f9dfbaa7fbf121385b1588683d3 \\\n'
        '    --hash=sha256:d9b0a2bee3f3e03e9f29057aedb807dbf1e1d96ee1b9d0f422d9db6c8583271d \\\n'
        '    --hash=sha256:e65dd6e75de67b2362a4fa3e16aa627595f65054dc4ec73d64680c84d592fa61 \\\n'
        '    --hash=sha256:e892354a424b1e82a78ba16785822bdd40de06f19446a3d4a28047df1a4f8932 \\\n'
        '    --hash=sha256:e8ca8f69b7c77fa96dad99f8638c1fc4f1c0bed4acaa1baf7a3c31bdb80a0ab1 \\\n'
        '    --hash=sha256:e91c2b1cbeae768c98752e67e717e283d68dae45717b41f2d91eaee648e37b7d \\\n'
        '    --hash=sha256:e98b4f91f99b24b1da72e10621ba181f7281922384a7403094debb4199de6c00 \\\n'
        '    --hash=sha256:ef5fe6b7db3f501c56000ba8fe7c7e1a35ca1d45824fbeb95a67daa85cff4dbe \\\n'
        '    --hash=sha256:f11a3c1358bb3c68012a7b1f41b223c3db9f7bfde90b481df028cfe1c3363313 \\\n'
        '    --hash=sha256:f391dc92a015c478745192fe4f2e120c2af2aba18d9fe0616341cbf537599806 \\\n'
        '    --hash=sha256:f7cbb7a64e7ec664775195e4f81923bc8a93d9451b963f844e59118f63147a7a \\\n'
        '    --hash=sha256:f9bd7d260d986f3553518c5d723544346fa48031f8aef3265d786aeb59845bc0 \\\n'
        '    --hash=sha256:fc481f742ccda20e9ed760b8f978dff50f2a4e9bc253ac167fb0a05b0783ef52 \\\n'
        '    --hash=sha256:ff3fe9eb621fbb9db4c4be33ab946f6bac5f98ab50ca8d3260503653656c961b \\\n'
        '    --hash=sha256:ffea6b2986a797c84b6d1d27d4f43e0b83c73fc16281a930891cd237cf0d08fe\n'
        '    # via -r requirements.in\n'
        'pymupdf==1.28.2 \\\n'
        '    --hash=sha256:2e1b574c0fd2cb238021033fd3c0f9c4388816638df064e4bfb56d9d81736dc8 \\\n'
        '    --hash=sha256:3050a233dde1211efe89ada74e2add6238436434159f46097a1423aad2842545 \\\n'
        '    --hash=sha256:397d6715c1f0df7548a92d0afd8ce370fc48fa47aeefac16be2bc04a16a8227f \\\n'
        '    --hash=sha256:530ef543a3885b3b81cb72a854e7c5a625a9233201221132bb6c31698c6a2bdb \\\n'
        '    --hash=sha256:5e0be7908a715aa20333caddd73f1d6f01e4cd0c26e869fa2dd0b7f344da2249 \\\n'
        '    --hash=sha256:5fc315b425ff1f7afdd1ea2f348205cb19b806767daae7ce4d64115799c2bae1 \\\n'
        '    --hash=sha256:7113846b35dbf0a033f088e4f4fb543dabeb4b0b12c112966a1ca1ee2d5eacae \\\n'
        '    --hash=sha256:ebd244918798502d7b4504c90410d1711a4d7675a32584ca30f1bab419ecbffe \\\n'
        '    --hash=sha256:f89fb2d86d07d643a269f17a093105057e20c79c1d06c103b53600067b6d2b01 \\\n'
        '    --hash=sha256:fd481ed48bef56305c41fb7e05a055c03345c899c7b101dad086258b438f8168 \\\n'
        '    --hash=sha256:ffe91a24edc75c80da2a4b62f50fc0f54632d34fc8fe4cbc48e5c7ff07cf8fb4\n'
        '    # via -r requirements.in\n'
        'pyparsing==3.3.4 \\\n'
        '    --hash=sha256:908d480b884e4c8418067f47abf4c4a90ac920b2b4e9436d6ca18080337b2dac \\\n'
        '    --hash=sha256:dc235457bb2f8ec8dd7c902195634c4287a65c7a8cd616570a530538299fc260\n'
        '    # via ezdxf\n'
        "scipy==1.17.1 ; python_full_version < '3.12' \\\n"
        '    --hash=sha256:010f4333c96c9bb1a4516269e33cb5917b08ef2166d5556ca2fd9f082a9e6ea0 \\\n'
        '    --hash=sha256:02ae3b274fde71c5e92ac4d54bc06c42d80e399fec704383dcd99b301df37458 \\\n'
        '    --hash=sha256:08b900519463543aa604a06bec02461558a6e1cef8fdbb8098f77a48a83c8118 \\\n'
        '    --hash=sha256:131f5aaea57602008f9822e2115029b55d4b5f7c070287699fe45c661d051e39 \\\n'
        '    --hash=sha256:158dd96d2207e21c966063e1635b1063cd7787b627b6f07305315dd73d9c679e \\\n'
        '    --hash=sha256:1cc682cea2ae55524432f3cdff9e9a3be743d52a7443d0cba9017c23c87ae2f6 \\\n'
        '    --hash=sha256:1f95b894f13729334fb990162e911c9e5dc1ab390c58aa6cbecb389c5b5e28ec \\\n'
        '    --hash=sha256:200e1050faffacc162be6a486a984a0497866ec54149a01270adc8a59b7c7d21 \\\n'
        '    --hash=sha256:2040ad4d1795a0ae89bfc7e8429677f365d45aa9fd5e4587cf1ea737f927b4a1 \\\n'
        '    --hash=sha256:2b64ca7d4aee0102a97f3ba22124052b4bd2152522355073580bf4845e2550b6 \\\n'
        '    --hash=sha256:2ceb2d3e01c5f1d83c4189737a42d9cb2fc38a6eeed225e7515eef71ad301dce \\\n'
        '    --hash=sha256:35c3a56d2ef83efc372eaec584314bd0ef2e2f0d2adb21c55e6ad5b344c0dcb8 \\\n'
        '    --hash=sha256:37425bc9175607b0268f493d79a292c39f9d001a357bebb6b88fdfaff13f6448 \\\n'
        '    --hash=sha256:3877ac408e14da24a6196de0ddcace62092bfc12a83823e92e49e40747e52c19 \\\n'
        '    --hash=sha256:3fd1fcdab3ea951b610dc4cef356d416d5802991e7e32b5254828d342f7b7e0b \\\n'
        '    --hash=sha256:41b71f4a3a4cab9d366cd9065b288efc4d4f3c0b37a91a8e0947fb5bd7f31d87 \\\n'
        '    --hash=sha256:43af8d1f3bea642559019edfe64e9b11192a8978efbd1539d7bc2aaa23d92de4 \\\n'
        '    --hash=sha256:45abad819184f07240d8a696117a7aacd39787af9e0b719d00285549ed19a1e9 \\\n'
        '    --hash=sha256:4b400bdc6f79fa02a4d86640310dde87a21fba0c979efff5248908c6f15fad1b \\\n'
        '    --hash=sha256:4eb6c25dd62ee8d5edf68a8e1c171dd71c292fdae95d8aeb3dd7d7de4c364082 \\\n'
        '    --hash=sha256:581b2264fc0aa555f3f435a5944da7504ea3a065d7029ad60e7c3d1ae09c5464 \\\n'
        '    --hash=sha256:5cf36e801231b6a2059bf354720274b7558746f3b1a4efb43fcf557ccd484a87 \\\n'
        '    --hash=sha256:5e3c5c011904115f88a39308379c17f91546f77c1667cea98739fe0fccea804c \\\n'
        '    --hash=sha256:6609bc224e9568f65064cfa72edc0f24ee6655b47575954ec6339534b2798369 \\\n'
        '    --hash=sha256:6e3dcd57ab780c741fde8dc68619de988b966db759a3c3152e8e9142c26295ad \\\n'
        '    --hash=sha256:6fac755ca3d2c3edcb22f479fceaa241704111414831ddd3bc6056e18516892f \\\n'
        '    --hash=sha256:744b2bf3640d907b79f3fd7874efe432d1cf171ee721243e350f55234b4cec4c \\\n'
        '    --hash=sha256:74cbb80d93260fe2ffa334efa24cb8f2f0f622a9b9febf8b483c0b865bfb3475 \\\n'
        '    --hash=sha256:766e0dc5a616d026a3a1cffa379af959671729083882f50307e18175797b3dfd \\\n'
        '    --hash=sha256:7bdf2da170b67fdf10bca777614b1c7d96ae3ca5794fd9587dce41eb2966e866 \\\n'
        '    --hash=sha256:7ff200bf9d24f2e4d5dc6ee8c3ac64d739d3a89e2326ba68aaf6c4a2b838fd7d \\\n'
        '    --hash=sha256:844e165636711ef41f80b4103ed234181646b98a53c8f05da12ca5ca289134f6 \\\n'
        '    --hash=sha256:8a604bae87c6195d8b1045eddece0514d041604b14f2727bbc2b3020172045eb \\\n'
        '    --hash=sha256:94055a11dfebe37c656e70317e1996dc197e1a15bbcc351bcdd4610e128fe1ca \\\n'
        '    --hash=sha256:95d8e012d8cb8816c226aef832200b1d45109ed4464303e997c5b13122b297c0 \\\n'
        '    --hash=sha256:9cdc1a2fcfd5c52cfb3045feb399f7b3ce822abdde3a193a6b9a60b3cb5854ca \\\n'
        '    --hash=sha256:9ecb4efb1cd6e8c4afea0daa91a87fbddbce1b99d2895d151596716c0b2e859d \\\n'
        '    --hash=sha256:a3472cfbca0a54177d0faa68f697d8ba4c80bbdc19908c3465556d9f7efce9ee \\\n'
        '    --hash=sha256:a4328d245944d09fd639771de275701ccadf5f781ba0ff092ad141e017eccda4 \\\n'
        '    --hash=sha256:a48a72c77a310327f6a3a920092fa2b8fd03d7deaa60f093038f22d98e096717 \\\n'
        '    --hash=sha256:a720477885a9d2411f94a93d16f9d89bad0f28ca23c3f8daa521e2dcc3f44d49 \\\n'
        '    --hash=sha256:a77cbd07b940d326d39a1d1b37817e2ee4d79cb30e7338f3d0cddffae70fcaa2 \\\n'
        '    --hash=sha256:a9956e4d4f4a301ebf6cde39850333a6b6110799d470dbbb1e25326ac447f52a \\\n'
        '    --hash=sha256:adb2642e060a6549c343603a3851ba76ef0b74cc8c079a9a58121c7ec9fe2350 \\\n'
        '    --hash=sha256:beeda3d4ae615106d7094f7e7cef6218392e4465cc95d25f900bebabfded0950 \\\n'
        '    --hash=sha256:c80be5ede8f3f8eded4eff73cc99a25c388ce98e555b17d31da05287015ffa5b \\\n'
        '    --hash=sha256:cc90d2e9c7e5c7f1a482c9875007c095c3194b1cfedca3c2f3291cdc2bc7c086 \\\n'
        '    --hash=sha256:cd96a1898c0a47be4520327e01f874acfd61fb48a9420f8aa9f6483412ffa444 \\\n'
        '    --hash=sha256:d2650c1fb97e184d12d8ba010493ee7b322864f7d3d00d3f9bb97d9c21de4068 \\\n'
        '    --hash=sha256:d30e57c72013c2a4fe441c2fcb8e77b14e152ad48b5464858e07e2ad9fbfceff \\\n'
        '    --hash=sha256:d59c30000a16d8edc7e64152e30220bfbd724c9bbb08368c054e24c651314f0a \\\n'
        '    --hash=sha256:dbc12c9f3d185f5c737d801da555fb74b3dcfa1a50b66a1a93e09190f41fab50 \\\n'
        '    --hash=sha256:e18f12c6b0bc5a592ed23d3f7b891f68fd7f8241d69b7883769eb5d5dfb52696 \\\n'
        '    --hash=sha256:e19ebea31758fac5893a2ac360fedd00116cbb7628e650842a6691ba7ca28a21 \\\n'
        '    --hash=sha256:e30bdeaa5deed6bc27b4cc490823cd0347d7dae09119b8803ae576ea0ce52e4c \\\n'
        '    --hash=sha256:eb092099205ef62cd1782b006658db09e2fed75bffcae7cc0d44052d8aa0f484 \\\n'
        '    --hash=sha256:eee2cfda04c00a857206a4330f0c5e3e56535494e30ca445eb19ec624ae75118 \\\n'
        '    --hash=sha256:f4115102802df98b2b0db3cce5cb9b92572633a1197c77b7553e5203f284a5b3 \\\n'
        '    --hash=sha256:f590cd684941912d10becc07325a3eeb77886fe981415660d9265c4c418d0bea \\\n'
        '    --hash=sha256:f8885db0bc2bffa59d5c1b72fad7a6a92d3e80e7257f967dd81abb553a90d293 \\\n'
        '    --hash=sha256:fcb310ddb270a06114bb64bbe53c94926b943f5b7f0842194d585c65eb4edd76\n'
        '    # via -r requirements.in\n'
        "scipy==1.18.1 ; python_full_version >= '3.12' \\\n"
        '    --hash=sha256:011413b7426b75012840e35649e00fe0a2c3bae89fed433876e3a99251572efc \\\n'
        '    --hash=sha256:0ac49ea97594532dd44b7136094d35f5440fa06e6d9c6384a74c01764df388c5 \\\n'
        '    --hash=sha256:0e82073ecc7acc6436fac4b31674109c7e1d3e596789767eda01258a8c9e8123 \\\n'
        '    --hash=sha256:0fcb3c93519f27bb4f0c4b0f7802cdcaca7fcf93267b75edda2e9f4e8a55cbd7 \\\n'
        '    --hash=sha256:10ac20c69d880f77f375db44c22e3e6a644f9fefa291d4cd2fb9790a89fc99fd \\\n'
        '    --hash=sha256:11c423f1049c5755ad4409af52a9ada1cff96fe9b50795d4af3619f292901239 \\\n'
        '    --hash=sha256:179ce34a8d0fe273d8883ba59e17e052247d08973dfcb743ca52bb1cce2d60b0 \\\n'
        '    --hash=sha256:1bca3b943fc2567ea49cd02c99abde49da4d5178ec46f624bd8255cda8755beb \\\n'
        '    --hash=sha256:1d73131e358976663dd969e1fb4ed1404b815cd977eaaedc3b3a133ba2d81c35 \\\n'
        '    --hash=sha256:2a0b02f9fc46f8520330c23d45e6560db7e3a0d927232139427637f98943e11d \\\n'
        '    --hash=sha256:2d3ab0e8c69a17dd3559eab8cbb88f258e285c94d572c2719033f90f83290c89 \\\n'
        '    --hash=sha256:30f464bee641fa8e282577c7dce027308403213c6ca8270bba73285c91024bc5 \\\n'
        '    --hash=sha256:33a834464fdabc0f26a45508df31b3cc5d028e04dbf6c5ed398541418e0a12fe \\\n'
        '    --hash=sha256:3ab3523da44749156e1f68b464dc56af11ae4cbc5c739a49d05f32b982eca9f3 \\\n'
        '    --hash=sha256:3c085faa2cfa879c5141df483f836f4d691045a078224a670fa570fa01612d89 \\\n'
        '    --hash=sha256:457fd7a2a8edeb044ab6ffbc0aa03ff6cd18491356e5e0c834d76ce621b916d1 \\\n'
        '    --hash=sha256:49023963c193dacee096301452f223ee24d86ec5807f8df93c0f7221d119e305 \\\n'
        '    --hash=sha256:52c4b7422442aba924d03ad4019852b08a92e64ea187b933135687bfe2747307 \\\n'
        '    --hash=sha256:559ed65f60c1af5a03f3912605a1b5114f522c7c32fb23c3376ae8f03219fe28 \\\n'
        '    --hash=sha256:5632e3ae3d09197c446310cd5187de63e28448ce22f0f67b2b93d97503c0c230 \\\n'
        '    --hash=sha256:5e4d44984abc0020154ea81b247adeddcc3ac5527b975ff798bd1ba0adc513c2 \\\n'
        '    --hash=sha256:75b00eb8fb802090aa903f4ea1c7f5a584779f967361e68b7e98e531cc2d7174 \\\n'
        '    --hash=sha256:78a0d7c918e74a232394117160e7e3db503377572a45bcef8826e4ab8a35feba \\\n'
        '    --hash=sha256:78c0665edead396b1abb4897c41a5c1d9bf090c8a637a4c20a61678e0a264e66 \\\n'
        '    --hash=sha256:7bbf207c4453ce1ad2e00b17313852b33310b83090c2311bdaf97f93c0380d12 \\\n'
        '    --hash=sha256:7f4b8bc363b6d65ee2152bec57568e3c52639bb34c46057b09857a307ed5e21d \\\n'
        '    --hash=sha256:82f201b4c878551d48558337aab270d3c6cca5507b8737c8d8a608d234cccde0 \\\n'
        '    --hash=sha256:83de5453a7799afc9048b4616bd085cef126e36412f0ea2f6370c36a2a3a51e7 \\\n'
        '    --hash=sha256:88f0e784020649f88ea48c9f5ddfa403bf9205820667c0914740b392035afb82 \\\n'
        '    --hash=sha256:8bcf3c1ba5d6456e2effd30fcbd3459b044d683fcdac79a2e6830f0bdf7de487 \\\n'
        '    --hash=sha256:911de823097db8b63f034299d12662db93344e6ffa0b881cbb57748974b70168 \\\n'
        '    --hash=sha256:92c14f5bdbfb6216315ce33e78080474082de8b3830122ba97809bfbe65f75c0 \\\n'
        '    --hash=sha256:95298364e251be3e60249facbeeca03631d3bb7584f85879516ec55ac717b81f \\\n'
        '    --hash=sha256:9554bcc6d715ee87a633a3cc8e7703c6628b100dd29cb8a2efc4c0533c7ff729 \\\n'
        '    --hash=sha256:9f2897bf7737392ad0d5213ea7b6add72a4edf5679b3153106aeb88b6507b3b9 \\\n'
        '    --hash=sha256:a1d33a7836f7ddc1993427966a0823468ec41bcbdb1a9f9942d1d7e57f803ba3 \\\n'
        '    --hash=sha256:ac0333bdf38309aa3dcbe7e3fa7ea29e7a2c37c6ea306a757b700ded8e4596ad \\\n'
        '    --hash=sha256:bff0b729edd992766136b34e39cc76bc2fad905aa58897ee72a9cd000a6d8443 \\\n'
        '    --hash=sha256:c24acac1e18912761c4700239bbc1fd32f615af690f1584d49b35859be51324d \\\n'
        '    --hash=sha256:c35d74ce0e193ff740c2f2be2ac913ddc232fe6c1ff40b26cfecb9c670c63314 \\\n'
        '    --hash=sha256:c825cef2f49e46753726a7181a8e199804a912b29519ada542c6ebc654951899 \\\n'
        '    --hash=sha256:c9d18a33309122074ea483dd92dd444189166b8b2ec429fe9ed5ac73c7a0aa23 \\\n'
        '    --hash=sha256:cbf38d043c1aa4ab306e1ada6ab6eddacc3322a20b7af1b30bc93254b366fe09 \\\n'
        '    --hash=sha256:cd479fc04dd9401e3b4f49e76518768ef99c4f517a98c284eb091fd725719adf \\\n'
        '    --hash=sha256:ceb30a00ce7c92d459819443d29ca486d882b83fb6738bdcbb2a1cce94ac5daa \\\n'
        '    --hash=sha256:cfbf154f2ba187f2ed6cce2639efff7d105f1140573642c0161615b6d91d6a87 \\\n'
        '    --hash=sha256:d2924a03db38dc2e848bca2fe9f077dafb891480b91a00a0963a8cf86dfc31c1 \\\n'
        '    --hash=sha256:d416b16cccfd70fbf62400e84d0bb2f4e6af519a45557f1692c749b37f14b315 \\\n'
        '    --hash=sha256:d65d448389b8436493abcf629cc94ad0cf32aecaf06e1acca1de53cc795f2f12 \\\n'
        '    --hash=sha256:d84a09d0dad90ba6525d8ac1c2334b33e64bf3ccfe9e841f02feb867a22681e4 \\\n'
        '    --hash=sha256:ddef79fb382df40104a19bb7151b3b23e57c1778fcf857c71ceecd9bd264513f \\\n'
        '    --hash=sha256:e3b417bf8c2c7c16e8f58ad91db17783ec911ac16e7b50eb6eab6e809b4f5b07 \\\n'
        '    --hash=sha256:e402cf31eb68f453dbb2d36fc6d722b33f24a55d68b2ae1d92fa6305ca71c298 \\\n'
        '    --hash=sha256:e6fb6a55cc0ba97b59a1f288fb86dc6fce8bdfc0fffcbfd015e3a954bf2a2d93 \\\n'
        '    --hash=sha256:e708533e8b2ae2497d65346538a7dcc92814410b25b81432eac66de0f2af8265 \\\n'
        '    --hash=sha256:ea324d9dd34c38bfb9bec8ca4d1b407db97dbb74029f566b8e322b1b6fe56fe6 \\\n'
        '    --hash=sha256:eb0dfcf4e28a99c12c999744a2ff67c9b06200e20401c7c88186e33552a46331 \\\n'
        '    --hash=sha256:eda632a7981f69730d6281f451db9c1c370993a2c0d7ddb43e2a809a2862b83a \\\n'
        '    --hash=sha256:f29633129f9fa7e88a3f0fca835de2d030bfc9643f7799e1a0c46cee24d38fc7 \\\n'
        '    --hash=sha256:f55fa87b6c612ecd6b058f167c53231b1d14e412efe361d3d6e38b3631c73218 \\\n'
        '    --hash=sha256:fdaf5ea890a6183d0565f51a61799d67081bd5b1cf03c5f4b3fd3732108625c9\n'
        '    # via -r requirements.in\n'
        'typing-extensions==4.16.0 \\\n'
        '    --hash=sha256:481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8 \\\n'
        '    --hash=sha256:dc983d19a509c94dba722ee6abd33940f7c05a89e243c47e907eb4db6f1a43e5\n'
        '    # via ezdxf\n'
    ),
    'scripts/build.py': (
        '"""Build a project in a fresh output directory. Python 3.11+, numpy, scipy, Pillow, Node.js 20+."""\n'
        'import argparse,sys,subprocess,shutil,os,json,base64,re\n'
        'from pathlib import Path\n'
        'def main(root=Path(__file__).resolve().parents[1]):\n'
        ' ap=argparse.ArgumentParser()\n'
        " ap.add_argument('project',type=Path)\n"
        " ap.add_argument('output',type=Path)\n"
        " ap.add_argument('--quality',choices=['check','basic','draft','final'],default='draft')\n"
        " ap.add_argument('--language',default=None)\n"
        " ap.add_argument('--offline',action='store_true')\n"
        ' a=ap.parse_args()\n'
        ' p=json.loads(a.project.read_text("utf-8-sig"))\n'
        " if a.language:p['language']=a.language\n"
        ' out=a.output.resolve()\n'
        " if out.exists() and any(out.iterdir()):ap.error('Choose a fresh output folder')\n"
        " shutil.copytree(root/'assets/kit',out,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.so','*.pyc'))\n"
        ' (out / ".gitignore").write_text("*\\n", encoding="utf8")\n'
        " (out/'project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2),'utf8')\n"
        " dist=out/'dist';studio=out/'studio'\n"
        " env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','TOUR_LOD':'0','STEP':'.108' if a.quality=='final' else '.23','BASIC':str(int(a.quality=='basic'))}\n"
        ' def run(*args,**kw):\n'
        "  print('>',*args,flush=True)\n"
        '  subprocess.run(args,cwd=studio,env={**env,**kw},check=True)\n'
        ' py=sys.executable\n'
        " run(py,'model.py')\n"
        " for f in dist.glob('*.mjs'):run('node','--check',str(f))\n"
        " run('node','doorcheck.mjs');run('node','routes.mjs')\n"
        " if a.quality=='check':return\n"
        " run(py,'surfaces.py')\n"
        " if a.quality=='basic':run(py,'preview.py')\n"
        ' else:\n'
        "  run('g++','-shared','-fPIC','-O3','-ffast-math','-fopenmp','trace.cpp','-o','trace.so','-l:libembree4.so.4')\n"
        '  for night in (False,True):\n'
        "   run(py,'bake.py',*(['night'] if night else []),PANO='4096' if a.quality=='final' else '1024',RAYS=('144' if night else '192') if a.quality=='final' else '24')\n"
        " run(py,'export.py');run(py,'bounds.py');run(py,'glb.py')\n"
        " run(py,'preview.py',TOUR_LOD='1',STEP='.4')\n"
        " run('node','smoke.mjs')\n"
        ' if a.offline:\n'
        '  import mimetypes\n'
        '  files={}\n'
        '  for f in dist.iterdir():\n'
        "   if f.suffix not in ('.mjs','.html'):\n"
        "    files[f.name]='data:'+(mimetypes.guess_type(f.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(f.read_bytes()).decode()\n"
        "  js='const packed='+json.dumps(files)+';\\n'\n"
        "  for name in ['engine','flight','physics','tour']:\n"
        "   js+=re.sub('^import .*?$','',(dist/(name+'.mjs')).read_text('utf8'),flags=re.M)+'\\n'\n"
        "  if '</script' in js.lower():raise ValueError('Unexpected script delimiter')\n"
        '  html=(dist/\'index.html\').read_text(\'utf8\').replace(\'<script type="module" src="tour.mjs"></script>\',\'<script type="module">\'+js+\'</script>\')\n'
        "  (out/'tour.html').write_text(html,'utf8')\n"
        "  subprocess.run(['node','--input-type=module','--check'],input=js,text=True,check=True)\n"
        " print('Ready',dist)\n"
        "if __name__=='__main__':main()\n"
    ),
    'scripts/survey.py': (
        '"""Survey supplied sheets locally. Emit evidence for the agent to interpret before modelling."""\n'
        'from pathlib import Path\n'
        'import argparse,hashlib,json,math,collections\n'
        'def main():\n'
        ' a=argparse.ArgumentParser()\n'
        " a.add_argument('out',type=Path)\n"
        " a.add_argument('files',nargs='+',type=Path)\n"
        ' args=a.parse_args()\n'
        ' args.out.mkdir(parents=True,exist_ok=False)\n'
        ' (args.out / ".gitignore").write_text("*\\n", encoding="utf8")\n'
        ' report=[]\n'
        ' for index,path in enumerate(args.files):\n'
        "  k=path.suffix.lower();prefix='%03d'%index\n"
        "  with path.open('rb') as f:\n"
        '   digest=hashlib.sha256()\n'
        "   for block in iter(lambda:f.read(1024*1024),b''):digest.update(block)\n"
        '  record=dict(name=path.name,bytes=path.stat().st_size,sha256=digest.hexdigest())\n'
        '  report.append(record)\n'
        '  try:\n'
        "   if k=='.pdf':\n"
        '    import fitz\n'
        "    doc=fitz.open(path);record['pages']=[]\n"
        '    for i,p in enumerate(doc):\n'
        '     s=min(3,2400/max(p.rect.width,p.rect.height))\n'
        "     fn=prefix+'-%03d'%(i+1)\n"
        "     p.get_pixmap(matrix=fitz.Matrix(s,s),alpha=False).save(str(args.out/(fn+'.png')))\n"
        "     words=p.get_text('words')\n"
        "     (args.out/(fn+'.json')).write_text(json.dumps(words,ensure_ascii=False),'utf8')\n"
        "     record['pages'].append(dict(page=i+1,stem=fn,points=list(p.rect),rotation=p.rotation,pixels_per_point=s,words=len(words),paths=len(p.get_drawings()),inspect_scan=len(words)<5))\n"
        "   elif k=='.dxf':\n"
        '    import ezdxf\n'
        '    d=ezdxf.readfile(path);m=d.modelspace()\n'
        "    record.update(units_code=d.header.get('$INSUNITS',0),layers=collections.Counter(o.dxf.layer for o in m),entities=collections.Counter(o.dxftype() for o in m))\n"
        "    with (args.out/(prefix+'.jsonl')).open('w',encoding='utf8') as target:\n"
        '     for ent in m:\n'
        "      row={'type':ent.dxftype(),'attribs':ent.dxfattribs()}\n"
        "      if ent.dxftype()=='LWPOLYLINE':row['points']=list(ent.get_points('xyb'))\n"
        "      if ent.dxftype()=='DIMENSION':\n"
        "       try:row['measured']=ent.get_measurement()\n"
        '       except Exception:pass\n'
        "      target.write(json.dumps(row,default=str,ensure_ascii=False)+'\\n')\n"
        "   elif k in ('.png','.jpg','.jpeg','.webp','.tiff','.bmp'):\n"
        '    from PIL import Image\n'
        '    with Image.open(path) as im:record.update(pixels=list(im.size),orientation=im.getexif().get(274,1))\n'
        '    with Image.open(path) as im:im.verify()\n'
        "   else:record.update(manual='Review with a suitable local parser or request a neutral export.')\n"
        "  except Exception as exc:record['error']=str(exc)\n"
        " (args.out/'sources.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),'utf8')\n"
        " print('Source inventory',args.out/'sources.json')\n"
        " if any('error' in x for x in report):raise SystemExit('Some inputs need attention. Read sources.json')\n"
        "if __name__=='__main__':main()\n"
    ),
    'scripts/test.py': (
        '"""Run regressions independently of a client project."""\n'
        'from pathlib import Path\n'
        'import json,sys,subprocess,tempfile\n'
        'root=Path(__file__).resolve().parents[1]\n'
        'with tempfile.TemporaryDirectory() as d:\n'
        " for case,expect in [('valid',None),('furniture','blocked'),('width','Source dimensions disagree'),('hinge','Specify hinge'),('swing','clash')]:\n"
        "  model=json.loads((root/'assets/example.json').read_text('utf8'))\n"
        "  floor=model['levels'][0]\n"
        "  if case=='furniture':floor['items'].append(['box',2.4,.26,0,.5,.25,1,'998877',1,True])\n"
        "  if case=='swing':floor['items'].append(['box',2.18,.92,0,.1,.1,1,'998877',1,True])\n"
        "  if case=='width':floor['rooms'][0]['size'][0]+=0.25\n"
        "  if case=='hinge':floor['walls'][0][4][0][3]=0\n"
        "  fn=Path(d)/'model.json'\n"
        "  fn.write_text(json.dumps(model),'utf8')\n"
        "  res=subprocess.run([sys.executable,root/'scripts/build.py',fn,Path(d)/case,'--quality','check'],capture_output=True,text=True)\n"
        '  if (expect is None and res.returncode!=0) or (expect and (res.returncode==0 or expect not in res.stdout+res.stderr)):\n'
        "   raise RuntimeError(case+' gave unexpected result\\n'+res.stdout+res.stderr)\n"
        "  print('Pass',case,flush=True)\n"
    ),
}
if __name__=='__main__':
    main()
