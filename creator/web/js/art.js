// Pictures: the catalog, and lazy loading of the packs that hold them.
export const cat={}, objs=[], tiles=[], groups=new Map();
const packs={}, state={}; let thumbs={}, onload=()=>{};
export const VC={ // vehicle class and luxury (0 to 1) for the neighborhood sliders; age comes from the year in the catalog
 v01:['pickup',.1],v02:['pickup',.4],v03:['pickup',.55],v04:['pickup',.4],v05:['sport',1],v06:['sport',.97],v07:['sport',.85],v08:['sport',.97],v09:['sport',.97],v10:['sport',.95],
 v11:['muscle',.4],v12:['muscle',.45],v13:['muscle',.55],v14:['muscle',.5],v15:['sedan',.2],v16:['sedan',.25],v17:['sedan',.35],v18:['sedan',.5],v19:['sedan',.5],v20:['sedan',.05],v21:['sedan',.98],v22:['sedan',.65],
 v23:['sedan',.3],v24:['sedan',.4],v25:['sedan',.08],v26:['sedan',.98],v28:['suv',.5],v29:['suv',.3],v30:['suv',.75],v31:['suv',.35],v32:['suv',.6],v33:['van',.15],v34:['van',.2],v35:['van',.4],v36:['van',.4],
 v42:['truck',.2],v43:['truck',.35],v44:['rv',.7],v45:['rv',.25],v46:['semi',.3],v47:['semi',.3],v48:['semi',.45],v54:['bus',.2],v55:['bus',.3],v56:['bus',.6],v57:['emerg',.3],v58:['emerg',.4],v59:['emerg',.3],
 v37:['police',.3],v39:['police',.4],v40:['police',.4],v41:['police',.35]};
export const CATS=[['homes','Homes'],['commercial','Buildings'],['street','Street and yard'],['plants','Plants'],['vehicles','Vehicles'],['boats','Boats'],['people','People'],['pets','Pets'],['furniture','Furniture'],['items','Items'],['water','Water']];
export async function loadCatalog(cb){
  onload=cb; const c=await (await fetch('catalog.json')).json();
  for(const e of c.objs){cat[e.id]=e;objs.push(e)} for(const e of c.tiles){e.tile=1;cat[e.id]=e;tiles.push(e)}
  for(const [k] of CATS) groups.set(k,objs.filter(e=>e.c===k&&!e.x));
  fetch('p/thumbs.json').then(r=>r.json()).then(t=>{thumbs=t;document.dispatchEvent(new Event('thumbs'));onload()}).catch(()=>{});
}
const blob=b=>{const s=atob(b),a=new Uint8Array(s.length);for(let i=0;i<a.length;i++)a[i]=s.charCodeAt(i);return URL.createObjectURL(new Blob([a],{type:'image/webp'}))};
const pack=p=>packs[p]||(packs[p]=fetch('p/'+p+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).catch(()=>{setTimeout(()=>delete packs[p],4000);return null}));
const mk=u=>new Promise((y,n)=>{const i=new Image();i.onload=()=>y(i);i.onerror=n;i.src=u});
const thc={},thu={};
export function thumbUrl(id){ if(!thumbs[id]) return ''; return thu[id]||(thu[id]=blob(thumbs[id])) }
export function thumb(id){ if(thc[id]) return thc[id].ok?thc[id]:null; const u=thumbUrl(id); if(!u) return null; const i=thc[id]=new Image(); i.onload=()=>{i.ok=1;onload()}; i.src=u; return null }
// full picture (and shadow sheet), or null while it is on its way
export function pic(id){
  const s=state[id]; if(s) return s.i?s:null; const e=cat[id]; if(!e) return null;
  const o=state[id]={}; pack(e.p).then(async d=>{ if(!d||!d[id]){setTimeout(()=>delete state[id],5000);return}
    try{ if(d[id].s) mk(blob(d[id].s)).then(i=>{o.s=i;onload()}).catch(()=>{}); o.i=await mk(blob(d[id].i)) }catch{return} onload() });
  return null;
}
export const picReady=id=>new Promise(y=>{const t=()=>{const p=pic(id);p?y(p.i):setTimeout(t,60)};t()});
// repeating fill for a 2D canvas already scaled to meters
const pats={},dm=new DOMMatrix();
export function fill(ctx,id,z){
  const e=cat[id]; if(!e) return '#888'; const px=e.w*z; if(px<14) return e.a;
  const p=pic(id); if(!p) return e.a; let n=512; while(n>32&&n*.6>px) n/=2;
  const k=id+n; let q=pats[k]; if(!q){ let c=p.i; if(n!==512){c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(p.i,0,0,n,n)} q=pats[k]=ctx.createPattern(c,'repeat'); q.setTransform(dm.scale(e.w/n,e.h/n)) }
  return q;
}
