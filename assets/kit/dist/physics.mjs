export function layout(plan){
 const solids=plan.levels.map((_,f)=>plan.blocks.filter(q=>q[0]===f).map(([,x,y,w,d,a])=>[x,y,w/2,d/2,Math.cos(a),Math.sin(a)]))
 const ramps=plan.stairs.map(({axis:[x,y,u,v],width,level:f})=>{
  const len=Math.hypot(u-x,v-y),a=(u-x)/len,b=(v-y)/len
  return {f,len,width,at:(X,Y)=>[(X-x)*a+(Y-y)*b,(Y-y)*a-(X-x)*b],z:t=>plan.levels[f].z+(plan.levels[f+1].z-plan.levels[f].z)*t/len}
 })
 function clear(x,y,f,r=.215){
  if(!solids[f])return false
  for(const [u,v,w,h,c,s] of solids[f]){
   const a=Math.max(0,Math.abs((x-u)*c+(y-v)*s)-w),b=Math.max(0,Math.abs((y-v)*c-(x-u)*s)-h)
   if(a*a+b*b<r*r)return false
  }
  return true
 }
 const inside=(x,y,f)=>plan.levels[f].slabs.some(([a,b,c,d])=>x>=a-1e-6&&x<=c+1e-6&&y>=b-1e-6&&y<=d+1e-6)
 function advance(p,x,y){
  let f=p.f
  for(let i=0;i<ramps.length;i++){
   const r=ramps[i]
   if(p.flight>=0&&p.flight!==i||p.flight<0&&r.f!==f&&r.f+1!==f)continue
   const [t,v]=r.at(x,y)
   if(t>0&&t<r.len){
    if(Math.abs(v)>r.width/2-.21){
     if(p.flight===i||Math.abs(v)<r.width/2+.18)return false
     continue
    }
    if(p.flight!==i&&((f===r.f?t:r.len-t)>.052))return false
    const z=r.z(t)
    if(Math.abs(z-p.z)>.15||!clear(x,y,r.f))return false
    Object.assign(p,{x,y,z,f:r.f+Number(t>r.len/2),flight:i});return true
   }
   if(p.flight===i){f=t<=0?r.f:r.f+1;break}
  }
  if(!inside(x,y,f)||!clear(x,y,f))return false
  Object.assign(p,{x,y,f,z:plan.levels[f].z,flight:-1});return true
 }
 function move(p,x,y){
  const n=Math.ceil(Math.hypot(x,y)/.04)
  for(let i=0;i<n;i++){
   if(x)advance(p,p.x+x/n,p.y)
   if(y)advance(p,p.x,p.y+y/n)
  }
 }
 return {clear,inside,advance,move}
}
