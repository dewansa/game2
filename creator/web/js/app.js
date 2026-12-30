// The view: camera, touch and mouse input, and the frame loop. Tools live in tools.js, menus in panels.js.
import * as S from './store.js'; import * as Art from './art.js'; import * as G from './ground.js'; import * as R from './roads.js'; import * as W from './draw.js'; import * as T from './traffic.js'; import * as Sync from './sync.js';
import {TOOLS,overlay} from './tools.js'; import * as P from './panels.js';
import {A} from './state.js';
const cv=document.getElementById('cv'),ctx=cv.getContext('2d'),$=id=>document.getElementById(id);
let need=true,time=0,lastT=0; export const redraw=()=>need=true;
export const toW=(x,y)=>[A.cam.x+(x-A.w/2)/A.cam.z,A.cam.y+(y-A.h/2)/A.cam.z], toS=(x,y)=>[(x-A.cam.x)*A.cam.z+A.w/2,(y-A.cam.y)*A.cam.z+A.h/2];
export const inRoom=()=>A.sp!=='w';
const lim=()=>inRoom()?[6,260]:[.05,130];
export function zoomAt(x,y,k){ const [a,b]=toW(x,y),[lo,hi]=lim(); A.cam.z=Math.max(lo,Math.min(hi,A.cam.z*k)); A.cam.x=a-(x-A.w/2)/A.cam.z; A.cam.y=b-(y-A.h/2)/A.cam.z; keep(); redraw() }
function keep(){ if(inRoom()) return; A.cam.x=Math.max(0,Math.min(S.SIZE,A.cam.x)); A.cam.y=Math.max(0,Math.min(S.SIZE,A.cam.y)) }
export function fitBox(b,pad=1.25){ const pan=$('panel').getBoundingClientRect(),low=A.w<900&&A.h>500&&pan.height?pan.height+60:60; const w=Math.max(b[2]-b[0],2)*pad,h=Math.max(b[3]-b[1],2)*pad,[lo,hi]=lim(),H=A.h-low-70; A.cam.z=Math.max(lo,Math.min(hi,Math.min((A.w>=900?A.w-470:A.w)/w,H/h))); A.cam.x=(b[0]+b[2])/2+(A.w>=900?129/A.cam.z:0); A.cam.y=(b[1]+b[3])/2+(low-70)/2/A.cam.z; redraw() }
export function fitAll(){ if(inRoom()){fitBox(W.bbox(S.D.rooms.get(A.sp).out),1.2);return} let a=S.N,b=S.N,c=0,d=0; for(let y=0;y<S.N;y+=8)for(let x=0;x<S.N;x+=8) if(S.ground[y*S.N+x]>2){a=Math.min(a,x);b=Math.min(b,y);c=Math.max(c,x);d=Math.max(d,y)} fitBox(c>a?[a*2,b*2,c*2,d*2]:[800,800,3296,3296],1.12) }
export function goto(x,y,z){ A.cam.x=x;A.cam.y=y;A.cam.z=Math.max(z||A.cam.z,lim()[0]); if(A.w<900) A.cam.y+=A.h*.16/A.cam.z; redraw() }
export function setSpace(sp){ A.cams[A.sp]={...A.cam}; T.stop(); A.sp=sp; A.sel=[]; const c=A.cams[sp]; if(c) Object.assign(A.cam,c); setTool('select'); if(!c) fitAll(); P.top(); redraw() }
export function setTool(t){ TOOLS[A.tool]?.leave?.(); A.tool=t; if(t!=='select') A.sel=[]; TOOLS[t].enter?.(); P.dock(); P.panel(true); redraw() }
export function select(s){ A.sel=s; if(A.tool!=='select'){TOOLS[A.tool]?.leave?.();A.tool='select';P.dock()} P.panel(true); redraw() }
export const tool=()=>TOOLS[A.tool];
export const hint=t=>{const h=$('hint'); if(h.textContent!==(t||'')) h.textContent=t||''};
export const pad=()=>(A.touch?16:6)/A.cam.z;
// ---- input: one finger uses the tool, two fingers move and zoom
const pts=new Map(); let g=null,space=false;
const xy=e=>[e.clientX,e.clientY];
cv.addEventListener('pointerdown',e=>{ if(document.activeElement&&document.activeElement!==cv) document.activeElement.blur(); cv.focus({preventScroll:true}); try{cv.setPointerCapture(e.pointerId)}catch{} pts.set(e.pointerId,xy(e)); A.touch=e.pointerType==='touch';
  if(pts.size===2){ if(g?.cap){tool().cancel?.()} const [a,b]=[...pts.values()]; g={pinch:1,d:Math.hypot(a[0]-b[0],a[1]-b[1]),c:[(a[0]+b[0])/2,(a[1]+b[1])/2]}; redraw(); return } if(pts.size>2) return;
  const [x,y]=xy(e),p=toW(x,y); g={x,y,lx:x,ly:y,moved:false,cap:false}; if(e.button===1||e.button===2||space){g.pan=true;g.moved=e.button!==2;return} A.mod=e.shiftKey; g.cap=!!tool().down?.(p,e); redraw() });
