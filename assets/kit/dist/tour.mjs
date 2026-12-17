import {layout} from './physics.mjs'
import {createFlightCanvas} from './flight.mjs'
import {createEngine,panorama} from './engine.mjs'
const $=id=>document.getElementById(id),asset=k=>typeof packed==='undefined'?'./'+k:packed[k]
const P=window.plan=await (await fetch(asset('plan.json'))).json(),{levels,stops,box,top:roof}=P,physics=layout(P)
const words={
 en:{label:'English',language:'Language',light:'Night',day:'Day',fly:'Fly',top:'Top',orbit:'Orbit',home:'Center',help:'Help',walk:'Walk',still:'360°',up:'Rise',down:'Lower',map:'Map',prev:'Back',next:'Next',start:'First',play:'Auto',stop:'Pause',last:'Tour complete',doors:'Door swings',mapTitle:'Floor plans',done:'Done',close:'Close',full:'Full screen',how:'Controls',instructions:'Drag to look. Move with the stick, WASD or arrows. Shift speeds up. In flight use E and Q for altitude, T for top view. R resets the camera. M opens maps. H hides or restores controls. Measurements are approximate.',invert:'Invert drag',quality:'High quality',zoomLabel:'Field of view',hide:'Hide controls',show:'Show controls',error:'Could not load this view. Choose another station.',basic:'Lightweight view',stairs:'Stairs',m:'m'},
 ar:{label:'العربية',language:'اللغة',light:'المساء',day:'النهار',fly:'تحليق',top:'من فوق',orbit:'دوران',home:'توسيط',help:'التحكم',walk:'المشي',still:'بانوراما',up:'ارتفاع',down:'نزول',map:'الخريطة',prev:'السابق',next:'التالي',start:'البداية',play:'تلقائي',stop:'إيقاف',last:'اكتملت الجولة',doors:'فتحات الأبواب',mapTitle:'المخططات',done:'تم',close:'إغلاق',full:'ملء الشاشة',how:'التحكم',instructions:'اسحب للنظر. استخدم العصا أو WASD أو الأسهم للحركة وShift للتسريع. في التحليق استخدم E للارتفاع وQ للنزول وT للنظر من فوق. اضغط R للتوسيط وM للخريطة وH لإخفاء الأزرار أو إظهارها. القياسات تقريبية.',invert:'عكس السحب',quality:'جودة عالية',zoomLabel:'مجال الرؤية',hide:'إخفاء الواجهة',show:'إظهار الواجهة',error:'تعذر تحميل المشهد. اختر محطة أخرى.',basic:'عرض خفيف',stairs:'الدرج',m:'م'},...P.languages}
