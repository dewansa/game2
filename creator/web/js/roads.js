// Streets: points (nodes) joined by stretches (segs). Everything drawn here (pavement, corners, lanes, arrows) is worked out from those records.
import * as S from './store.js'; import {fill} from './art.js';
export const DEF={f:1,b:1,lw:3.4,ctr:'dash',med:2.5,bkF:0,bkB:0,pkF:0,pkB:0,swF:2,swB:2,cbF:'',cbB:'',sf:'t05',mph:30,tr:50,lv:0,n:''};
export const PRESETS=[
 ['Neighborhood street',{ctr:'none',pkF:1,pkB:1,mph:25,tr:25}],['Two-lane street',{}],['Main street',{ctr:'double',pkF:1,pkB:1,swF:3.5,swB:3.5}],
 ['Avenue, turn lane',{f:2,b:2,ctr:'turn',mph:40,tr:65}],['Boulevard, median',{f:2,b:2,ctr:'median',med:4,mph:40,bkF:1,bkB:1,swF:3,swB:3}],['Six-lane road',{f:3,b:3,ctr:'median',med:3,mph:45,tr:75}],
 ['One-way street',{f:2,b:0,pkB:1}],['Highway',{f:3,b:3,ctr:'median',med:3,mph:65,sf:'t09',swF:0,swB:0,lw:3.7,tr:80}],['One-way highway',{f:3,b:0,mph:65,sf:'t09',swF:0,swB:0,lw:3.7,tr:80}],['Ramp',{f:1,b:0,mph:35,swF:0,swB:0,lw:4.2}],
 ['Country road',{ctr:'double',sf:'t06',swF:0,swB:0,mph:45,tr:20}],['Patched old road',{sf:'t08',swF:0,swB:0,tr:15}],['Concrete road',{sf:'t07'}],['Dirt road',{sf:'t12',ctr:'none',swF:0,swB:0,lw:2.8,mph:15,tr:5}],
 ['Alley',{ctr:'none',swF:0,swB:0,lw:2.6,sf:'t06',mph:10,tr:5}],['Driveway',{f:1,b:0,dw:1,ctr:'none',swF:0,swB:0,lw:3.2,sf:'t07',mph:5,tr:0}],['Walking path',{f:1,b:0,dw:1,foot:1,ctr:'none',swF:0,swB:0,lw:2,sf:'t22',mph:0,tr:0}]];
export const SURF=['t05','t06','t07','t08','t09','t12','t13','t14','t23','t24','t22'];
export const CURBS={red:'#c62a22',yellow:'#e0ab16',white:'#eeeeea',blue:'#2563b8',green:'#2f8a45'};
export const CURBNAME={'':'Plain','red':'Red: no stopping','yellow':'Yellow: loading','white':'White: drop-off','blue':'Blue: disabled parking','green':'Green: short stop'};
const PAINT=new Set(['t05','t06','t07','t08','t09','t23','t24']); const PK=2.4,BK=1.6,Y='#dba53a',WH='#e9e8e2';
export const adj=new Map(); // node id -> set of seg ids
const G=new Map(),J=new Map(); let dn=new Set(),ds=new Set();
const link=(n,s,on)=>{let a=adj.get(n); if(!a) adj.set(n,a=new Set()); on?a.add(s):a.delete(s); if(!a.size) adj.delete(n)};
S.onChange((c,id,a,b)=>{ if(c==='segs'){ if(a){link(a.na,id,0);link(a.nb,id,0);dn.add(a.na);dn.add(a.nb)} if(b){link(b.na,id,1);link(b.nb,id,1);dn.add(b.na);dn.add(b.nb)} ds.add(id) } else if(c==='nodes') dn.add(id) });
const nd=id=>S.D.nodes.get(id), sg=id=>S.D.segs.get(id);
const half=s=>{ const ctr=s.b?(s.ctr==='median'?s.med:s.ctr==='turn'?s.lw:0):0, r=ctr/2+s.f*s.lw+(s.bkF?BK:0)+(s.pkF?PK:0), l=ctr/2+s.b*s.lw+(s.bkB?BK:0)+(s.pkB?PK:0); return {ctr,r,l,c:(l-r)/2,h:(l+r)/2} };
export const width=s=>half(s).h*2;
const pk=(s,e)=>(s.pk&&s.pk[e])||{l:0,r:0,len:30};
// center line sampled along the whole stretch
function center(s,a,b){ const c=s.c,d=Math.hypot(b.x-a.x,b.y-a.y),n=c?Math.min(48,Math.max(8,Math.ceil(d/4))):1,o=[]; for(let i=0;i<=n;i++){const t=i/n,u=1-t; o.push(c?[u*u*a.x+2*u*t*c[0]+t*t*b.x,u*u*a.y+2*u*t*c[1]+t*t*b.y]:[a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t])} return o }
function measure(p){ let L=0; const s=[0]; for(let i=1;i<p.length;i++) s.push(L+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1])); return {p,s,L} }
export function along(m,d){ const {p,s,L}=m; d=Math.max(0,Math.min(L,d)); let i=1; while(i<s.length-1&&s[i]<d) i++; const k=(d-s[i-1])/((s[i]-s[i-1])||1),a=p[i-1],b=p[i]; let ux=b[0]-a[0],uy=b[1]-a[1]; const l=Math.hypot(ux,uy)||1;
  // smooth the direction near sample points so offset lines do not kink
  let vx=ux/l,vy=uy/l; const j=k<.5?i-1:i+1; if(j>=1&&j<p.length){const x=p[j][0]-p[j-1][0],y=p[j][1]-p[j-1][1],q=Math.hypot(x,y)||1,w=Math.abs(k-.5); vx=vx*(1-w)+x/q*w; vy=vy*(1-w)+y/q*w; const r=Math.hypot(vx,vy)||1; vx/=r;vy/=r}
  return {x:a[0]+ux*k,y:a[1]+uy*k,ux:vx,uy:vy} }
