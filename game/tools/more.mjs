// Run after map.mjs: adds the phone booths and leaf piles in more.json, and the skate spot, to map.json.
import fs from 'fs'; const d=new URL('.',import.meta.url).pathname,m=JSON.parse(fs.readFileSync(d+'../map.json')); m.objs=m.objs.filter(o=>!/^m\d+$/.test(o.id)); JSON.parse(fs.readFileSync(d+'more.json')).forEach((o,i)=>m.objs.push({id:'m'+i,...o}));
const slab=[566,1092,606,1116],path=[584.4,1067,587.6,1092],box=(id,b)=>({id,sp:'w',m:id==='sk1'?'t09':'t22',p:[[b[0],b[1]],[b[2],b[1]],[b[2],b[3]],[b[0],b[3]]],o:1});
m.areas=m.areas.filter(a=>!/^sk/.test(a.id)); m.areas.push(box('sk1',slab),box('sk2',path)); m.objs=m.objs.filter(o=>![slab,path].some(b=>/^[gps]/.test(o.k)&&o.x>b[0]-2.2&&o.x<b[2]+2.2&&o.y>b[1]-2&&o.y<b[3]+2.2&&!/^p16$/.test(o.k)));
[['p20',570.6,1117.6,180],['p20',579,1117.6,180],['p16',565,1091,0],['p16',607,1117,0]].forEach(([k,x,y,r],i)=>m.objs.push({id:'m9'+i,k,x,y,r}));
// ---------- three big streets from north to south (four lanes, traffic lights), in the space of the old curb parking; through roads that do not stop for lanes
import * as S from '../js/data.js'; import * as R from '../js/roads.js';
const BIG=s=>s.n==='1st Street'&&s.id!=='m4-g1'||s.n==='4th Street'||['w2-b1','b1-b3','b3-s2'].includes(s.id), THRU=['pA','pD','m3','m4','n1','g2','h2','k2','v2','v5','b3'];
if(!m.segs.some(s=>s.wide)){
  for(const s of m.segs)if(BIG(s))Object.assign(s,{f:2,b:2,ctr:'double',pkF:0,pkB:0,swF:1.9,swB:1.9,mph:30,tr:75,wide:1}); for(const s of m.segs)if(s.n==='Palm Road')s.tr=16; for(const n of m.nodes)if(THRU.includes(n.id))n.ctl='minor';
  for(const n of m.nodes)S.put('nodes',n); for(const s of m.segs)S.put('segs',s); R.update();
  for(const [id,dx] of [['o2gm',1.2],['o2gu',2.2],['o2gy',2.2]]){const o=m.objs.find(o=>o.id===id);if(o)o.x+=dx}
  const drop=new Set(),big=m.segs.filter(s=>s.wide); let mv=0;
  for(const o of m.objs){ if(o.k==='p17'||o.k==='p18'){drop.add(o);continue} if(/^[ch]/.test(o.k)||o.k==='p70')continue; for(const s of big){ const g=R.geo(s.id),q=R.project(s.id,o.x,o.y),a=Math.abs(q.o); if(a>8.7||q.d<g.s0-3||q.d>g.s1+3||q.d<=0||q.d>=g.m.L)continue; if(o.k[0]==='v'){if(o.park&&a<6.9)drop.add(o);continue} const w=/^g|p84/.test(o.k)?7.9:o.k==='p16'?7.25:Math.max(a,7.7); if(w>a+.05){const c=R.along(g.m,q.d),k=Math.sign(q.o);o.x=+(c.x-c.uy*w*k).toFixed(2);o.y=+(c.y+c.ux*w*k).toFixed(2);mv++} break } }
  m.objs=m.objs.filter(o=>!drop.has(o)); let n0=0; const rad=Math.PI/180;
  const on=(s,t,side,q0)=>{const g=R.geo(s),v=S.D.segs.get(s),q=R.along(g.m,t),w=side>0?g.R(t)+v.swF:-(g.L(t)-v.swB),o=side*(w+q0),n=[-q.uy*side,q.ux*side];return {x:q.x-q.uy*o,y:q.y+q.ux*o,r:Math.atan2(n[0],-n[1])/rad}},ob=(k,x,y,r,e={})=>m.objs.push({id:'s'+(n0++),k,x:+x.toFixed(2),y:+y.toFixed(2),r:+((r%360+360)%360).toFixed(1),...e});
  for(const n of S.D.nodes.values()){ const j=R.joint(n.id); if(!j||j.kind!=='cross')continue; for(const a of j.A){ if(!(a.e==='a'?a.s.b:a.s.f))continue; const g=R.geo(a.id),q=on(a.id,a.e==='a'?g.s0:g.s1,a.e==='a'?-1:1,a.s.swF?-a.s.swF+.5:.6); if(j.ctl==='signals')ob('p17',q.x,q.y,q.r+180,{sig:n.id,arm:a.id+':'+a.e}); else if(R.mustStop(a.id,a.e))ob('p18',q.x+a.ux,q.y+a.uy,Math.atan2(a.ux,-a.uy)/rad+180) } }
  const art=JSON.parse(fs.readFileSync(d+'../art.json')); for(const o of m.objs)if(/^[ch]/.test(o.k)&&art[o.k]?.pl)for(const [u,v] of art[o.k].pl){const c=Math.cos(o.r*rad),q=Math.sin(o.r*rad),x=o.x+u*c-v*q,y=o.y+u*q+v*c,h=R.hitSeg(x,y,-.15);if(h&&S.D.segs.get(h.id).wide)console.log('building on street',o.id,o.k,x|0,y|0,h.id)}
  console.log('big streets: moved',mv,'dropped',drop.size,'signs',n0);
}
// ---------- Capitan Avenue, the largest road: three lanes each way, the left one for turning only
if(!m.segs.some(s=>s.n==='Capitan Avenue'&&s.f===3)){
  const av=m.segs.filter(s=>s.n==='Capitan Avenue'); for(const s of av)Object.assign(s,{f:3,b:3,lw:3.2,med:2,swF:2.4,swB:2.4}); for(const n of m.nodes)S.put('nodes',n); for(const s of m.segs)S.put('segs',s); R.update(); let mv=0; const rad=Math.PI/180;
  for(const o of m.objs){ if(/^[chv]/.test(o.k)||o.k==='p17')continue; for(const s of av){const g=R.geo(s.id),q=R.project(s.id,o.x,o.y),a=Math.abs(q.o); if(a>12.9||q.d<=0||q.d>=g.m.L)continue; const w=a<9.8?(/^g|p84/.test(o.k)?11.6:11.1):Math.max(a,12.1); if(w>a+.05){const c=R.along(g.m,q.d),k=Math.sign(q.o)||1;o.x=+(c.x-c.uy*w*k).toFixed(2);o.y=+(c.y+c.ux*w*k).toFixed(2);mv++}break} }
  m.objs=m.objs.filter(o=>o.k!=='p17'); let n0=0; for(const n of S.D.nodes.values()){const j=R.joint(n.id); if(!j||j.kind!=='cross'||j.ctl!=='signals')continue; for(const a of j.A){ if(!(a.e==='a'?a.s.b:a.s.f))continue; const g=R.geo(a.id),t=a.e==='a'?g.s0:g.s1,q=R.along(g.m,t),k=a.e==='b'?1:-1,w=(k>0?g.R(t)+a.s.swF:-(g.L(t)-a.s.swB))-(a.s.swF?a.s.swF-.5:-.6); m.objs.push({id:'t'+n0++,k:'p17',x:+(q.x-q.uy*w*k).toFixed(2),y:+(q.y+q.ux*w*k).toFixed(2),r:+((Math.atan2(-q.uy*k,q.ux*k)/rad+360+180)%360).toFixed(1),sig:n.id,arm:a.id+':'+a.e})} }
  console.log('avenue: moved',mv,'signals',n0) }
fs.writeFileSync(d+'../map.json',JSON.stringify(m)); console.log(m.objs.length)