const url=new URLSearchParams(location.search),langs=Object.keys(words)
let locale=[url.get('lang'),P.language,navigator.language.split('-')[0],'en'].find(x=>langs.includes(x))
for(const k of langs)$('lang').add(new Option(words[k].label,k))
const tr=k=>words[locale][k]??words.en[k],name=a=>typeof a==='string'?a:a[locale]||a.en||Object.values(a)[0]
const cap=(n,a,b)=>Math.max(a,Math.min(n,b)),place=(el,text)=>$(el).textContent=text
const [L,B,R,T]=box,cx=(L+R)/2,cy=(B+T)/2,span=Math.hypot(R-L,T-B),rad=Math.max(6,span*.82)
const ctx=$('gpu').getContext('webgl2',{antialias:true,alpha:false}),paint=panorama($('pano'))
let render=null,cpu=null,im,at=0,p={},yaw=0,pitch=0,mode='',night=url.get('light')==='night',invert=false,high=true,orbit=false,angle=0,auto=false,timer,token=0,dirty=true,busy=false,doors=false,detail=false
const keys=new Set(),surface=$('stage'),pad=$('pad'),zoom=$('zoom')
let drag=null,stick=null,dx=0,dy=0,lift=0
const pressed=(id,b)=>$(id).setAttribute('aria-pressed',String(b))
function field(n){zoom.value=cap(n,45,110);place('deg',zoom.value+'°');dirty=true}
zoom.oninput=()=>field(+zoom.value)
function labels(){
 document.documentElement.lang=locale;document.documentElement.dir=words[locale].dir||(/^(ar|he|fa|ur)(-|$)/.test(locale)?'rtl':'ltr')
 $('lang').setAttribute('aria-label',tr('language'));$('lang').value=locale;document.title=name(P.title);place('brand',document.title)
 for(const id of 'fly top orbit home help walk still up down map prev doors mapTitle done close full how instructions invert quality zoomLabel hide show'.split(' '))place(id,tr(id))
 place('light',tr(night?'day':'light'));place('play',tr(auto?'stop':'play'));place('next',tr(at===stops.length-1?'start':'next'))
 $('prev').disabled=at===0;$('still').hidden=!P.baked;$('height').hidden=mode!=='fly';pad.hidden=mode==='still'
 for(const id of ['fly','walk','still'])pressed(id,mode===id)
 for(const [id,b] of Object.entries({orbit,doors,quality:high,invert}))pressed(id,b)
 info()
}
function info(){
 if(!mode)return
 const air=mode==='fly',lev=levels[p.f],r=lev.rooms.find(({rect:[x,y,u,v]})=>p.x>=x&&p.x<=u&&p.y>=y&&p.y<=v)
 place('room',air?name(P.title):p.flight>=0?tr('stairs'):mode==='walk'&&r?name(r.name):name(stops[at][0]))
 place('level',air?tr('fly'):(name(lev.name)+' · '+(at+1)+' / '+stops.length))
 place('alt',p.eye.toFixed(1)+' '+tr('m'))
 place('size',air?(cpu?tr('basic'):''):p.flight>=0?'':r?r.dims.join(' × ')+' '+tr('m')+' · '+(r.dims[0]*r.dims[1]).toFixed(2)+' '+tr('m')+'²':'')
}
function reset(){
 if(mode==='fly'){angle=-2.55;orbit=false;spin(0);field(innerWidth<innerHeight?98:66)}
 else{
  let [,f,x,y,a,b,eye]=stops[at];p={f,x,y,z:levels[f].z,eye,flight:-1}
  yaw=a;pitch=b;field(innerWidth<innerHeight?102:74)
 }
 labels()
}
function spin(dt){
 angle+=dt*.24;p.x=cx+rad*Math.sin(angle);p.y=cy+rad*Math.cos(angle)
 yaw=angle+Math.PI;pitch=Math.atan2(roof*.4-p.eye,rad);dirty=true
}
function idle(){clearTimeout(timer);auto=false;orbit=false;labels()}
function schedule(){clearTimeout(timer);if(auto)timer=setTimeout(()=>{if(at+1===stops.length){idle();place('level',tr('last'))}else openView(at+1,P.baked?'still':'walk')},6500)}
async function openView(i,want,keep=false,dark=night){
 const seq=++token;busy=true;clearTimeout(timer);release()
 $('notice').hidden=false;place('notice','…')
 try{
  const pic=new Image();pic.src=asset(P.baked?(dark?'n':'p')+i+'.jpg':'sky'+Number(dark)+'.jpg');await pic.decode()
  if(seq!==token)return
  if(want!=='still'&&!render&&!cpu){
   if(ctx&&window.DecompressionStream)try{render=await createEngine(ctx,asset)}catch(e){console.warn(e)}
   if(!render)cpu=await createFlightCanvas($('soft'),asset)
  }
  if(seq!==token)return
  at=i;night=dark;im=pic;mode=want
  for(const id of ['pano','gpu','soft'])$(id).hidden=id!==(mode==='still'?'pano':render?'gpu':'soft')
  if(!keep){orbit=false;if(mode==='fly')p={f:0,flight:-1,eye:roof+rad*.55};reset()}
  labels();dirty=true;draw(false);$('notice').hidden=true;schedule()
 }catch(e){if(seq===token){idle();place('notice',tr('error'));console.warn(e)}}finally{if(seq===token)busy=false}
}
function jump(i,want=mode==='fly'?(P.baked?'still':'walk'):mode){if(!busy){idle();openView(i,want)}}
async function airborne(){
 if(busy)return false
 if(mode!=='fly'){idle();await openView(at,'fly')}
 return mode==='fly'
}
$('fly').onclick=()=>jump(at,'fly')
$('top').onclick=async()=>{
 if(!await airborne())return
 idle();const aspect=innerWidth/innerHeight
 const long=Math.max(R-L,T-B),short=Math.min(R-L,T-B)
 yaw=((T-B>R-L)===(aspect>1))?Math.PI/2:0;pitch=-Math.PI/2
 Object.assign(p,{x:cx,y:cy,eye:roof+Math.max(aspect>1?short:long,(aspect>1?long:short)/aspect)*1.14})
 field(64);info()
}
$('orbit').onclick=async()=>{if(await airborne()){orbit=!orbit;labels();dirty=true}}
$('walk').onclick=()=>jump(at,'walk');$('still').onclick=()=>jump(at,'still')
$('home').onclick=()=>{if(mode){idle();reset()}}
$('next').onclick=()=>jump((at+1)%stops.length);$('prev').onclick=()=>jump(Math.max(0,at-1))
$('play').onclick=()=>{if(busy)return;if(auto)return idle();orbit=false;auto=true;openView(at===stops.length-1?0:at,P.baked?'still':'walk')}
$('light').onclick=()=>{if(!busy)openView(at,mode,true,!night)}
$('lang').onchange=e=>{locale=e.target.value;labels();e.target.blur()}
$('quality').onclick=()=>{high=!high;dirty=true;labels()};$('invert').onclick=()=>{invert=!invert;labels()}
$('full').hidden=!document.fullscreenEnabled
$('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
$('hide').onclick=$('show').onclick=()=>{$('guide').close();$('ui').hidden=!$('ui').hidden;$('show').hidden=!$('ui').hidden}
function modal(id){idle();release();$(id).showModal()}
$('help').onclick=()=>modal('guide');$('done').onclick=()=>$('guide').close()
$('map').onclick=()=>{if(mode){modal('drawer');map(p.f)}};$('close').onclick=()=>$('drawer').close()
function map(f){
 const add=(parent,label,fn,active=false)=>{const b=document.createElement('button');b.textContent=label;b.onclick=fn;b.setAttribute('aria-pressed',active);$(parent).append(b);return b}
 for(const id of ['floor','list','plan'])$(id).replaceChildren()
 levels.forEach((l,i)=>add('floor',name(l.name),()=>map(i),i===f))
 const svg=$('plan'),unit=span/50
 svg.setAttribute('viewBox',[L-unit,-T-unit,R-L+2*unit,T-B+2*unit].join(' '))
 const el=(tag,a,parent=svg)=>{const node=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const k in a)node.setAttribute(k,a[k]);parent.append(node);return node}
 const line=([x,y],[u,v],color,width)=>el('line',{x1:x,y1:-y,x2:u,y2:-v,stroke:color,'stroke-width':width})
 for(const [x,y,u,v] of levels[f].slabs)el('rect',{x,y:-v,width:u-x,height:v-y,fill:'#e2d2ba'})
 for(const [x,y,u,v,cuts=[],side=0,w=.15] of levels[f].walls){
  const vert=x===u,pt=(a,b=0)=>vert?[x+b,a]:[a,y+b]
  line([x,y],[u,v],'#344b43',w)
  for(const [a,width,k,hinge,sign] of cuts){
   line(pt(a-width/2),pt(a+width/2),k==='window'?'#78bacc':k==='slide'?'#3383c7':'#f6efd8',w+.025)
   if(doors&&k==='door'){
    const h=a+hinge*(width/2-.086),r=width-.136,A=pt(h),B=pt(h,sign*r)
    line(A,B,'#ae4617',.065)
    const arc=[]
    for(let i=0;i<=24;i++){const t=i*Math.PI/48,[X,Y]=pt(h-hinge*r*Math.cos(t),sign*r*Math.sin(t));arc.push([X,-Y].join(','))}
    el('polyline',{points:arc.join(' '),fill:'none',stroke:'#ae4617','stroke-width':.035})
   }
  }
 }
 for(const {axis:[x,y,u,v],level,width} of P.stairs)if(level===f||level+1===f)line([x,y],[u,v],'#ad9576',width)
 stops.forEach(([text,floor,x,y],i)=>{
  if(floor!==f)return
  const choose=()=>{$('drawer').close();jump(i)}
  const b=add('list',(i+1)+' · '+name(text),choose,i===at)
  const r=levels[f].rooms.find(({rect:[a,b,c,d]})=>x>a&&x<c&&y>b&&y<d)
  if(r){const size=document.createElement('bdi');size.dir='ltr';size.textContent=r.dims.join(' × ')+' '+tr('m');b.append(size)}
  if(doors)return
  const g=el('g',{transform:'translate('+x+' '+(-y)+')'});g.onclick=choose
  el('circle',{r:unit,fill:i===at?'#a85129':'#19443e',stroke:'white','stroke-width':.025},g)
  el('text',{fill:'white','font-size':unit,'text-anchor':'middle',y:unit*.34},g).textContent=i+1
 })
 $('doors').onclick=()=>{doors=!doors;pressed('doors',doors);map(f)}
}
function turn(x,y){if(auto||orbit)idle();yaw+=x;pitch=cap(pitch+y,-Math.PI/2,mode==='fly'?-.04:1.49);dirty=true}
surface.onpointerdown=e=>{if(!mode||busy)return;idle();drag=[e.pointerId,e.clientX,e.clientY];surface.setPointerCapture(e.pointerId)}
surface.onpointermove=e=>{if(drag&&drag[0]===e.pointerId){let k=(invert?-1:1)*1.57/Math.min(innerWidth,innerHeight);turn((e.clientX-drag[1])*k,(drag[2]-e.clientY)*k);drag[1]=e.clientX;drag[2]=e.clientY}}
surface.onlostpointercapture=()=>{drag=null;dirty=true}
surface.onwheel=e=>{e.preventDefault();field(+zoom.value+Math.sign(e.deltaY)*3)}
function joy(e){
 if(stick!==e.pointerId)return
 const rect=pad.getBoundingClientRect(),u=e.clientX-rect.left-rect.width/2,v=e.clientY-rect.top-rect.height/2,k=Math.max(32,Math.hypot(u,v))
 dx=u/k;dy=-v/k;pad.firstChild.style.transform='translate('+dx*23+'px,'+(-dy*23)+'px)'
}
pad.onpointerdown=e=>{idle();stick=e.pointerId;pad.setPointerCapture(stick);joy(e)}
pad.onpointermove=joy
pad.onlostpointercapture=()=>{stick=null;dx=dy=0;pad.firstChild.style.transform='';dirty=true}
for(const [id,v] of [['up',1],['down',-1]]){
 $(id).onpointerdown=e=>{$(id).setPointerCapture(e.pointerId);lift=v;p.eye=cap(p.eye+v*.35,roof+1,roof+span*4);dirty=true}
 $(id).onlostpointercapture=()=>{lift=0;dirty=true}
}
function release(){keys.clear();drag=null;lift=0;pad.onlostpointercapture()}
window.onblur=release;document.onvisibilitychange=release
window.onkeydown=e=>{
 if(!mode||busy||e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]')||e.target.tagName==='SELECT')return
 if(e.code.startsWith('Arrow'))e.preventDefault()
 if(e.repeat)return
 const action={KeyR:'home',KeyT:'top',KeyM:'map',KeyH:'hide',KeyN:'light',KeyP:mode==='walk'&&P.baked?'still':'walk',KeyF:'full'}[e.code]
 if(action){$(action).click();return}
 if(/^Key[WASD]$/.test(e.code)&&mode==='still')jump(at,'walk')
 keys.add(e.code)
}
window.onkeyup=e=>{keys.delete(e.code);dirty=true}
window.onresize=()=>{dirty=true}
function tick(dt){
 const key=(a,b)=>+(keys.has(a)||keys.has(b))
 let x=dx+key('KeyD','ArrowRight')-key('KeyA','ArrowLeft'),y=dy+key('KeyW','ArrowUp')-key('KeyS','ArrowDown')
 let h=lift+key('KeyE','PageUp')-key('KeyQ','PageDown')
 try{const c=Array.from(navigator.getGamepads?.()||[]).find(c=>c&&c.mapping==='standard')
 if(c){const [u,v,l,r]=c.axes.map(a=>Math.abs(a)>.17?a:0);x+=u;y-=v;if(l||r)turn(l*dt*2,-r*dt*1.5)}}catch{}
 if((x||y||(h&&mode==='fly'))&&(orbit||auto))idle()
 if(mode==='fly'&&h){p.eye=cap(p.eye+h*dt*5,roof+1,roof+span*4);dirty=true}
 if(orbit)spin(dt)
 if(auto){yaw+=dt*.054;dirty=true}
 if(x||y){
  if(mode==='still')turn(x*dt*1.75,y*dt)
  else{
   let s=dt*(mode==='fly'?6:1.8)*(key('ShiftLeft','ShiftRight')?2:1)/Math.max(1,Math.hypot(x,y))
   const u=(x*Math.cos(yaw)+y*Math.sin(yaw))*s,v=(y*Math.cos(yaw)-x*Math.sin(yaw))*s
   if(mode==='fly'){p.x=cap(p.x+u,L-rad,R+rad);p.y=cap(p.y+v,B-rad,T+rad)}
   else{
    physics.move(p,u,v);p.eye=p.z+1.59
    const current=levels[p.f].rooms.find(({rect:[a,b,c,d]})=>p.x>=a&&p.x<=c&&p.y>=b&&p.y<=d)
    let best=Infinity
    stops.forEach(([,f,a,b],i)=>{if(f!==p.f)return
     const r=current?.rect,d=Math.hypot(p.x-a,p.y-b)+(r&&(a<r[0]||b<r[1]||a>r[2]||b>r[3])?span:0)
     if(d<best){best=d;at=i}
    })
    $('prev').disabled=at===0;place('next',tr(at===stops.length-1?'start':'next'))
   }
   dirty=true
  }
 }
 return !!(orbit||auto||x||y||drag||h)
}
function draw(moving){
 const fov=+zoom.value*Math.PI/180
 if(mode==='still')paint(im,yaw,pitch,fov,moving,high)
 else{
  const budget=render?(moving?2400000:6000000):(moving?270000:1200000)
  const s=Math.min(devicePixelRatio,Math.sqrt(budget*(high?1:.56)/(innerWidth*innerHeight)))
  const w=Math.max(1,Math.floor(s*innerWidth)),h=Math.max(1,Math.floor(s*innerHeight))
  if(render){const g=$('gpu');if(g.width!==w||g.height!==h){g.width=w;g.height=h}render(p,yaw,pitch,fov,im,night)}
  else cpu(p,yaw,pitch,fov,night,w,h)
 }
 info();detail=moving;dirty=false
}
let then=0
function loop(ms){
 requestAnimationFrame(loop);const dt=cap((ms-then)/1000,0,.09);then=ms
 if(!mode||busy||document.hidden)return
 const moving=!document.querySelector('dialog[open]')&&tick(dt)
 if(dirty||detail&&!moving)draw(moving)
}
$('gpu').onwebglcontextlost=e=>{e.preventDefault();render=null;if(P.baked)jump(at,'still');else {place('notice',tr('error'));$('notice').hidden=false}}
labels();const first=Math.max(0,P.keys.indexOf(url.get('view')))
openView(first,url.get('view')==='air'?'fly':P.baked?'still':'walk');requestAnimationFrame(loop)