const off=(q,o)=>[q.x-q.uy*o,q.y+q.ux*o]; // right of the direction of travel (y points down)
const smooth=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
export const geo=id=>G.get(id), joint=id=>J.get(id);
export const lvl=n=>{let m=9; for(const i of adj.get(n)||[]) m=Math.min(m,sg(i)?.lv||0); return m===9?0:m};
export function control(n){ const N=nd(n),A=[...(adj.get(n)||[])].map(sg).filter(s=>s&&!s.dw); if(N?.ctl&&N.ctl!=='auto') return N.ctl; if(A.length<3) return 'none'; return A.some(s=>s.f+s.b>=4)?'signals':'stop' }
export function update(){
  if(!dn.size&&!ds.size) return false; const segs=new Set(ds),nodes=new Set(dn); for(const n of dn) for(const s of adj.get(n)||[]){segs.add(s);const q=sg(s); if(q){nodes.add(q.na);nodes.add(q.nb)}} for(const n of nodes) for(const s of adj.get(n)||[]) segs.add(s); dn=new Set();ds=new Set();
  const ctrs=new Map(); const M=id=>{let m=ctrs.get(id); if(!m){const s=sg(id); m=measure(center(s,nd(s.na),nd(s.nb))); ctrs.set(id,m)} return m};
  const good=id=>{const s=sg(id);return s&&nd(s.na)&&nd(s.nb)};
  const trim=new Map(); for(const id of segs) if(!good(id)){G.delete(id);segs.delete(id)}
  // the far ends of touched stretches keep their joints, but are recomputed too: cheap and always right
  for(const id of segs){const s=sg(id);nodes.add(s.na);nodes.add(s.nb)}
  for(const n of nodes){ if(!nd(n)){J.delete(n);continue} J.set(n,junction(n,[...(adj.get(n)||[])].filter(good),M)) }
  for(const id of segs) G.set(id,build(id,M(id)));
  for(const n of nodes) if(nd(n)) corners(n); return true;
}
function junction(n,ids,M){
  const N=nd(n),A=[]; for(const id of ids){const s=sg(id),m=M(id),h=half(s); for(const e of s.na===s.nb?['a','b']:[s.na===n?'a':'b']){ const q=along(m,e==='a'?0:m.L),d=e==='a'?1:-1,p=pk(s,e),x=(p.l+p.r)*s.lw;
    // looking outward from the junction: right and left half widths
    const R=h.c+h.r+(e==='b'?x:0),L=h.l-h.c+(e==='a'?x:0); A.push({id,e,s,ux:q.ux*d,uy:q.uy*d,wr:e==='a'?R:L,wl:e==='a'?L:R,sr:e==='a'?s.swF:s.swB,sl:e==='a'?s.swB:s.swF,L:m.L,t:0,an:Math.atan2(q.uy*d,q.ux*d)}) }}
  A.sort((a,b)=>a.an-b.an); const o={A,kind:A.length<2?'end':A.length===2&&(!N.ctl||N.ctl==='auto'||N.ctl==='none')?'bend':'cross',X:[],ctl:control(n)};
  if(o.ctl==='roundabout'){ o.kind='round'; const w=Math.max(...A.map(a=>Math.max(a.wr,a.wl)),4); o.lanes=Math.max(1,...A.map(a=>Math.min(3,a.e==='a'?a.s.f:a.s.b||a.s.f))); o.ring=o.lanes*4.6; o.R=Math.max(N.r||0,w*1.15+3,o.ring+4,A.length*3+6); for(const a of A) a.t=o.R+o.ring*.0+4 }
  else if(o.kind==='bend'){ const [a,b]=A,c=-(a.ux*b.ux+a.uy*b.uy),th=Math.acos(Math.max(-1,Math.min(1,c))); const R=Math.max(N.r??14,Math.max(a.wr,a.wl)*.9); const t=th<.03&&Math.abs(a.wr-b.wl)+Math.abs(a.wl-b.wr)<.1?0:Math.max(R*Math.tan(Math.min(th,2.6)/2),Math.abs(a.wr-b.wl)+Math.abs(a.wl-b.wr)>.1?8:0); a.t=b.t=t; o.th=th }
  else if(o.kind==='cross'){ const r=N.r??(A.some(a=>a.s.dw)&&A.filter(a=>!a.s.dw).length<3?3:6); A.forEach((a,i)=>{ const b=A[(i+1)%A.length]; let g=b.an-a.an; if(g<=0) g+=Math.PI*2; const X=(p,q)=>{const n1=[-a.uy*p,a.ux*p],n2=[b.uy*q,-b.ux*q],dx=n2[0]-n1[0],dy=n2[1]-n1[1],D=a.ux*b.uy-a.uy*b.ux; if(Math.abs(D)<.12) return null; return [(dx*b.uy-dy*b.ux)/D,(dx*a.uy-dy*a.ux)/D]};
      const x=g<2.97?X(a.wr,b.wl):null; if(x){ const rr=a.s.dw||b.s.dw?Math.min(r,2.5):r; a.t=Math.max(a.t,x[0]+rr); b.t=Math.max(b.t,x[1]+rr); o.X[i]=[N.x-a.uy*a.wr+a.ux*x[0],N.y+a.ux*a.wr+a.uy*x[0]]; const y=X(a.wr+a.sr,b.wl+b.sl); o.X[i].push(...(y?[N.x-a.uy*(a.wr+a.sr)+a.ux*y[0],N.y+a.ux*(a.wr+a.sr)+a.uy*y[0]]:o.X[i])) } });
    for(const a of A) a.t=Math.max(a.t,1) }
  for(const a of A) a.t=Math.min(a.t,a.L*.46); return o;
}
const area=(L,R)=>{const p=new Path2D(); L.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1])); for(let i=R.length-1;i>=0;i--) p.lineTo(R[i][0],R[i][1]); p.closePath(); return p};
const line=P=>{const p=new Path2D(); P.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1])); return p};
function build(id,m){
  const s=sg(id),h=half(s),ja=J.get(s.na),jb=J.get(s.nb),ta=ja.A.find(x=>x.id===id&&x.e==='a')?.t||0,tb=jb.A.find(x=>x.id===id&&x.e==='b')?.t||0,s0=ta,s1=Math.max(ta+.5,m.L-tb),pa=pk(s,'a'),pb=pk(s,'b');
  const xb=(pb.l+pb.r)*s.lw,xa=(pa.l+pa.r)*s.lw,T=14,kb=d=>xb||pb.l||pb.r?smooth((d-(s1-pb.len-T))/T):0,ka=d=>xa?smooth(((s0+pa.len+T)-d)/T):0;
  const R=d=>h.c+h.r+xb*kb(d),L=d=>h.c-h.l-xa*ka(d);
  const cut=new Set([s0,s1]); for(const v of m.s) if(v>s0&&v<s1) cut.add(v); for(const [x,l] of [[xb,pb.len],[xa,pa.len]]) if(x) for(let i=0;i<=6;i++){const v=x===xb&&l===pb.len?s1-l-T*i/6:s0+l+T*i/6; if(v>s0&&v<s1) cut.add(v)} if(xa) for(let i=0;i<=6;i++){const v=s0+pa.len+T*i/6; if(v>s0&&v<s1) cut.add(v)}
  const D=[...cut].sort((a,b)=>a-b),Q=D.map(d=>along(m,d)); const run=(f,a=s0,b=s1)=>{const o=[]; if(b-a<.05) return o; const F=typeof f==='function'?f:()=>f; o.push(off(along(m,a),F(a))); D.forEach((d,i)=>{if(d>a+.01&&d<b-.01) o.push(off(Q[i],F(d)))}); o.push(off(along(m,b),F(b))); return o};
  const ER=run(R),EL=run(L); const g={m,s0,s1,h,R,L,run,ER,EL,lines:[],arrows:[],marks:[],lv:s.lv||0,pave:area(EL,ER),curb:[]};
  g.WR=s.swF?run(d=>R(d)+s.swF):ER; g.WL=s.swB?run(d=>L(d)-s.swB):EL; if(s.swF||s.swB) g.walk=area(g.WL,g.WR);
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; for(const p of [...g.WL,...g.WR]){x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1])} g.bb=[x0,y0,x1,y1];
  const cc=(e,side,c,w)=>g.curb.push({p:line(e),c:c?CURBS[c]:'#b9b5ab',w:c?.34:.2}); if(s.swF||s.cbF) cc(ER,1,s.cbF); if(s.swB||s.cbB) cc(EL,1,s.cbB);
  for(const q of s.cp||[]){const f=q.sd==='F'?R:L,a=Math.max(s0,q.a*m.L),b=Math.min(s1,q.b*m.L); if(b>a) g.curb.push({p:line(run(f,a,b)),c:CURBS[q.c],w:.36})}
  // painted markings
  const cwA=cw(ja,s.na),cwB=cw(jb,s.nb),stA=stops(ja,s,'a')&&s.b>0,stB=stops(jb,s,'b')&&s.f>0; const a0=s0+(cwA?4.4:.6)+(stA?1:0),b1=s1-(cwB?4.4:.6)-(stB?1:0); g.a0=a0;g.b1=b1;
  if(PAINT.has(s.sf)&&!s.dw&&b1>a0){ const add=(f,c,w,dash,a=a0,b=b1)=>{const r=run(f,a,b); if(r.length>1) g.lines.push({p:line(r),c,w,dash})};
    if(s.b&&s.f){ const c=h.c; if(s.ctr==='double'){add(c-.13,Y,.12);add(c+.13,Y,.12)} else if(s.ctr==='dash') add(c,Y,.13,[3,6]); else if(s.ctr==='solid') add(c,Y,.13); else if(s.ctr==='turn'){const w=s.lw/2; add(c-w,Y,.12);add(c+w,Y,.12);add(c-w+.3,Y,.12,[3,6]);add(c+w-.3,Y,.12,[3,6])} }
    const side=(n,dir,pc,kf,bk,pkg,e0,e1)=>{ const near=dir>0?[b1-pc.len,b1]:[a0,a0+pc.len]; const z=h.c+dir*h.ctr/2, pos=(i,l)=>d=>z+dir*s.lw*(i+l*kf(d));
      for(let i=1;i<n;i++){ add(pos(i,pc.l),WH,.12,[3,9]); add(pos(i,pc.l),WH,.13,null,near[0]+Math.max(0,near[1]-near[0]-22),dir>0?near[1]:near[0]+22) } for(let i=1;i<=pc.l;i++) add(d=>z+dir*s.lw*i*(i===pc.l?kf(d):1),WH,.14,null,...near); for(let i=0;i<pc.r;i++) add(d=>z+dir*s.lw*(n+pc.l*kf(d)+i),WH,.14,null,...near);
      const ed=d=>z+dir*s.lw*(n+(pc.l+pc.r)*kf(d)); if(bk){add(ed,WH,.15); for(let d=a0+12;d<b1-8;d+=45){const q=along(m,d); g.marks.push({k:'bike',p:off(q,ed(d)+dir*BK/2),an:Math.atan2(q.uy*dir,q.ux*dir)})}} const e2=d=>ed(d)+dir*(bk?BK:0);
      if(pkg){add(e2,WH,.1); for(let d=a0+3;d<b1-3;d+=6.2){const q=along(m,d),p=off(q,e2(d)),r=off(q,e2(d)+dir*PK*.95); g.lines.push({p:line([p,r]),c:WH,w:.1})}} else if(!(dir>0?s.swF:s.swB)&&!bk&&s.ctr!=='none') add(d=>e2(d)-dir*.25,dir<0&&!s.b?Y:WH,.13) };
    side(s.f,1,pb,kb,s.bkF,s.pkF); if(s.b) side(s.b,-1,pa,ka,s.bkB,s.pkB); else if(s.pkB||s.bkB) side(0,-1,{l:0,r:0,len:0},()=>0,s.bkB,s.pkB); else if(s.f>0&&!s.swB&&s.ctr!=='none') add(d=>L(d)+.25,Y,.13);
    const bar=(d,o0,o1)=>{const q=along(m,d); g.lines.push({p:line([off(q,o0),off(q,o1)]),c:WH,w:.45})}; if(stB) bar(b1+.4,h.c+h.ctr/2+.15,R(s1)-(s.pkF?PK:0)); if(stA) bar(a0-.4,h.c-h.ctr/2-.15,L(s0)+(s.pkB?PK:0));
    for(const e of ['a','b']){ const n=e==='b'?s.f:s.b,j=e==='b'?jb:ja; if(!n||j.kind!=='cross'&&!(s.tn&&s.tn[e])) continue; const p=e==='b'?pb:pa,tot=n+p.l+p.r; if(tot<2&&!(s.tn&&s.tn[e])) continue; const t=turns(id,e),dir=e==='b'?1:-1; for(let i=0;i<tot;i++) for(const back of [6,24]){ const d=e==='b'?b1-back:a0+back; if(d<a0+3||d>b1-3||back>6&&back>p.len-2&&(p.l||p.r)) continue; const q=along(m,d); g.arrows.push({p:off(q,h.c+dir*(h.ctr/2+s.lw*(i+.5))),an:Math.atan2(q.uy*dir,q.ux*dir),t:t[i]}) } }
  }
  const zeb=(d,e)=>{ const q=along(m,d),a=L(e==='a'?s0:s1)+.5,b=R(e==='a'?s0:s1)-.5; for(let o=a+.2;o<b;o+=1.05){const c=off(q,o); g.lines.push({p:line([[c[0]-q.ux*1.4,c[1]-q.uy*1.4],[c[0]+q.ux*1.4,c[1]+q.uy*1.4]]),c:WH,w:.5})} }; if(cwA) zeb(s0+2,'a'); if(cwB) zeb(s1-2,'b');
  if(h.ctr&&s.ctr==='median'){ const a=a0+(ja.kind==='bend'?-.6:.5),b=b1-(jb.kind==='bend'?-.6:.5); if(b-a>2){const w=h.ctr/2-.25; g.med=area(run(h.c-w,a,b),run(h.c+w,a,b)); g.medL=[line(run(h.c-w-.35,a,b)),line(run(h.c+w+.35,a,b))]} }
  g.wear=[]; if(!s.foot) for(let i=0;i<s.f;i++) g.wear.push(line(run(d=>h.c+h.ctr/2+s.lw*(i+pb.l*kb(d)+.5)))); for(let i=0;i<s.b;i++) g.wear.push(line(run(d=>h.c-h.ctr/2-s.lw*(i+pa.l*ka(d)+.5))));
  g.kb=kb;g.ka=ka;g.pa=pa;g.pb=pb;g.stA=stA;g.stB=stB; return g;
}
const cw=(j,n)=>{const N=nd(n); return j.kind==='cross'&&(N.cw??(j.A.filter(a=>!a.s.dw).length>2&&j.A.some(a=>a.s.swF||a.s.swB)&&j.ctl!=='none'))};
const stops=(j,s,e)=>{ if(s.dw||j.kind==='end'||j.kind==='bend') return false; if(j.ctl==='signals'||j.ctl==='stop') return true; if(j.ctl==='minor'){return j.minor?j.minor.has(e+s.id):isMinor(j,s,e)} return false};
export function isMinor(j,s,e){ const w=j.A.map(a=>width(a.s)),M=Math.max(...w); const a=j.A.find(x=>x.id===s.id&&x.e===e); if(!a) return false; const i=j.A.indexOf(a); const big=j.A.filter((x,k)=>w[k]>M-.5); if(big.length<j.A.length) return w[i]<=M-.5; // all the same width: the pair that is straightest keeps going
  let best=null,bd=9; for(let p=0;p<j.A.length;p++)for(let q=p+1;q<j.A.length;q++){const d=j.A[p].ux*j.A[q].ux+j.A[p].uy*j.A[q].uy; if(d<bd-.01){bd=d;best=[p,q]}} return best?!best.includes(i):false }
