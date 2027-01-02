// The map: plain records in named collections, plus the ground grid. All edits go through begin/put/del/end so they can be undone and saved.
export const COLLS=['objs','areas','walls','nodes','segs','zones','routes','pins','jobs','rooms'];
export const BUCKETS={objs:48,areas:8,walls:8,nodes:8,segs:16,zones:2,routes:2,pins:4,jobs:4,rooms:4};
export const N=2048, CELL=2, SIZE=N*CELL, CH=128, NC=N/CH; // ground cells, meters per cell, map width in meters, chunk width in cells, chunks per side
export const D={}; for(const c of COLLS) D[c]=new Map();
export const ground=new Uint8Array(N*N);
export const meta={name:'El Capitan',ver:1};
const subs=[]; export const onChange=f=>subs.push(f); const gsubs=[]; export const onGround=f=>gsubs.push(f);
export const uid=p=>p+Math.random().toString(36).slice(2,9);
let undo=[],redo=[],cur=null,hist=()=>{}; export const onHist=f=>hist=f;
export const canUndo=()=>undo.length>0, canRedo=()=>redo.length>0;
const emit=(c,id,a,b)=>{for(const f of subs)f(c,id,a,b)};
export const begin=()=>{ if(!cur) cur={e:new Map(),g:new Map(),d:0}; cur.d++ };
export function raw(c,id,v){const a=D[c].get(id); if(v) D[c].set(id,v); else D[c].delete(id); if(a||v) emit(c,id,a,v)}
export function put(c,v){ const k=c+'/'+v.id; if(cur&&!cur.e.has(k)) cur.e.set(k,{c,id:v.id,a:D[c].get(v.id)}); raw(c,v.id,v); return v }
export function del(c,id){ const k=c+'/'+id; if(!D[c].has(id)) return; if(cur&&!cur.e.has(k)) cur.e.set(k,{c,id,a:D[c].get(id)}); raw(c,id,null) }
export function end(key){
  if(--cur.d>0) return; const t=cur; cur=null; const e=[];
  for(const x of t.e.values()){x.b=D[x.c].get(x.id); if(x.a!==x.b) e.push(x)}
  const g=[]; for(const [k,a] of t.g){g.push({k,a,b:enc(k)})}
  if(!e.length&&!g.length) return; const L=undo[undo.length-1],now=Date.now();
  if(key&&L&&L.key===key&&now-L.t<4000&&!g.length&&!L.g.length){ for(const x of e){const y=L.e.find(y=>y.c===x.c&&y.id===x.id); if(y) y.b=x.b; else L.e.push(x)} L.t=now }
  else { undo.push({key,t:now,e,g}); if(undo.length>120) undo.shift() }
  redo=[]; hist();
}
export function abort(){ if(!cur) return; const t=cur; cur=null; for(const x of t.e.values()) raw(x.c,x.id,x.a); for(const [k,a] of t.g){dec(k,a);gch(k)} }
export const edit=(c,id,p,key)=>{const o=D[c].get(id); if(!o) return; begin(); const v={...o,...p}; for(const k in v) if(v[k]===undefined||v[k]==='') delete v[k]; put(c,v); end(key)};
function step(from,to,s){ const t=from.pop(); if(!t) return; const L=s==='a'?[...t.e].reverse():t.e; for(const x of L) raw(x.c,x.id,x[s]); for(const x of t.g){dec(x.k,x[s]);gch(x.k)} to.push(t); t.key=null; hist() }
export const undoIt=()=>step(undo,redo,'a'), redoIt=()=>step(redo,undo,'b'), clearHist=()=>{undo=[];redo=[];hist()};
export const EMPTY=btoa(String.fromCharCode(0,128,128,1)); // a chunk of open sea
// ground chunks: run-length coded, base64
export function enc(k){ const cx=k%NC,cy=k/NC|0,o=[]; let p=-1,n=0; const fl=()=>{let m=n;o.push(p);while(m>127){o.push(m&127|128);m>>=7}o.push(m)};
  for(let y=0;y<CH;y++){let i=(cy*CH+y)*N+cx*CH; for(let x=0;x<CH;x++,i++){const v=ground[i]; if(v===p) n++; else{ if(n) fl(); p=v;n=1 }}} fl(); let s=''; for(const v of o) s+=String.fromCharCode(v); return btoa(s) }
