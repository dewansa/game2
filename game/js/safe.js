// Safe places. Nobody ends up in the open sea, on an island without a boat or off the map, and a saved game that did is repaired when it loads.
import * as K from './game.js'; import * as W from './world.js'; import * as S from './data.js'; import * as R from './roads.js'; import * as GL from './gl.js'; import * as SH from './shop.js'; import * as SND from './sound.js'; import {G,O,save} from './state.js';
const {P,U,T,own}=K,C=4,ok=Number.isFinite; let M=null,N=0;
// every dry cell that is connected to the home by land, streets, bridges and piers
function build(){ N=Math.ceil(S.SIZE/C); M=new Uint8Array(N*N); const D=new Uint8Array(N*N); for(const [id,g] of R.all())for(let d=0;d<=g.m.L;d+=2){const q=R.along(g.m,d);for(let w=g.L(d)-1;w<=g.R(d)+1;w+=2)D[((q.y+q.ux*w)/C|0)*N+((q.x-q.uy*w)/C|0)]=1} const h=K.homeObj('home'),q=[(h.y/C|0)*N+(h.x/C|0)]; M[q[0]]=1; while(q.length){const c=q.pop(),x=c%N,y=c/N|0;for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const X=x+a,Y=y+b,i=Y*N+X;if(X<0||Y<0||X>=N||Y>=N||M[i])continue;if(D[i]||K.dry((X+.5)*C,(Y+.5)*C)){M[i]=1;q.push(i)}}} }
export const city=(x,y)=>{ if(!M)build(); return ok(x)&&ok(y)&&x>0&&y>0&&x<S.SIZE&&y<S.SIZE&&!!M[(y/C|0)*N+(x/C|0)] };
const off=(x,y)=>!ok(x)||!ok(y)||x<40||y<40||x>S.SIZE-40||y>S.SIZE-40;
const boat=(r=110)=>own.some(c=>c.sp.boat&&Math.hypot(c.x-P.x,c.y-P.y)<r);
// nearest free place to stand that is part of the city
export function spot(x,y,max=900){ if(off(x,y))return null; for(let r=0;r<max;r+=r<30?1.5:5)for(let i=0;i<(r?24:1);i++){const a=i*.2618+r,X=x+Math.cos(a)*r,Y=y+Math.sin(a)*r;if(city(X,Y)&&K.dry(X,Y)&&!K.blocked(X,Y,.5)){const h=R.hitSeg(X,Y,0);if(!h||h.o>R.geo(h.id).R(h.d)||h.o<R.geo(h.id).L(h.d))return [X,Y]}} return null }
// swimming far out or on an island, and no boat anywhere near
export const lost=()=>off(P.x,P.y)||!city(P.x,P.y)&&!boat()&&(!K.dry(P.x,P.y)?GL.shoreAt(P.x,P.y)<-14:true);
const homeSpot=()=>{const h=K.homeObj(G.home)||K.homeObj('home'),d=SH.doorOut(h);return spot(d[0],d[1],60)||d};
// called while a saved game is opened, before the first picture
U.repair=()=>{ let moved=0; for(const c of own){ if(!ok(c.h))c.h=0; if(c.sp.boat){ if(off(c.x,c.y)||GL.shoreAt(c.x,c.y)>6){const d=SH.dock(c.id,1590,1150);if(d){c.x=d.x;c.y=d.y;c.h=d.h;moved++}} } else if(off(c.x,c.y)||!city(c.x,c.y)){ const h=homeSpot(),q=K.curb(h[0],h[1],c.sp.len);c.x=q.x;c.y=q.y;c.h=q.h;moved++ } for(const k of ['fuel','hp','dirt'])if(!ok(c[k]))c[k]=k==='fuel'?c.sp.tank*.5:k==='hp'?80:0 }
  for(const [k,v] of [['money',0],['hp',100],['food',80],['energy',90],['t',150],['day',1]])if(!ok(G[k]))G[k]=v; if(lost()&&![...W.homes].some(h=>!h.locked&&Math.hypot(h.x-P.x,h.y-P.y)<45)){ [P.x,P.y]=homeSpot(); P.h=0;P.swim=false; U.fixed=1; } if(moved||U.fixed)K.store() };
U.shore=(x,y)=>spot(x,y);
// the free rescue boat
let t=0,told=0,is=false; export const help=()=>{ SND.play('ship.horn',{volume:.5}); U.fade(()=>{ const b=P.car; if(P.car)K.exitCar(true); K.jobs.stop?.('fainted'); if(b&&own.includes(b)){const d=SH.dock(b.id,b.x,b.y);if(d){b.x=d.x;b.y=d.y;b.h=d.h;b.vx=b.vy=b.w=0;P.x=d.x;P.y=d.y}} const q=spot(P.x,P.y)||homeSpot(); P.x=q[0];P.y=q[1];P.swim=false;P.v=0;P.sk=null;P.sit=null;K.cam.snap=1;is=false;told=0;K.store();U.note('Rescue boat','"Hop on! We bring you back to the city. It costs nothing. Next time, take a boat of your own."') },1100) };
export function tick(dt){ if((t-=dt)>0)return; t=.7; if(U.fixed&&!U.open?.()&&!P.busy){U.fixed=0;U.note('Welcome back','Your saved game was stuck in a place that you could not leave, so you start at home. Your money, your things and your progress are all still here.')} is=!P.in&&!P.busy&&!P.view0&&(P.car?P.car.sp.boat&&(P.car.fuel<=0||P.car.dead)&&GL.shoreAt(P.x,P.y)<-8:lost()); if(is&&!told){told=1;U.say(`${P.car?'Your boat does not run anymore.':'You are far from the city.'} ${O.touch?'Tap the button':'Press X'} to call the rescue boat. It is free.`)} if(!is)told=0 }
K.extra.push(add=>{ if(is)add(6,'Call the rescue boat',help) });