export const mustStop=(sid,e)=>{const s=sg(sid),j=J.get(s['n'+e]); return j?stops(j,s,e):false};
// exits seen by a driver arriving at end e of stretch id
export function exits(id,e){ const s=sg(id),j=J.get(s['n'+e]); if(!j) return []; const me=j.A.find(a=>a.id===id&&a.e===e); if(!me) return []; const o=[]; for(const a of j.A){ if(a===me&&j.A.length>1) continue; const n=a.e==='a'?a.s.f:a.s.b; if(!n||a.s.foot) continue; const ix=-me.ux,iy=-me.uy,cr=ix*a.uy-iy*a.ux,dt=ix*a.ux+iy*a.uy,an=Math.atan2(cr,dt); o.push({id:a.id,e:a.e,an,t:a===me?'U':Math.abs(an)<.62?'T':an>0?'R':'L',n}) } return o }
export function autoTurns(id,e){ const s=sg(id),n=e==='b'?s.f:s.b,p=pk(s,e),X=new Set(exits(id,e).map(x=>x.t)),k=[...'LTR'].filter(c=>X.has(c)),tot=n+p.l+p.r; if(!k.length) return Array(tot).fill('U'); const has=c=>X.has(c),o=[];
  for(let i=0;i<n;i++){ let t=''; if(n===1) t=(has('L')&&!p.l?'L':'')+(has('T')?'T':'')+(has('R')&&!p.r?'R':''); else if(!has('T')) t=has('L')&&has('R')?(i<n/2?'L':'R'):k[0]; else { if(i===0&&has('L')&&!p.l) t=n>2?'L':'LT'; else if(i===n-1&&has('R')&&!p.r) t='TR'; else t='T' } o.push(t||k[0]) }
  return [...Array(p.l).fill(has('L')?'L':k[0]),...o,...Array(p.r).fill(has('R')?'R':k[k.length-1])] }