cv.addEventListener('pointermove',e=>{ const [x,y]=xy(e); if(!pts.has(e.pointerId)){ if(e.pointerType!=='touch'){A.touch=false;A.hover=toW(x,y);tool().hover?.(A.hover);if(tool().live)redraw()} return } pts.set(e.pointerId,[x,y]); if(!g) return;
  if(g.pinch){ if(pts.size<2) return; const [a,b]=[...pts.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),c=[(a[0]+b[0])/2,(a[1]+b[1])/2]; A.cam.x-=(c[0]-g.c[0])/A.cam.z;A.cam.y-=(c[1]-g.c[1])/A.cam.z; zoomAt(c[0],c[1],d/(g.d||1)); g.d=d;g.c=c; return }
  if(!g.moved&&Math.hypot(x-g.x,y-g.y)>(A.touch?9:4)){g.moved=true} if(!g.moved) return; if(g.cap){ for(const q of (e.getCoalescedEvents?.()||[]).slice(0,-1)) tool().move(toW(q.clientX,q.clientY),e); tool().move(toW(x,y),e) } else {A.cam.x-=(x-g.lx)/A.cam.z;A.cam.y-=(y-g.ly)/A.cam.z;keep()} g.lx=x;g.ly=y; redraw() });
const up=e=>{ if(!pts.delete(e.pointerId)) return; if(!g) return; if(g.pinch){ if(!pts.size) g=null; return } const p=toW(...xy(e)); if(e.type==='pointercancel'){ if(g.cap) tool().cancel?.() } else if(g.cap) tool().up?.(p,g.moved,e); else if(!g.moved&&!g.pan) tool().tap?.(p,e); g=null; redraw() };
cv.addEventListener('pointerup',up); cv.addEventListener('pointercancel',up); cv.addEventListener('contextmenu',e=>e.preventDefault()); cv.addEventListener('pointerleave',()=>{A.hover=null;redraw()});
cv.addEventListener('wheel',e=>{ e.preventDefault(); if(e.ctrlKey||!e.shiftKey&&Math.abs(e.deltaX)<1) zoomAt(e.clientX,e.clientY,Math.exp(-e.deltaY*(e.ctrlKey?.01:e.deltaMode?.05:.0016))); else {A.cam.x+=e.deltaX/A.cam.z;A.cam.y+=e.deltaY/A.cam.z;keep();redraw()} },{passive:false});
document.addEventListener('gesturestart',e=>e.preventDefault()); document.addEventListener('touchmove',e=>{if(e.target===cv)e.preventDefault()},{passive:false});
addEventListener('keydown',e=>{ if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)){ if(e.key==='Escape') e.target.blur(); return } const k=e.key.toLowerCase(),m=e.ctrlKey||e.metaKey; if(!$('modal').hidden){if(k==='escape')P.close();return}
  if(k===' '){space=true;cv.style.cursor='grab';e.preventDefault();return} if(m&&k==='z'){e.preventDefault();e.shiftKey?S.redoIt():S.undoIt();after();return} if(m&&k==='y'){e.preventDefault();S.redoIt();after();return} if(k.startsWith('arrow')&&!(A.sel.length)){const d=80/A.cam.z;A.cam.x+=(k==='arrowright')*d-(k==='arrowleft')*d;A.cam.y+=(k==='arrowdown')*d-(k==='arrowup')*d;keep();redraw();e.preventDefault();return}
  if(k==='='||k==='+') zoomAt(A.w/2,A.h/2,1.3); else if(k==='-') zoomAt(A.w/2,A.h/2,1/1.3); else tool().key?.(k,m,e); redraw() });
addEventListener('keyup',e=>{if(e.key===' '){space=false;cv.style.cursor=''}});
export function after(){ // something changed from outside the tool: drop selections that no longer exist
  A.sel=A.sel.filter(s=>S.D[s.c].has(s.id)); if(A.sp!=='w'&&!S.D.rooms.has(A.sp)) setSpace('w'); TOOLS[A.tool].reset?.(); P.panel(); redraw() }
