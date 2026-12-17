import {readFileSync,existsSync} from 'node:fs'
import assert from 'node:assert/strict'
import {createFlightCanvas} from '../dist/flight.mjs'
const data=k=>readFileSync('../dist/'+k)
const p=JSON.parse(data('plan.json'))
if(p.baked)for(let i=0;i<p.stops.length;i++)for(let t of ['p','n'])assert(data(t+i+'.jpg').length>1000)
assert.equal(readFileSync('../scene.glb').toString('ascii',0,4),'glTF')
globalThis.fetch=async path=>new Response(data(path))
let pixels
const cv={getContext:()=>({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),putImageData:frame=>pixels=frame.data})}
const cpu=await createFlightCanvas(cv,x=>x)
for(const [,f,x,y,a,b,eye] of p.stops){
 cpu({x,y,eye},a,b,1.3,false,380,230)
 assert(new Set(new Uint32Array(pixels.buffer)).size>15,'Check blank camera')
}
console.log('Mesh and station checks passed')