export function turns(id,e){ const s=sg(id),n=(e==='b'?s.f:s.b)+pk(s,e).l+pk(s,e).r,a=autoTurns(id,e),t=s.tn&&s.tn[e]; if(!t) return a; return a.map((v,i)=>t[i]||v).slice(0,n) }
function corners(n){
  const j=J.get(n),N=nd(n); j.lv=lvl(n); j.x=N.x;j.y=N.y; j.r=0; const P=[]; for(const a of j.A){ const g=G.get(a.id); if(!g){j.P=null;return} const at=a.e==='a',R=at?g.ER[0]:g.EL[g.EL.length-1],L=at?g.EL[0]:g.ER[g.ER.length-1],WR=at?g.WR[0]:g.WL[g.WL.length-1],WL=at?g.WL[0]:g.WR[g.WR.length-1]; P.push({R,L,WR,WL,a}); for(const q of [WR,WL]) j.r=Math.max(j.r,Math.hypot(q[0]-N.x,q[1]-N.y)) } j.P=P; j.curb=[]; j.pave=j.walk=j.isl=null;
  const big=j.A.filter(a=>!a.s.dw).sort((a,b)=>width(b.s)-width(a.s))[0]||j.A[0]; j.sf=big?.s.sf||'t05'; const anyW=j.A.some(a=>a.s.swF||a.s.swB); const cc=N.cc?CURBS[N.cc]:'#b9b5ab',cwid=N.cc?.36:.2;
  if(j.kind==='end'){ const a=j.A[0]; if(!a) return; if(N.cul){ const r=N.r||11; j.r=r+a.s.swF; j.pave=new Path2D(); j.pave.arc(N.x,N.y,r,0,7); if(a.s.swF||a.s.swB){j.walk=new Path2D(); j.walk.arc(N.x,N.y,r+Math.max(a.s.swF,a.s.swB),0,7); const w=Math.asin(Math.min(1,a.wr/r)); const c=new Path2D(); c.arc(N.x,N.y,r,a.an+w,a.an-w+Math.PI*2); j.curb.push({p:c,c:cc,w:cwid})} } return }
  if(j.kind==='bend'){ const [p,q]=P; if(j.A[0].t<.01) return; const mix=(A,B)=>{const o=[]; const c=(A,B,ua,ub)=>{const D=ua[0]*ub[1]-ua[1]*ub[0]; if(Math.abs(D)<.05) return [(A[0]+B[0])/2,(A[1]+B[1])/2]; const t=((B[0]-A[0])*ub[1]-(B[1]-A[1])*ub[0])/D; return [A[0]+ua[0]*t,A[1]+ua[1]*t]}; const k=c(A,B,[p.a.ux,p.a.uy],[q.a.ux,q.a.uy]); for(let i=0;i<=14;i++){const t=i/14,u=1-t; o.push([u*u*A[0]+2*u*t*k[0]+t*t*B[0],u*u*A[1]+2*u*t*k[1]+t*t*B[1]])} return o};
    const e1=mix(p.R,q.L),e2=mix(p.L,q.R),w1=mix(p.WR,q.WL),w2=mix(p.WL,q.WR); j.pave=area(e1,e2); if(anyW) j.walk=area(w1,w2); const a=p.a,b=q.a; const c1=a.e==='a'?a.s.cbF:a.s.cbB,c2=a.e==='a'?a.s.cbB:a.s.cbF; if(a.sr||b.sl||c1) j.curb.push({p:line(e1),c:c1?CURBS[c1]:cc,w:c1?.34:cwid}); if(a.sl||b.sr||c2) j.curb.push({p:line(e2),c:c2?CURBS[c2]:cc,w:c2?.34:cwid});
    j.lines=[]; if(PAINT.has(j.sf)&&!a.s.dw&&!b.s.dw&&a.s.b&&b.s.b&&a.s.f&&b.s.f){ const ga=G.get(a.id),gb=G.get(b.id),qa=along(ga.m,a.e==='a'?ga.s0:ga.s1),qb=along(gb.m,b.e==='a'?gb.s0:gb.s1); const l=o=>mix(off(qa,ga.h.c+(a.e==='a'?o:-o)),off(qb,gb.h.c+(b.e==='a'?-o:o))); const c=a.s.ctr; if(c==='double'||c==='turn'||c==='median'){const o=Math.max(.13,ga.h.ctr/2); j.lines.push({p:line(l(o)),c:Y,w:.12},{p:line(l(-o)),c:Y,w:.12})} else if(c==='dash'||c==='solid') j.lines.push({p:line(l(0)),c:Y,w:.13,dash:c==='dash'?[3,6]:null});
      const m=Math.min(a.e==='a'?a.s.f:a.s.b,b.e==='a'?b.s.b:b.s.f),m2=Math.min(a.e==='a'?a.s.b:a.s.f,b.e==='a'?b.s.f:b.s.b); for(let i=1;i<m;i++) j.lines.push({p:line(l(ga.h.ctr/2+i*a.s.lw)),c:WH,w:.12,dash:[3,9]}); for(let i=1;i<m2;i++) j.lines.push({p:line(l(-ga.h.ctr/2-i*a.s.lw)),c:WH,w:.12,dash:[3,9]}) }
    return }
  const shape=w=>{const p=new Path2D(); P.forEach((q,i)=>{const nx=P[(i+1)%P.length],R=w?q.WR:q.R,L=w?nx.WL:nx.L; if(!i) p.moveTo(...(w?q.WL:q.L)); p.lineTo(...R); const x=j.X[i]; if(x) p.quadraticCurveTo(w?x[2]:x[0],w?x[3]:x[1],L[0],L[1]); else p.lineTo(L[0],L[1])}); p.closePath(); return p};
  if(j.kind==='round'){ const p=j.pave=new Path2D(); p.arc(N.x,N.y,j.R,0,7); for(const q of P){ const u=q.a,c=[N.x+u.ux*j.R*.72,N.y+u.uy*j.R*.72],r=[c[0]-u.uy*u.wr*1.25,c[1]+u.ux*u.wr*1.25],l=[c[0]+u.uy*u.wl*1.25,c[1]-u.ux*u.wl*1.25]; p.moveTo(...q.L); p.lineTo(...q.R); p.lineTo(...r); p.lineTo(...l); p.closePath() }
    if(anyW){j.walk=new Path2D(); const w=Math.max(...j.A.map(a=>Math.max(a.sr,a.sl))); j.walk.arc(N.x,N.y,j.R+w,0,7); for(const q of P){const u=q.a,c=[N.x+u.ux*j.R*.8,N.y+u.uy*j.R*.8],a=(u.wr*1.25+u.sr),b=(u.wl*1.25+u.sl); if(!u.sr&&!u.sl) continue; j.walk.moveTo(...q.WL);j.walk.lineTo(...q.WR);j.walk.lineTo(c[0]-u.uy*a,c[1]+u.ux*a);j.walk.lineTo(c[0]+u.uy*b,c[1]-u.ux*b);j.walk.closePath()} j.r=Math.max(j.r,j.R+w)} j.isl=new Path2D(); j.isl.arc(N.x,N.y,j.R-j.ring,0,7); j.curb.push({p:j.isl,c:'#c9c5ba',w:.3}); j.lines=[]; for(let i=1;i<j.lanes;i++){const c=new Path2D(); c.arc(N.x,N.y,j.R-j.ring+i*4.6,0,7); j.lines.push({p:c,c:WH,w:.12,dash:[3,6]})} return }
  j.pave=shape(0); if(anyW) j.walk=shape(1); j.lines=[]; P.forEach((q,i)=>{const nx=P[(i+1)%P.length],x=j.X[i]; if(!(q.a.sr||nx.a.sl||N.cc)) return; const c=new Path2D(); c.moveTo(...q.R); x?c.quadraticCurveTo(x[0],x[1],...nx.L):c.lineTo(...nx.L); j.curb.push({p:c,c:cc,w:cwid})});
}
// ---- drawing
function arrow(c,t){ c.beginPath(); c.lineWidth=.2; const hd=(x,y,a)=>{c.save();c.translate(x,y);c.rotate(a);c.moveTo(.75,0);c.lineTo(-.15,.42);c.lineTo(-.15,-.42);c.closePath();c.restore()}; c.rect(-1.6,-.09,t.includes('T')?3:1.9,.18); if(t.includes('T')) hd(1.4,0,0); if(t.includes('L')){c.rect(.12,-.75,.18,.75);hd(.21,-.7,-Math.PI/2)} if(t.includes('R')){c.rect(.12,0,.18,.75);hd(.21,.7,Math.PI/2)} if(t.includes('U')){c.rect(.12,-.9,.18,.9);c.rect(-.7,-.9,.9,.18);hd(-.7,-.81,Math.PI)} c.fill() }
export function draw(ctx,z,V,lv){
  const vis=b=>b[2]>V[0]&&b[0]<V[2]&&b[3]>V[1]&&b[1]<V[3]; const g=[],j=[]; for(const [id,q] of G) if(q.lv===lv&&vis(q.bb)) g.push([q,sg(id)]); for(const q of J.values()) if(q.lv===lv&&q.x+q.r>V[0]&&q.x-q.r<V[2]&&q.y+q.r>V[1]&&q.y-q.r<V[3]) j.push(q); if(!g.length&&!j.length) return;
  if(lv){ ctx.save(); ctx.shadowColor='rgba(0,0,0,.5)'; ctx.shadowBlur=2.2*z*(ctx.dpr||1); ctx.shadowOffsetX=ctx.shadowOffsetY=2.4*z*(ctx.dpr||1); ctx.fillStyle='#77746c'; for(const [q] of g) ctx.fill(q.walk||q.pave); for(const q of j) if(q.pave) ctx.fill(q.walk||q.pave); ctx.restore() }
  ctx.lineJoin='round'; if(z>.25){ ctx.fillStyle=fill(ctx,'t22',z); for(const q of j) if(q.walk) ctx.fill(q.walk); for(const [q] of g) if(q.walk) ctx.fill(q.walk) }
  // pavement: minor first so that wider streets cover the joins
  for(const q of j) if(q.pave){ctx.fillStyle=fill(ctx,q.sf,z);ctx.fill(q.pave)} for(const [q,s] of g){ctx.fillStyle=fill(ctx,s.sf,z);ctx.fill(q.pave); if(z<4){ctx.strokeStyle=ctx.fillStyle;ctx.lineWidth=Math.min(1.2/z,1);ctx.stroke(q.pave)}}
  if(z>.5){ for(const [q,s] of g){ if(s.foot||s.sf==='t22') continue; ctx.strokeStyle='rgba(18,16,14,.075)'; ctx.lineWidth=s.lw*.62; for(const w of q.wear) ctx.stroke(w); ctx.strokeStyle='rgba(12,10,8,.07)'; ctx.lineWidth=.5; for(const w of q.wear) ctx.stroke(w) } }
  if(z>.7){ for(const q of j) for(const c of q.curb){ctx.strokeStyle=c.c;ctx.lineWidth=c.w;ctx.stroke(c.p)} for(const [q] of g) for(const c of q.curb){ctx.strokeStyle=c.c;ctx.lineWidth=c.w;ctx.stroke(c.p)} }
  for(const [q] of g) if(q.med){ctx.strokeStyle='#c4c0b5';ctx.lineWidth=.35;ctx.stroke(q.med);ctx.fillStyle=fill(ctx,'t02',z);ctx.fill(q.med); if(z>1.2){ctx.strokeStyle=Y;ctx.lineWidth=.12;for(const l of q.medL)ctx.stroke(l)}} for(const q of j) if(q.isl){ctx.fillStyle=fill(ctx,'t01',z);ctx.fill(q.isl)}
  if(z>1){ ctx.globalAlpha=Math.min(.9,(z-1)*.6+.25); const L=l=>{ctx.strokeStyle=l.c;ctx.lineWidth=l.w;ctx.setLineDash(l.dash||[]);ctx.stroke(l.p)}; for(const [q] of g) for(const l of q.lines) L(l); for(const q of j) for(const l of q.lines||[]) L(l); ctx.setLineDash([]);
    if(z>3) for(const [q] of g){ ctx.fillStyle=WH; for(const a of q.arrows){ctx.save();ctx.translate(...a.p);ctx.rotate(a.an);arrow(ctx,a.t);ctx.restore()} for(const a of q.marks){ctx.save();ctx.translate(...a.p);ctx.rotate(a.an);ctx.strokeStyle=WH;ctx.lineWidth=.1;ctx.beginPath();ctx.arc(-.5,0,.32,0,7);ctx.moveTo(.82,0);ctx.arc(.5,0,.32,0,7);ctx.moveTo(-.5,0);ctx.lineTo(0,-.2);ctx.lineTo(.4,-.2);ctx.lineTo(.5,0);ctx.stroke();ctx.restore()} } ctx.globalAlpha=1 }
  if(lv&&z>.6) for(const [q] of g){ctx.strokeStyle='#d7d3c8';ctx.lineWidth=.45;ctx.stroke(line(q.WL));ctx.stroke(line(q.WR))}
}
export function names(ctx,z,V,to){ if(z<.35) return; const seen=[]; for(const [id,q] of G){const s=sg(id); if(!s?.n||q.m.L*z<70) continue; const p=along(q.m,q.m.L/2); if(p.x<V[0]||p.x>V[2]||p.y<V[1]||p.y>V[3]) continue; if(seen.some(o=>o[0]===s.n&&Math.hypot(o[1]-p.x,o[2]-p.y)*z<260)) continue; seen.push([s.n,p.x,p.y]); let a=Math.atan2(p.uy,p.ux); if(Math.abs(a)>Math.PI/2) a+=Math.PI; const [x,y]=to(p.x,p.y); ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.font='700 13px Overpass,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineWidth=4;ctx.strokeStyle='rgba(0,40,28,.85)';ctx.lineJoin='round';ctx.strokeText(s.n,0,1);ctx.fillStyle='#fff';ctx.fillText(s.n,0,1);ctx.restore() } }
// ---- picking and editing
export function hitSeg(x,y,pad=0){ let b=null,bd=1e9; for(const [id,g] of G){ const q=g.bb; if(x<q[0]-pad||x>q[2]+pad||y<q[1]-pad||y>q[3]+pad) continue; const r=project(id,x,y),w=r.o>0?g.R(r.d)+sg(id).swF:sg(id).swB-g.L(r.d); const e=Math.abs(r.o)-w; if(e<pad&&(e<=0?-1e4*(g.lv+1)+Math.abs(r.o):e)<bd){bd=e<=0?-1e4*(g.lv+1)+Math.abs(r.o):e;b={id,...r}} } return b }
export function project(id,x,y){ const m=G.get(id).m; let bd=1e18,o={d:0,o:0}; for(let i=1;i<m.p.length;i++){const a=m.p[i-1],b=m.p[i],dx=b[0]-a[0],dy=b[1]-a[1],l2=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/l2)),px=a[0]+dx*t,py=a[1]+dy*t,q=(x-px)**2+(y-py)**2; if(q<bd){bd=q;const l=Math.sqrt(l2),c=(dx*(y-py)-dy*(x-px))/l; o={d:m.s[i-1]+l*t,o:Math.sign(c)*Math.sqrt(q),x:px,y:py,L:m.L}}} return o }
export function hitNode(x,y,r){ let b=null,bd=r; for(const n of S.D.nodes.values()){const d=Math.hypot(n.x-x,n.y-y); if(d<bd){bd=d;b=n.id}} return b }
const nodeAt=(x,y)=>S.put('nodes',{id:S.uid('n'),x:+x.toFixed(2),y:+y.toFixed(2)}).id;
const sub=(P,t0,t1)=>{const L=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t],B=(t)=>L(L(P[0],P[1],t),L(P[1],P[2],t),t); const a=B(t0),b=B(t1),c=L(L(P[0],P[1],t0),L(P[1],P[2],t0),t1); return [a,c,b]};
export function split(id,d,nid){ update(); const s=sg(id),g=G.get(id),m=g.m; d=Math.max(0,Math.min(m.L,d)); const q=along(m,d),n=nid||nodeAt(q.x,q.y),f=d/m.L; let t=f; if(s.c){let i=1;while(i<m.s.length-1&&m.s[i]<d)i++; t=(i-1+(d-m.s[i-1])/(m.s[i]-m.s[i-1]||1))/(m.p.length-1)}
  const A=nd(s.na),B=nd(s.nb),P=s.c&&[[A.x,A.y],s.c,[B.x,B.y]]; const cp=(a,b)=>(s.cp||[]).map(c=>({...c,a:Math.max(0,(c.a-a)/(b-a)),b:Math.min(1,(c.b-a)/(b-a))})).filter(c=>c.b>c.a+.001);
  const one=(id,na,nb,t0,t1,f0,f1,k)=>{const v={...s,id,na,nb}; if(P) v.c=sub(P,t0,t1)[1].map(x=>+x.toFixed(2)); const c=cp(f0,f1); c.length?v.cp=c:delete v.cp; for(const w of ['pk','tn']){ if(s[w]?.[k]) v[w]={[k]:s[w][k]}; else delete v[w]} return v};
  const x=one(id,s.na,n,0,t,0,f,'a'),y=one(S.uid('s'),n,s.nb,t,1,f,1,'b'); if(s.d) delete y.d; S.put('segs',x); S.put('segs',y); update(); return n }