export function dec(k,s){ const cx=k%NC,cy=k/NC|0,b=s?atob(s):''; let j=0,x=0,y=0; const put=(v,n)=>{while(n-->0&&y<CH){ground[(cy*CH+y)*N+cx*CH+x]=v; if(++x===CH){x=0;y++}}}; if(!s) return put(0,CH*CH);
  while(j<b.length){const v=b.charCodeAt(j++); let n=0,sh=0,c; do{c=b.charCodeAt(j++);n|=(c&127)<<sh;sh+=7}while(c&128); put(v,n)} }
export const gch=k=>{for(const f of gsubs)f(k)};
export function touch(k){ if(cur&&!cur.g.has(k)) cur.g.set(k,enc(k)) }
// change ground cells in a rectangle: f(x meters, y meters, old) gives the new material or -1
export function paint(x0,y0,x1,y1,f){
  const a=Math.max(0,Math.floor(x0/CELL)),b=Math.min(N-1,Math.ceil(x1/CELL)),c=Math.max(0,Math.floor(y0/CELL)),d=Math.min(N-1,Math.ceil(y1/CELL)),hit=new Set();
  for(let y=c;y<=d;y++)for(let x=a;x<=b;x++){const i=y*N+x,o=ground[i],v=f(x*CELL+1,y*CELL+1,o); if(v>=0&&v!==o){const k=(y/CH|0)*NC+(x/CH|0); if(!hit.has(k)){touch(k);hit.add(k)} ground[i]=v}}
  for(const k of hit) gch(k);
}
export const at=(x,y)=>{const a=x/CELL|0,b=y/CELL|0; return x<0||y<0||a>=N||b>=N?0:ground[b*N+a]};
export const landAt=(x,y)=>at(x,y)>2;
// saved parts
const hash=s=>{let h=0;for(let i=0;i<s.length;i++)h=h*31+s.charCodeAt(i)|0;return h>>>0};
export const partOf=(c,id)=>c+'-'+hash(id)%BUCKETS[c];
export function partData(p){ const [c,k]=p.split('-'); if(c==='ground') return enc(+k); const o=[]; for(const v of D[c].values()) if(partOf(c,v.id)===p) o.push(v); return o.length?JSON.stringify(o):'' }
export function loadPart(p,s){ const [c,k]=p.split('-'); if(c==='ground'){dec(+k,s);gch(+k);return} if(!D[c]) return; const have=new Set(); for(const v of s?JSON.parse(s):[]){have.add(v.id);const o=D[c].get(v.id); if(!o||JSON.stringify(o)!==JSON.stringify(v)) raw(c,v.id,v)} for(const id of [...D[c].keys()]) if(partOf(c,id)===p&&!have.has(id)) raw(c,id,null) }
export function allParts(){const o=[]; for(let k=0;k<NC*NC;k++)o.push('ground-'+k); for(const c of COLLS)for(let i=0;i<BUCKETS[c];i++)o.push(c+'-'+i); return o}
export function wipe(){ for(const c of COLLS) for(const id of [...D[c].keys()]) raw(c,id,null); ground.fill(0); for(let k=0;k<NC*NC;k++) gch(k); clearHist() }
// one file with everything, readable by the game
export function exportMap(mats){ const o={format:'hls-pro-map',version:1,name:meta.name,saved:new Date().toISOString(),unit:'meters, x right, y down; angles in degrees clockwise',size:SIZE,cell:CELL,chunk:CH,materials:mats,ground:{}};
  for(let k=0;k<NC*NC;k++){const s=enc(k); if(s!==EMPTY) o.ground[k]=s} for(const c of COLLS) o[c]=[...D[c].values()]; return o }
export function importMap(o){ if(o?.format!=='hls-pro-map') throw new Error('This is not a map file from the map creator.'); 
  if(typeof o.ground!=='object') throw new Error('The map file is damaged.'); wipe(); meta.name=String(o.name||'El Capitan').slice(0,60); for(const k in o.ground){dec(+k,o.ground[k]);gch(+k)} for(const c of COLLS) for(const v of o[c]||[]) if(v&&v.id) raw(c,v.id,v) }
