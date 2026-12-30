// Star trails: rows of little stars on the road ahead (on the sidewalk when you walk). Getting there becomes part of the game.
// Also: treasure chests after a few full trails, and fixing a dead engine yourself.
import * as K from './game.js'; import * as L from './life.js'; import * as R from './roads.js'; import * as S from './data.js'; import * as GL from './gl.js'; import * as SND from './sound.js'; import * as FN from './fun.js'; import * as MN from './mini.js'; import {G,save} from './state.js';
const {P,U,T,own}=K,{F,tone,xp}=FN;
const D=(x,y)=>Math.hypot(x-P.x,y-P.y), rnd=a=>a[Math.random()*a.length|0], cl=(v,a,b)=>Math.max(a,Math.min(b,v));
const NEED=5; // full trails for a chest
const NOTE=[0,2,4,7,9,12,14,16,19];
let tr=null,gap=6,land=false,chest=null; const ups=[],made={};
export const test={get tr(){return tr},get chest(){return chest},go(){gap=0},land(){land=true}};

function star(){
  if(made.st)return GL.tex('fun_star'); made.st=1;
  const c=new OffscreenCanvas(128,128),x=c.getContext('2d');
  const path=(r,q)=>{ x.beginPath(); for(let i=0;i<10;i++){ const a=i*Math.PI/5-Math.PI/2,l=i%2?r*q:r; x.lineTo(64+Math.cos(a)*l,64+Math.sin(a)*l) } x.closePath() };
  x.lineJoin='round'; x.shadowColor='#ffd84a'; x.shadowBlur=16; x.fillStyle='#ffc22e'; path(44,.55); x.fill();
  x.shadowBlur=0; x.strokeStyle='#a86400'; x.lineWidth=5; x.stroke();
  const g=x.createLinearGradient(30,20,90,100); g.addColorStop(0,'#fff6c4'); g.addColorStop(.5,'#ffd23f'); g.addColorStop(1,'#ff9d1c'); x.fillStyle=g; path(40,.55); x.fill();
  GL.addTex('fun_star',c); return GL.tex('fun_star');
}
function box(open){
  const n=open?'fun_chest1':'fun_chest0'; if(made[n])return GL.tex(n); made[n]=1;
  const c=new OffscreenCanvas(128,128),x=c.getContext('2d');
  x.shadowColor='#000a'; x.shadowBlur=8; x.fillStyle='#6d3f1b'; x.beginPath(); x.roundRect(16,30,96,68,10); x.fill(); x.shadowBlur=0;
  for(let i=0;i<4;i++){ x.fillStyle=i%2?'#8a5226':'#7c4820'; x.fillRect(20,34+i*15,88,14) }
  if(open){ x.fillStyle='#2a1708'; x.fillRect(26,40,76,48); for(let i=0;i<40;i++){ x.fillStyle=i%3?'#ffcf3d':'#fff0a0'; x.beginPath(); x.arc(34+(i*37)%60,48+(i*23)%34,5,0,7); x.fill() } }
  x.fillStyle='#e2b03a'; x.fillRect(26,30,10,68); x.fillRect(92,30,10,68); x.fillRect(16,60,96,7);
  if(!open){ x.fillStyle='#f6d264'; x.beginPath(); x.roundRect(54,54,20,22,4); x.fill(); x.fillStyle='#3a2408'; x.beginPath(); x.arc(64,63,4,0,7); x.fill() }
  GL.addTex(n,c); return GL.tex(n);
}