// put a point here: reuse a near one, or split the street under it
export function pointAt(x,y,r,lv=0){ const n=hitNode(x,y,r); if(n) return n; const h=hitSeg(x,y,0); if(h&&(sg(h.id).lv||0)===lv&&Math.abs(h.o)<Math.max(r,width(sg(h.id))/2)){ if(h.d<4) return sg(h.id).na; if(h.L-h.d<4) return sg(h.id).nb; return split(h.id,h.d) } return nodeAt(x,y) }
const cross=(a,b,c,d)=>{const rx=b[0]-a[0],ry=b[1]-a[1],sx=d[0]-c[0],sy=d[1]-c[1],D=rx*sy-ry*sx; if(Math.abs(D)<1e-9) return null; const t=((c[0]-a[0])*sy-(c[1]-a[1])*sx)/D,u=((c[0]-a[0])*ry-(c[1]-a[1])*rx)/D; return t>=0&&t<=1&&u>=0&&u<=1?[t,u]:null};
// where this stretch crosses others on the same level, make a real intersection
export function joinCrossings(id){ let todo=[id],guard=0; while(todo.length&&guard++<200){ update(); const me=todo.pop(),s=sg(me); if(!s) continue; const g=G.get(me); if(!g) continue; const M=g.m; let hit=null;
    for(const [o,h] of G){ if(o===me) continue; const t=sg(o); if((t.lv||0)!==(s.lv||0)) continue; if(h.bb[0]>g.bb[2]||h.bb[2]<g.bb[0]||h.bb[1]>g.bb[3]||h.bb[3]<g.bb[1]) continue; const share=[t.na,t.nb].filter(n=>n===s.na||n===s.nb);
      for(let i=1;i<M.p.length&&!hit;i++)for(let k=1;k<h.m.p.length;k++){const x=cross(M.p[i-1],M.p[i],h.m.p[k-1],h.m.p[k]); if(!x) continue; const d=M.s[i-1]+x[0]*(M.s[i]-M.s[i-1]),e=h.m.s[k-1]+x[1]*(h.m.s[k]-h.m.s[k-1]); const px=M.p[i-1][0]+(M.p[i][0]-M.p[i-1][0])*x[0],py=M.p[i-1][1]+(M.p[i][1]-M.p[i-1][1])*x[0]; if(share.some(n=>Math.hypot(nd(n).x-px,nd(n).y-py)<3)) continue; hit={o,d,e};break} if(hit) break }
    if(!hit) continue; const t=sg(hit.o),hm=G.get(hit.o).m; let n=hit.e<3?t.na:hm.L-hit.e<3?t.nb:split(hit.o,hit.e); if(hit.d<3){merge(s.na,n);todo.push(me)} else if(M.L-hit.d<3){merge(s.nb,n);todo.push(me)} else { const had=new Set(S.D.segs.keys()); split(me,hit.d,n); for(const q of S.D.segs.keys()) if(!had.has(q)) todo.push(q); todo.push(me) } } update() }