// ---- drawing
function size(){ A.w=innerWidth;A.h=innerHeight;A.dpr=Math.min(2,devicePixelRatio||1); cv.width=Math.round(A.w*A.dpr);cv.height=Math.round(A.h*A.dpr); redraw() } addEventListener('resize',size);
export const view=()=>{const [a,b]=toW(0,0),[c,d]=toW(A.w,A.h);return [a,b,c,d]};
function render(){
  if(!Art.tiles.length) return; const z=A.cam.z,V=view(),d=A.dpr; R.update(); ctx.setTransform(1,0,0,1,0,0); ctx.clearRect(0,0,cv.width,cv.height); ctx.dpr=d; ctx.imageSmoothingQuality='high';
  const world=()=>ctx.setTransform(z*d,0,0,z*d,(A.w/2-A.cam.x*z)*d,(A.h/2-A.cam.y*z)*d); const pz=z*d;
  if(inRoom()){ $('gl').style.visibility='hidden'; ctx.fillStyle='#3a4642'; ctx.fillRect(0,0,cv.width,cv.height); world(); W.floor(ctx,A.sp,pz); W.areas(ctx,A.sp,pz,V); if(z>14){const r=S.D.rooms.get(A.sp),b=W.bbox(r.out);ctx.strokeStyle='rgba(0,0,0,.09)';ctx.lineWidth=1/pz;ctx.beginPath();for(let x=Math.ceil(b[0]);x<b[2];x++){ctx.moveTo(x,b[1]);ctx.lineTo(x,b[3])}for(let y=Math.ceil(b[1]);y<b[3];y++){ctx.moveTo(b[0],y);ctx.lineTo(b[2],y)}ctx.stroke()} W.objects(ctx,A.sp,pz,V,o=>W.sortH(o)>=0); W.walls(ctx,A.sp,pz); }
  else { $('gl').style.visibility=''; if(G.hasGL()) G.draw(A.cam,A.w,A.h,d,time); world(); if(!G.hasGL()) G.draw2d(ctx,A.cam,A.w,A.h); W.areas(ctx,'w',pz,V); R.draw(ctx,pz,V,0); if([...S.D.segs.values()].some(s=>s.lv)){W.objects(ctx,'w',pz,V,o=>W.sortH(o)>4);R.draw(ctx,pz,V,1);if(T.running())T.draw(ctx,pz);W.objects(ctx,'w',pz,V,o=>W.sortH(o)<=4)} else { if(T.running()){W.objects(ctx,'w',pz,V,o=>W.sortH(o)>1.6);T.draw(ctx,pz);W.objects(ctx,'w',pz,V,o=>W.sortH(o)<=1.6)} else W.objects(ctx,'w',pz,V) } }
  if(inRoom()) W.objects(ctx,A.sp,pz,V,o=>W.sortH(o)<0);
  ctx.setTransform(d,0,0,d,0,0); overlay(ctx,V);
  const m=[1,2,5,10,20,50,100,200,500,1000].find(q=>q*z>60)||1000,s=$('scale'); s.style.width=m*z+'px'; s.textContent=m+' m';
}
let fr=0; function loop(t){ requestAnimationFrame(loop); const dt=Math.min(.05,(t-lastT)/1000||0); lastT=t; if(T.running()&&A.sp==='w'){time+=dt;T.tick(dt,view());need=true} if(need){need=false;try{render()}catch(e){ if(fr++<5) console.error(e) }} }
S.onChange(redraw); S.onGround(redraw); S.onHist(()=>P.top()); Sync.onStatus(()=>P.top()); Sync.onRemote(after);
let cs=0; setInterval(()=>{const c=JSON.stringify([A.sp,A.cam,A.cams]);if(c!==cs){cs=c;try{localStorage['cam-'+Sync.current()]=c}catch{}}},1500);
export function opened(have){ A.sel=[];A.sp='w';A.cams={}; let c=null; try{c=JSON.parse(localStorage['cam-'+Sync.current()])}catch{} if(c){A.sp=c[0]==='w'||S.D.rooms.has(c[0])?c[0]:'w';A.cams=c[2]||{};Object.assign(A.cam,A.sp===c[0]?c[1]:A.cams.w||A.cam)} else fitAll(); setTool('select'); P.top(); if(!have&&!S.D.objs.size&&!S.ground.some(v=>v)) P.starter() }
(async()=>{ size(); requestAnimationFrame(loop); try{ await Art.loadCatalog(redraw) }catch(e){ console.error(e); $('load').lastChild.textContent='The pictures could not be loaded. Close this and open it again.'; return } G.init($('gl'),redraw); P.top(); P.dock(); const have=await Sync.init(); opened(have); $('load').classList.add('off'); window.APP={A,S,R,T,W,Sync,toS,toW,setTool,select,setSpace,goto,fitAll,redraw} })();