// lay a row on the player's own side of the road, ahead of them, straight on through crossings
function lay(){
  const c=P.car,h=c?c.h:P.h,ux=Math.sin(h),uy=-Math.cos(h),foot=!c&&!P.sk,at=R.hitSeg(P.x,P.y,3); if(!at)return null;
  const q=R.along(R.geo(at.id).m,at.d); let id=at.id,f=q.ux*ux+q.uy*uy>0?1:-1,d0=at.d,left=foot?12:Math.max(36,(c?Math.abs(c.speed):6)*3.2);
  const n=foot?6:8,step=foot?2.4:c?6.5:4,wavy=!foot&&Math.random()<.45,lane=Math.random()*3|0,pts=[];
  for(let k=0;k<5&&pts.length<n;k++){
    const s=S.D.segs.get(id),g=R.geo(id),m=g.m,walk=f>0?s.swF:s.swB; if(foot?!walk:!(f>0?s.f:s.b))break;
    const lo=g.s0+1,hi=g.s1-1; let d=d0+f*left;
    while(pts.length<n&&(f>0?d<hi:d>lo)){
      if(f>0?d>lo:d<hi){ const r=R.along(m,d),half=f>0?g.R(d):g.L(d),w=wavy?Math.sin(pts.length*1.05)*.9:0,ln=foot?null:L.lanePos(id,f>0?'b':'a',f>0?d:m.L-d,Math.min(lane,(f>0?s.f:s.b)-1));
        const x=foot?r.x-r.uy*(half+walk*.5)*f:ln[0]-r.uy*w,y=foot?r.y+r.ux*(half+walk*.5)*f:ln[1]+r.ux*w; if(!K.blocked(x,y,.4))pts.push({x,y,on:1,t:pts.length*.35}) }
      d+=f*step }
    const end=R.along(m,f>0?m.L:0),ex=end.ux*f,ey=end.uy*f,node=f>0?s.nb:s.na; left=Math.max(0,f>0?d-m.L:-d);
    let best=null,bd=.75; for(const o of R.adj.get(node)||[]){ if(o===id)continue; const t=S.D.segs.get(o),mm=R.geo(o).m,F1=t.na===node?1:-1,b=R.along(mm,F1>0?0:mm.L),dot=(b.ux*ex+b.uy*ey)*F1; if(dot>bd){bd=dot;best=[o,F1,F1>0?0:mm.L]} }
    if(!best)break; [id,f,d0]=best;
  }
  return pts.length<n?null:{pts,n,got:0,foot,t:0};
}
function full(){
  const f=F(); f.trails=(f.trails||0)+1; const k=f.trails%NEED;
  [784,988,1319].forEach((q,i)=>tone(q,q,.22,{type:'triangle',v:.09,at:i*.07}));
  G.money+=5; xp(4); FN.stunt(25,'Star trail'); U.fillBoost?.(.3); if(!k)land=true;
  U.pop?.('Full trail!',k?`+$5. ${k} of ${NEED} for a chest`:'A chest is landing!');
}
function drop(){
  for(let i=0;i<40;i++){ const a=Math.random()*6.28,r=4.5+Math.random()*(4+i*.6),x=P.x+Math.cos(a)*r,y=P.y+Math.sin(a)*r;
    if(K.dry(x,y)&&!K.blocked(x,y,.8)&&!R.hitSeg(x,y,0)){ chest={x,y,t:0,op:0}; land=false; tone(180,60,.25,{type:'triangle',v:.2,at:.4}); U.say('A treasure chest! '+(P.car?'Stop, get out':'Go over')+' and open it.'); return } }
}
const PRIZE=[
  ()=>{ const m=30+(Math.random()*6|0)*10; K.money(m,'Treasure chest'); return `Gold coins! You got $${m}.` },
  ()=>{ xp(20,'Treasure'); return 'It is full of stars! 20 of them, all for you.' },
  ()=>{ G.food=100; G.energy=Math.max(G.energy,90); return 'A picnic: sandwiches, grapes, and a cake with a cherry. You are full, and full of energy.' },
  ()=>{ const c=own.find(q=>!q.sp.boat); if(c){ c.hp=100; c.dead=0; c.fuel=c.sp.tank; c.dirt=0 } K.store(); return 'A note: "I fixed, filled and washed your car while you were busy with boxes. You are welcome. Rosa"' },
  ()=>{ K.money(11,'Treasure chest'); return 'One sock, a very old potato, and $11. Somebody had a strange day.' }];
