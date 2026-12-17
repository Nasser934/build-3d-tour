import {readFileSync} from 'node:fs'
import {strict as assert} from 'node:assert'
import {layout} from '../dist/physics.mjs'
const p=JSON.parse(readFileSync('../dist/plan.json')), {move,clear,inside}=layout(p)
let checked=0,hinged=0
const {abs,cos,sin,PI,hypot}=Math
for(const [f,vertical,wall,mid,w,kind,pass,pivot,dir] of p.entries){
 const pt=(d,a=pass)=>vertical?[wall+d,a]:[a,wall+d]
 const id=[f,vertical?'X':'Y',wall,mid].join(' ')
 for(const side of [-1,1]){
  let [x,y]=pt(side*.342),[tx,ty]=pt(-side*.342)
  assert(clear(x,y,f)&&inside(x,y,f),id+' approach '+side)
  const actor={x,y,f,z:p.levels[f].z,flight:-1}
  move(actor,tx-x,ty-y)
  assert(hypot(actor.x-tx,actor.y-ty)<1e-6,id+' blocked')
 }
 checked++
 if(!dir)continue
 hinged++
 const a=Math.sign(mid-pivot),length=w-.136
 const [hx,hy]=pt(.104*dir,pivot)
 // Sweep the complete leaf through 0..90 degrees against every solid on its storey.
 let own=false
 for(const [floor,x,y,width,depth,angle] of p.blocks){
  if(f!==floor)continue
  const [fx,fy]=pt((.104+length/2)*dir,pivot)
  if(hypot(fx-x,fy-y)<1e-6&&width===.048){own=true;continue}
  if(hypot(x-hx,y-hy)>hypot(width,depth)*.5+length+.05)continue
  const c=cos(angle),s=sin(angle)
  for(let i=0;i<=90;i++){
   const t=i*PI/180,u=cos(t)*a,v=sin(t)*dir
   const l=vertical?v:u,m=vertical?u:v
   const dx=hx+l*length/2-x,dy=hy+m*length/2-y
   const ca=abs(l*c+m*s),sa=abs(l*s-m*c)
   if(abs(dx*c+dy*s)>=width/2+ca*length/2+.024*sa-.00001||
      abs(dy*c-dx*s)>=depth/2+sa*length/2+.024*ca-.00001||
      abs(dx*l+dy*m)>=length/2+ca*width/2+sa*depth/2-.00001||
      abs(dy*l-dx*m)>=.024+sa*width/2+ca*depth/2-.00001) continue
   console.log("clash",id,i,x,y,width,depth);process.exitCode=1;break
  }
 }
 assert(own)
}
assert.equal(checked,p.entries.length)
console.log({checked,hinged,crossings:checked*2})
