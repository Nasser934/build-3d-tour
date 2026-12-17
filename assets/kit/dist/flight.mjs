const limit=(v,a,b)=>Math.min(b,Math.max(a,v))
// Canvas renderer for devices without a WebGL 2 context. Vertices carry day and night radiance.
export async function createFlightCanvas(canvas,asset){
 const res=await fetch(asset('flight.bin'))
 if(!res.ok)throw Error('Aerial mesh unavailable')
 const buf=await res.arrayBuffer(),[n,tris]=new Uint32Array(buf,0,2)
 if(buf.byteLength!==8+n*12+12*tris)throw Error('Invalid aerial mesh')
 const v=new Int16Array(buf,8,n*6),colors=new Uint8Array(buf,8,n*12),faces=new Uint32Array(buf,8+n*12)
 const x=new Float32Array(n),y=new Float32Array(n),z=new Float32Array(n)
 const ctx=canvas.getContext('2d',{alpha:false})
 let frame,depth,rgba
 return function drawAir(p,yaw,pitch,fov,night,W,H){
  if(!frame||canvas.width!==W||canvas.height!==H){
   canvas.width=W;canvas.height=H;frame=ctx.createImageData(W,H)
   depth=new Float32Array(W*H);rgba=new Uint32Array(frame.data.buffer)
  }
  depth.fill(0)
  const cs=Math.cos(yaw),sn=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),k=H/2/Math.tan(fov*.5)
  for(let row=0;row<H;row++){
   const h=Math.sqrt(limit(sp+cp*(H/2-row)/k,0,1))
   const r=night?116-99*h:241-145*h,g=night?79-43*h:236-79*h,b=night?104-37*h:222+9*h
   rgba.fill(0xff000000|((b|0)<<16)|((g|0)<<8)|(r|0),row*W,(row+1)*W)
  }
  for(let i=0,j=0;i<n;i++,j+=6){
   const a=v[j]/384-p.x,b=v[j+1]/384+8-p.y,h=v[j+2]/384+3-p.eye,f=sn*a+cs*b
   const w=f*cp+h*sp
   if(w<=.035){z[i]=0;continue}
   z[i]=1/w
   x[i]=W*.5+(a*cs-b*sn)*k/w
   y[i]=H*.5-(h*cp-f*sp)*k/w
  }
  const offset=night?9:6
  for(let i=0;i<faces.length;i+=3){
   const a=faces[i],b=faces[i+1],c=faces[i+2]
   if(!(z[a]&&z[b]&&z[c]))continue
   const ax=x[a],ay=y[a],bx=x[b],by=y[b],cx=x[c],cy=y[c]
   const ux=bx-ax,uy=by-ay,vx=cx-ax,vy=cy-ay,det=ux*vy-uy*vx
   if(det>=-.0001)continue
   const x0=Math.max(0,Math.ceil(Math.min(ax,bx,cx))),x1=Math.min(W-1,Math.floor(Math.max(ax,bx,cx)))
   const y0=Math.max(0,Math.ceil(Math.min(ay,by,cy))),y1=Math.min(H-1,Math.floor(Math.max(ay,by,cy)))
   if(x0>x1||y0>y1)continue
   const d=1/det,ds=vy*d,dt=-uy*d,za=z[a],zb=z[b]-za,zc=z[c]-za
   const A=a*12+offset,B=b*12+offset,C=c*12+offset
   const r=colors[A],g=colors[A+1],l=colors[A+2]
   for(let j=y0;j<=y1;j++){
    let s=((x0-ax)*vy-(j-ay)*vx)*d,t=(ux*(j-ay)-uy*(x0-ax))*d,px=j*W+x0
    for(let h=x0;h<=x1;h++,s+=ds,t+=dt,px++){
     if(s<-.0001||t<-.0001||s+t>1.0001)continue
     const q=za+s*zb+t*zc
     if(depth[px]>=q)continue
     depth[px]=q
     const red=r+s*(colors[B]-r)+t*(colors[C]-r)
     const green=g+s*(colors[B+1]-g)+t*(colors[C+1]-g)
     const blue=l+s*(colors[B+2]-l)+t*(colors[C+2]-l)
     rgba[px]=0xff000000|((blue|0)<<16)|((green|0)<<8)|(red|0)
    }
   }
  }
  ctx.putImageData(frame,0,0)
 }
}
