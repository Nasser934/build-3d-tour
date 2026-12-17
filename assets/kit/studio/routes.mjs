import {layout} from '../dist/physics.mjs'
import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const p=JSON.parse(readFileSync('../dist/plan.json')), {move,clear,inside}=layout(p)
const [l,b,r,t]=p.box
const starts=p.stops.map(([name,f,x,y])=>{
 assert(clear(x,y,f)&&inside(x,y,f),'Camera on a solid or off slab '+JSON.stringify(name))
 return {x,y,f,z:p.levels[f].z,flight:-1}
})
const key=a=>[Math.round((a.x-starts[0].x)*10),Math.round((a.y-starts[0].y)*10),a.f,a.flight].join('/')
function explore(start){
 const q=[start],seen=new Map([[key(start),null]])
 for(const a of q){
  for(const [dx,dy] of [[.1,0],[-.1,0],[0,.1],[0,-.1]]){
   const dest={...a,x:a.x+dx,y:a.y+dy}
   if(seen.has(key(dest)))continue
   const z={...a};move(z,dx,dy)
   if(Math.abs(z.x-dest.x)+Math.abs(z.y-dest.y)>.00001||seen.has(key(z)))continue
   seen.set(key(z),a);q.push(z)
  }
 }
 return {seen,q}
}
const {seen,q}=explore(starts[0])
for(let i=0;i<starts.length;i++){
 const end=starts[i]
 const at=q.find(a=>a.f===end.f&&a.flight<0&&Math.hypot(a.x-end.x,a.y-end.y)<.105)
 assert(at,'Unreachable camera '+p.keys[i])
 const actor={...at}
 function go(u){move(actor,u.x-actor.x,u.y-actor.y);assert(Math.hypot(actor.x-u.x,actor.y-u.y)<.0001&&actor.f===u.f,'Blocked return path '+p.keys[i])}
 go(end);go(at)
 let node=at
 while(node=seen.get(key(node)))go(node)
}
for(const [i,s] of p.stairs.entries()){
 const [x,y,u,v]=s.axis,d=Math.hypot(u-x,v-y),a=(u-x)/d,b=(v-y)/d
 const actor={x:x-a*.25,y:y-b*.25,f:s.level,z:p.levels[s.level].z,flight:-1}
 move(actor,a*(d+.5),b*(d+.5));assert.equal(actor.f,s.level+1);assert.equal(actor.flight,-1)
 move(actor,-a*(d+.5),-b*(d+.5));assert.equal(actor.f,s.level);assert.equal(actor.flight,-1)
}
console.log('Round trips',starts.length,'stairs',p.stairs.length,'reachable cells',seen.size)