let last=-1;
function openChest(){
  chest.op=1; chest.t=0; FN.tada(); FN.confetti(40);
  let i=Math.random()*PRIZE.length|0; if(i===last)i=(i+1)%PRIZE.length; last=i; const s=PRIZE[i](); save(); setTimeout(()=>U.note('Treasure chest',s),500);
}
function fix(c){
  const ok=()=>{ c.hp=Math.max(c.hp,55); c.dead=0; if(P.car===c)c.on=true; K.store(); SND.startEngine?.(c.id,{x:c.x,y:c.y}); U.say('Cough... VROOM! It runs again. Rosa can do the rest at the repair shop.') };
  rnd([MN.GAMES.cyl,MN.GAMES.wires,MN.GAMES.bolts])(ok);
}
K.extra.push(add=>{
  if(P.in)return;
  if(chest&&!chest.op&&!P.car&&D(chest.x,chest.y)<2)add(-3,'Open the chest',openChest);
  const c=P.car||own.find(q=>q.dead&&D(q.x,q.y)<4);
  if(c?.dead&&!K.jobs.cur?.free&&Math.abs(c.speed||0)<.6)add(-6,'Fix the engine yourself',()=>fix(c));
});
FN.onTick(dt=>{
  for(let i=ups.length-1;i>=0;i--){ ups[i].t+=dt; if(ups[i].t>.35)ups.splice(i,1) }
  if(chest){ chest.t+=dt; if(chest.op&&chest.t>7||D(chest.x,chest.y)>160)chest=null }
  if(P.in||P.swim||K.jobs.cur?.free||P.car?.sp.boat){ tr=null; return }
  if(land&&!chest&&(!P.car||Math.abs(P.car.speed)<14))drop();
  if(!tr){ const v=P.car?Math.abs(P.car.speed):P.v; if(v>(P.car?4:1))gap-=dt; if(gap<=0){ tr=lay(); if(tr&&!G.flags.trail){ G.flags.trail=1; U.say('Stars! Collect the whole row.') } gap=tr?8+Math.random()*9:.8 } return }
  tr.t+=dt; let far=1e9;
  for(const q of tr.pts){ if(!q.on)continue; q.t+=dt; far=Math.min(far,D(q.x,q.y));
    if((P.car?K.edge2(P.car,q.x,q.y):D(q.x,q.y))<(P.car?.9:1.3)){ q.on=0; tr.got++; const h=523*2**((NOTE[tr.got]||0)/12); tone(h,h*1.01,.16,{type:'triangle',v:.1}); ups.push({x:q.x,y:q.y,t:0}); if(tr.got===tr.n){ tr=null; full(); return } } }
  if(far>(tr.foot?40:130)||tr.t>50)tr=null;
});
FN.onDraw(vis=>{
  if(P.view0)return;
  if(tr)for(const q of tr.pts)if(q.on&&vis(q,2)){ const s=(tr.foot?.8:1.35)+Math.sin(T.now*3+q.t*2)*.06; GL.part(GL.LAY.low,star(),q.x,q.y,s,s,Math.sin(T.now*1.6+q.x)*.25+K.cam.r,{sh:0,k:'st'}) }
  for(const q of ups){ const k=q.t/.35; GL.part(GL.LAY.tall,star(),q.x,q.y,1.4+k*1.8,1.4+k*1.8,k*2,{sh:0,k:'st',a:1-k}) }
  if(chest&&vis(chest,3)){ const fall=chest.op?0:Math.max(0,1-chest.t*2.2),s=1.5+fall*3,r=3.2+Math.sin(T.now*4)*.2,a=chest.op?cl(7-chest.t,0,1):1;
    GL.part(GL.LAY.low,GL.tex('fx_ring'),chest.x,chest.y,r,r,0,{sh:0,k:'cr',tint:[1,.85,.3],a:a*.9}); GL.part(GL.LAY.ppl,box(chest.op),chest.x,chest.y,s,s,0,{sh:.4,k:'cb',a}) }
});
const dots0=U.dots; U.dots=()=>chest&&!chest.op?[...(dots0?.()||[]),[chest.x,chest.y,'#ffcf3d',11,1]]:dots0?.()||[];