export function merge(from,to){ if(from===to||!nd(from)) return; for(const i of [...(adj.get(from)||[])]){const s=sg(i),v={...s}; if(v.na===from)v.na=to; if(v.nb===from)v.nb=to; v.na===v.nb?S.del('segs',i):S.put('segs',v)} S.del('nodes',from) }
export function removeSeg(id){ const s=sg(id); if(!s) return; S.del('segs',id); for(const n of [s.na,s.nb]) if(!adj.get(n)) S.del('nodes',n) }
export function removeNode(n){ const L=[...(adj.get(n)||[])]; if(L.length===2){ const [p,q]=L.map(sg),N=nd(n),pe=p.na===n?'a':'b',qe=q.na===n?'a':'b',far=qe==='a'?q.nb:q.na; const other=pe==='a'?p.nb:p.na; if(far!==other){ const v={...p,['n'+pe]:far}; const A=nd(other),B=nd(far),dx=B.x-A.x,dy=B.y-A.y,o=Math.abs((N.x-A.x)*dy-(N.y-A.y)*dx)/(Math.hypot(dx,dy)||1); if(o>3) v.c=[+(2*N.x-(A.x+B.x)/2).toFixed(2),+(2*N.y-(A.y+B.y)/2).toFixed(2)]; else delete v.c; for(const w of ['pk','tn']) if(v[w]){v[w]={...v[w]};delete v[w][pe]} delete v.cp; S.del('segs',q.id); S.put('segs',v); S.del('nodes',n); return } } for(const i of L) removeSeg(i); if(nd(n)) S.del('nodes',n) }
// all stretches of the same street: same name, or straight on through simple joints
export function street(id){ const out=new Set([id]),q=[id],nm=sg(id).n; while(q.length){const s=sg(q.pop()); for(const e of ['a','b']){const j=J.get(s['n'+e]); if(!j) continue; const me=j.A.find(a=>a.id===s.id&&a.e===e); if(!me) continue; for(const a of j.A){ if(out.has(a.id)||a.s.dw!==s.dw) continue; const st=me.ux*a.ux+me.uy*a.uy<-.86||j.A.length===2; if(nm?a.s.n===nm:st){out.add(a.id);q.push(a.id)} }}} if(nm) for(const s of S.D.segs.values()) if(s.n===nm) out.add(s.id); return [...out] }
export const all=()=>G;
