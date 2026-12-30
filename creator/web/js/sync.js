// Saving: every change goes to this browser first (IndexedDB), then to the artifact's database, so other devices and Claude see it.
import * as S from './store.js';
const DEV=(()=>{try{return localStorage.dev||(localStorage.dev=S.uid('d'))}catch{return S.uid('d')}})();
let idb=null,db=null,map='main',dirty=new Set(),last={},stamp={},timer=0,busy=false,unsub=null,loading=true,status=()=>{},st='Loading';
export const onStatus=f=>status=f; const say=s=>{st=s;status(s)}; export const getStatus=()=>st; export const cloud=()=>!!db;
const req=r=>new Promise((y,n)=>{r.onsuccess=()=>y(r.result);r.onerror=()=>n(r.error)});
async function openIdb(){ try{const r=indexedDB.open('hls-map-creator',1); r.onupgradeneeded=()=>r.result.createObjectStore('parts'); idb=await req(r)}catch{idb=null} }
const tx=m=>idb.transaction('parts',m).objectStore('parts');
const lput=(p,v)=>{ if(idb) try{tx('readwrite').put(v,map+'/'+p)}catch{} };
async function lall(id=map){ if(!idb) return {}; const o={},s=tx('readonly'),r=IDBKeyRange.bound(id+'/',id+'/\uffff'); const [k,v]=await Promise.all([req(s.getAllKeys(r)),req(s.getAll(r))]); k.forEach((q,i)=>o[q.slice(id.length+1)]=v[i]); return o }
export const mark=p=>{ if(loading) return; dirty.add(p); clearTimeout(timer); timer=setTimeout(flush,900); if(st!=='Saving') say('Saving') };
S.onChange((c,id)=>mark(S.partOf(c,id))); S.onGround(k=>mark('ground-'+k));
export const saveMeta=()=>mark('meta');
const data=p=>p==='meta'?JSON.stringify(S.meta):S.partData(p);
let unsent=new Set();
export function flushLocal(){ for(const p of dirty){const v=data(p); if(v===last[p]) continue; last[p]=v; stamp[p]=Date.now(); unsent.add(p); lput(p,{v,t:stamp[p],u:1})} dirty.clear() }
let wait=0;
export async function flush(){
  flushLocal(); if(busy) return; if(!db){say(idb?'Saved on this device':'Not saved');return} busy=true; const m=map; let bad=null;
  while(unsent.size&&!bad&&m===map){ const L=[...unsent].slice(0,4);
    await Promise.all(L.map(async p=>{const v=last[p],t=stamp[p]; try{ await db.doc(`maps/${m}/parts/${p}`).set({v,t,by:DEV}); if(stamp[p]===t&&m===map){unsent.delete(p);lput(p,{v,t})} }catch(e){bad=e} })) }
  busy=false; if(bad){ wait=Math.min(60000,(wait||2000)*2); const c=bad.code; say(c==='quota_exceeded'?'Online storage is full, saved on this device':c==='invalid_argument'?'Too much in one spot to save online, saved on this device':'Saved on this device, retrying online'); if(c!=='quota_exceeded'&&c!=='revoked') setTimeout(flush,wait); return }
  wait=0; if(m===map&&!unsent.size&&!dirty.size) say('Saved'); else setTimeout(flush,300);
}
const apply=(p,v)=>{ last[p]=v; if(p==='meta'){try{Object.assign(S.meta,JSON.parse(v))}catch{}} else S.loadPart(p,v) };
let remoteCb=()=>{}; export const onRemote=f=>remoteCb=f;
export async function open(id='main'){
  if(unsub) unsub(); unsub=null; loading=true; map=id; try{localStorage.map=id}catch{} last={};stamp={};unsent=new Set();dirty=new Set(); S.wipe(); S.meta.name='El Capitan'; say('Loading');
  const loc=await lall(); let have=false;
  for(const p in loc){ apply(p,loc[p].v); stamp[p]=loc[p].t; if(loc[p].u) unsent.add(p); have=true }
  if(!db){ loading=false; S.clearHist(); say(idb?'Saved on this device':'Not saved'); return have }
  return new Promise(done=>{ let first=true; const go=()=>{ if(first){first=false;loading=false;S.clearHist();clearTimeout(tm);done(have);if(unsent.size||dirty.size)flush()} };
    const tm=setTimeout(()=>{ if(first){go();say('Can’t reach online saves yet, working from this device')} },10000);
    unsub=db.collection(`maps/${id}/parts`).onSnapshot(s=>{ if(map!==id) return; const was=loading; loading=true; let ch=0;
      for(const c of s.docChanges()){ if(c.type==='removed') continue; const p=c.doc.id,d=c.doc.data(); if(!d||typeof d.v!=='string') continue; have=true;
        if(d.by===DEV&&stamp[p]>=d.t) continue; if((unsent.has(p)||dirty.has(p))&&stamp[p]>=d.t) continue; if(dirty.has(p)&&!first) continue; // this device has newer work on this part
        if(d.v===last[p]){stamp[p]=d.t;continue} try{apply(p,d.v)}catch(e){console.error('part',p,e);continue} stamp[p]=d.t; unsent.delete(p); lput(p,{v:d.v,t:d.t}); ch++ }
      loading=first?true:was; if(ch&&!first){S.clearHist();remoteCb()} if(!s.metadata.fromCache){ go(); if(!unsent.size) say('Saved') } else loading=first;
    },e=>{ console.error(e); db=null; go(); say('Saved on this device') }) });
}
export async function init(){ await openIdb(); try{ if(window.claude?.use) db=await Promise.race([claude.use('db'),new Promise(y=>setTimeout(()=>y(null),15000))]) }catch{db=null}
  let id='main'; try{id=localStorage.map||'main'}catch{} return open(id) }
export const current=()=>map;
export async function listMaps(){ const o=new Map(); const add=(id,n)=>{try{o.set(id,JSON.parse(n).name)}catch{}}; 
  if(idb){const s=tx('readonly'),[k,v]=await Promise.all([req(s.getAllKeys()),req(s.getAll())]); k.forEach((q,i)=>{const [m,p]=q.split('/'); if(p==='meta') add(m,v[i].v); else if(!o.has(m)) o.set(m,'El Capitan')})}
  if(db) try{ const s=await db.collection('maps').get(); for(const d of s.docs) o.set(d.id,String(d.data().name||'Map')) }catch{} o.set(map,S.meta.name); return [...o] }
export async function registerMap(){ if(db) try{await db.doc('maps/'+map).set({name:S.meta.name,t:Date.now()})}catch{} }
// make a full copy under a new id and switch to it; the old map stays as it was
export async function saveAs(name,o){ await flush(); map=S.uid('m'); try{localStorage.map=map}catch{} if(unsub) unsub(); unsub=null; last={};stamp={};unsent=new Set();dirty=new Set(); loading=true; if(o) S.importMap(o); S.meta.name=name; loading=false; for(const p of S.allParts()) {const v=S.partData(p); if(v&&v!==S.EMPTY) dirty.add(p)} dirty.add('meta'); await registerMap(); await flush(); await open(map) }
addEventListener('visibilitychange',()=>{ if(document.hidden){flushLocal();flush()} }); addEventListener('pagehide',flushLocal);
