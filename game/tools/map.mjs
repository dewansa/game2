// Builds the island of El Capitan: node tools/map.mjs  -> ../map.json
// Records use the map creator's fields (objs, areas, nodes, segs, zones), meters, y down, degrees clockwise.
import fs from 'node:fs'; import * as S from '../js/data.js'; import * as R from '../js/roads.js';
const dir=new URL('..',import.meta.url).pathname, art=JSON.parse(fs.readFileSync(dir+'art.json'));
let sd=20261230; const rnd=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296}, ri=(a,b)=>a+rnd()*(b-a), pick=a=>a[rnd()*a.length|0];
let uid=0; const id=p=>p+(++uid).toString(36);
const M={deep:0,river:1,shallow:2,lawn:3,grass:4,dry:5,tall:6,dirt:7,mud:8,crack:9,sand:10,wet:11,gravel:12,forest:13,rock:15,rock2:16,walk:17};
// ---------- streets
const P={ w0:[420,1040],w1:[560,1060],w2:[720,1060],w3:[880,1060],d1:[980,1060],d2:[1080,1060],d3:[1180,1060],d4:[1280,1060],e1:[1400,1080],e2:[1490,1110],
 s1:[560,1376],s2:[720,1404],s3:[880,1412],s4:[980,1412],s5:[1080,1412],s6:[1180,1410],s7:[1280,1400],s8:[1404,1360],
 p0:[408,1140],pA:[414,1200],pD:[434,1285],p2:[472,1344],pB:[606,1200],pC:[606,1285],
 b1:[720,1180],b2:[880,1180],b3:[720,1300],b4:[880,1300],
 g1:[880,960],g2:[980,960],g3:[1080,960],g4:[1180,960],g5:[1280,960],
 h1:[980,1180],h2:[1080,1180],h3:[1180,1180],h4:[1280,1180], k1:[980,1300],k2:[1080,1300],k3:[1180,1300],k4:[1280,1300],
 x1:[436,930],m2:[560,860],m3:[720,860],m4:[880,860],n1:[560,960],n2:[720,960],
 v2:[960,760],v3:[1080,716],v4:[1180,760],v5:[1200,860],
 f1:[536,760],f2:[680,676],f3:[830,672],
 r1:[1320,820],r2:[1440,740],r3:[1556,700],r4:[1510,860],r5:[1494,990],
 i1:[1400,1190],i2:[1400,1290],i3:[1500,1200],i4:[1512,1300] };
for(const k in P) S.put('nodes',{id:k,x:P[k][0],y:P[k][1]});
const T={ av:{f:2,b:2,ctr:'median',med:3,mph:35,swF:3,swB:3,tr:80}, city:{ctr:'double',pkF:1,pkB:1,swF:3,swB:3,mph:25,tr:45}, two:{ctr:'dash',swF:2.4,swB:2.4,mph:30,tr:45}, res:{ctr:'none',pkF:1,pkB:1,swF:2,swB:2,mph:25,tr:18}, ctry:{ctr:'double',sf:'t09',swF:0,swB:0,mph:45,tr:28}, park:{ctr:'none',sf:'t09',swF:0,swB:0,lw:3.1,mph:15,tr:6}, ind:{ctr:'dash',sf:'t09',swF:2,swB:2,lw:3.7,mph:30,tr:35}, lane:{ctr:'none',sf:'t09',swF:0,swB:0,lw:3,mph:20,tr:4} };
const seg=(a,b,t,n,c,o)=>S.put('segs',{...R.DEF,...T[t],...o,id:a+'-'+b,na:a,nb:b,n,...(c?{c}:{})});
const chain=(L,t,n,o)=>{const q=L.split(' ');for(let i=1;i<q.length;i++)seg(q[i-1],q[i],t,n,null,o)};
chain('w0 w1 w2 w3 d1 d2 d3 d4 e1 e2','av','Capitan Avenue'); chain('s1 s2 s3 s4 s5 s6 s7 s8','av','Ocean Drive');
chain('w3 b2 b4 s3','city','1st Street'); seg('g1','w3','city','1st Street'); chain('g2 d1 h1 k1 s4','city','2nd Street'); chain('g3 d2 h2','city','3rd Street'); chain('k2 s5','city','3rd Street'); chain('g4 d3 h3 k3 s6','city','4th Street'); chain('g5 d4 h4 k4 s7','city','5th Street');
chain('g1 g2 g3 g4 g5','city','Bank Street'); chain('b2 h1 h2 h3 h4','city','Park Street'); chain('b4 k1 k2 k3 k4','city','Palm Street');
seg('w0','p0','two','Palm Road'); seg('p0','pA','two','Palm Road'); seg('pA','pD','two','Palm Road',[418,1246]); seg('pD','p2','two','Palm Road',[446,1322]); seg('p2','s1','two','Palm Road',[505,1364]);
chain('pA pB pC pD','park','Palm Court'); seg('pB','b1','two','Shell Road'); chain('b1 b2','two','Shell Road'); chain('b3 b4','res','Pelican Street'); chain('w2 b1 b3 s2','two','Orchard Street');
seg('w0','x1','ctry','Farm Road'); seg('x1','m2','ctry','Farm Road',[446,868]); chain('m2 m3 m4','res','Maple Street'); chain('n1 n2 g1','res','Cedar Street'); chain('m2 n1 w1','two','Elm Street'); chain('m3 n2 w2','res','Orchard Street'); chain('m4 g1','two','1st Street');
seg('m2','f1','ctry','Farm Road'); seg('f1','f2','ctry','Farm Road',[560,690]); seg('f2','f3','ctry','Farm Road'); seg('f3','v2','ctry','Farm Road',[910,690]);
seg('m4','v2','two','Vista Drive',[886,790]); seg('v2','v3','two','Vista Drive',[1010,716]); seg('v3','v4','two','Vista Drive',[1150,716]); seg('v4','v5','two','Vista Drive',[1200,800]); seg('v5','g4','two','Vista Drive',[1200,920]);
seg('v5','r1','ctry','Lake Road',[1250,846]); seg('r1','r2','ctry','Lake Road',[1380,780]); seg('r2','r3','ctry','Lighthouse Road',[1500,704]); seg('r2','r4','ctry','Lake Road',[1500,780]); seg('r4','r5','ctry','Lake Road',[1524,930]); seg('r5','e2','ctry','Lake Road');
chain('e1 i1 i2 s8','ind','Harbor Street'); seg('h4','i1','ind','Dock Street'); seg('i1','i3','ind','Dock Street'); seg('k4','i2','ind','Cannery Road'); seg('i2','i4','ind','Cannery Road'); seg('e2','i3','ind','Marina Way'); seg('i3','i4','ind','Marina Way');
S.D.nodes.get('r3').cul=1; S.D.nodes.get('r3').r=12;
R.update();
// ---------- ground
const spline=(p,n=14)=>{const o=[],L=p.length;for(let i=0;i<L;i++){const a=p[(i-1+L)%L],b=p[i],c=p[(i+1)%L],d=p[(i+2)%L];for(let k=0;k<n;k++){const t=k/n,f=j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t);o.push([f(0),f(1)])}}return o};
const coast=spline([[322,1010],[338,880],[400,760],[470,660],[620,592],[800,572],[960,600],[1080,592],[1200,630],[1310,680],[1410,640],[1540,596],[1634,640],[1628,740],[1590,860],[1586,980],[1560,1070],[1552,1150],[1566,1250],[1580,1350],[1500,1440],[1380,1490],[1280,1530],[1140,1546],[980,1548],[820,1540],[680,1510],[540,1474],[420,1420],[346,1320],[316,1180]]);
const key=spline([[1716,1470],[1752,1430],[1810,1436],[1846,1490],[1826,1552],[1766,1576],[1718,1536]]);
const lake=spline([[1300,900],[1340,872],[1400,866],[1444,896],[1450,946],[1410,984],[1350,982],[1306,950]]);
const dist=(p,x,y)=>{let m=1e9;for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length],dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)));m=Math.min(m,Math.hypot(x-a[0]-dx*t,y-a[1]-dy*t))}return m*(S.inside(p,x,y)?1:-1)};
const box=(x,y,a,b,c,d)=>x>a&&x<c&&y>b&&y<d;
const hh=(x,y)=>{const v=Math.sin(x*127.1+y*311.7)*43758.5453;return v-Math.floor(v)},vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (hh(i,j)*(1-f)+hh(i+1,j)*f)*(1-g)+(hh(i,j+1)*(1-f)+hh(i+1,j+1)*f)*g},fb=(x,y)=>vn(x,y)*.6+vn(x*2.1+5,y*2.1)*.28+vn(x*4.7,y*4.7+9)*.12;
for(let j=0;j<S.N;j++)for(let i=0;i<S.N;i++){ const X0=i*2+1,Y0=j*2+1; let x=X0,y=Y0; let m=0; const dk=box(x,y,1660,1380,1900,1630)?dist(key,x,y):-999, d=box(x,y,270,540,1680,1590)?dist(coast,x,y):-999;
  if(d>0){ m=M.grass; const south=y>1380&&x>480&&x<1420, bw=south?Math.min(62,20+(y-1380)*.5+(x>760&&x<1330?22:0)):x<400?16:y<700?8:9; const rocky=(x>1480&&y<860)||(y<640&&x<900);
    if(d<bw) m=d<5?(rocky?M.rock:M.wet):rocky?M.rock:M.sand;
    else { const city=X0>870&&X0<1290&&Y0>950&&Y0<1424; if(!city){x+=(fb(X0*.012,Y0*.012)-.5)*78;y+=(fb(X0*.012+40,Y0*.012+7)-.5)*78} if(box(x,y,402,1130,640,1360)) m=M.dry; if(city) m=M.walk; if(box(x,y,988,1190,1172,1291)) m=M.lawn; if(Y0>1424&&x>860&&x<1300) m=M.lawn;
      if(y<820&&x<880&&y>600){ m=M.dry; if(box(X0,Y0,590,740,700,830)||box(X0,Y0,724,700,850,800)) m=M.dirt } if(X0>1290&&x<1550&&y>1130) m=M.gravel; if(x>1216&&y<1040&&y>760&&x<1560&&!city&&fb(X0*.03+3,Y0*.03)>.4) m=M.forest; if(y<790&&x>900&&x<1240) m=M.lawn; if(box(x,y,440,866,556,1040)) m=M.tall }
    const dl=box(X0,Y0,1270,840,1480,1010)?dist(lake,X0,Y0):-999; if(dl>0) m=dl>1?M.river:M.river; else if(dl>-5) m=M.wet; else if(dl>-12) m=M.grass }
  if(dk>0) m=dk<4?M.wet:dk<18?M.sand:M.grass;
  S.ground[j*S.N+i]=m }
// ---------- placing things
const occ=[]; const objs=[],areas=[]; const rad=Math.PI/180;
const loc=(o,x,y)=>{const c=Math.cos(o.r*rad),s=Math.sin(o.r*rad);return [o.x+x*c-y*s,o.y+x*s+y*c]};
const ob=(k,x,y,r=0,o={})=>{ if(!art[k]) {console.log('no art',k);} const v={id:id('o'),k,x:+x.toFixed(2),y:+y.toFixed(2),r:+((r%360+360)%360).toFixed(1),...o}; objs.push(v); return v};
const bb=k=>{const a=art[k],p=a.pl||[[-a.w/2+a.cx,-a.h/2+a.cy],[a.w/2+a.cx,a.h/2+a.cy]];return [Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1]))]};
const take=(o,b,pad=1)=>{const [x,y]=loc(o,(b[0]+b[2])/2,(b[1]+b[3])/2);occ.push({x,y,r:o.r*rad,w:(b[2]-b[0])/2+pad,h:(b[3]-b[1])/2+pad,k:o.k,id:o.id})};
const hitOcc=(x,y,r)=>occ.find(q=>{const c=Math.cos(q.r),s=Math.sin(q.r),dx=x-q.x,dy=y-q.y,u=Math.abs(dx*c+dy*s)-q.w,v=Math.abs(-dx*s+dy*c)-q.h;return Math.hypot(Math.max(u,0),Math.max(v,0))<r});
const free=(x,y,r)=>!hitOcc(x,y,r)&&!R.hitSeg(x,y,r)&&!S.D.nodes.values().some?.(()=>0);
const nearNode=(x,y,r)=>{for(const n of S.D.nodes.values())if(Math.hypot(n.x-x,n.y-y)<r)return true;return false};
const area=(m,p,o=1,x={})=>{const a={id:id('a'),sp:'w',m,p:p.map(q=>[+q[0].toFixed(2),+q[1].toFixed(2)]),o,...x};areas.push(a);return a};
const rect=(o,x0,y0,x1,y1)=>[loc(o,x0,y0),loc(o,x1,y0),loc(o,x1,y1),loc(o,x0,y1)];
// stand on a street: t along it (0..1), side 1 = right of travel, d = meters behind the sidewalk
const on=(s,t,side,d=0)=>{const g=R.geo(s),v=S.D.segs.get(s); if(!g) throw s; const q=R.along(g.m,g.m.L*t),w=side>0?g.R(g.m.L*t)+v.swF:-(g.L(g.m.L*t)-v.swB),o=side*(w+d);const n=[-q.uy*side,q.ux*side];return {x:q.x-q.uy*o,y:q.y+q.ux*o,n,r:Math.atan2(n[0],-n[1])/rad,w,ux:q.ux,uy:q.uy}};
// building with its front to the street
const front=(k,s,t,side,yard,o={})=>{const q=on(s,t,side,0),b=bb(k),d=yard+b[3];const v=ob(k,q.x+q.n[0]*d,q.y+q.n[1]*d,q.r,o);take(v,b);v._yard=yard;v._b=b;return v};
const CARS={cheap:['v15','v16','v20','v25','v01','v33','v23','v31','v45'],mid:['v16','v17','v29','v04','v24','v28','v23','v35','v13','v03'],lux:['v21','v26','v30','v07','v06','v22','v32'],old:['v18','v19','v12','v14','v32'],biz:['v35','v42','v43','v33']};
const car=(set,o,x,y,r=0,ex={})=>{const [X,Y]=loc(o,x,y);const v=ob(pick(CARS[set]||[set]),X,Y,o.r+r,{park:1,...ex});take(v,[-1,-2.6,1,2.6],.2);return v};
// parking lot in front of a building, w = half width, rows of stalls
const lot=(o,x0,x1,y0,y1,{set='mid',fill=.5,rows=1,drive=0,m='t05'}={})=>{ const a=area(m,rect(o,x0,y0,x1,y1),1); const l=[]; const W=2.7,D=5.2;
  for(let k=0;k<rows;k++){ const top=k%2===0, yb=top?y0+.4+(k>1?(k>>1)*17:0):y1-.4, ye=yb+(top?D:-D); for(let x=x0+.8;x<=x1-.8+.01;x+=W){ l.push([...loc(o,x,yb),...loc(o,x,ye)].map(z=>+z.toFixed(2))); if(x+W<=x1-.8+.01&&rnd()<fill) car(set,o,x+W/2+ri(-.12,.12),yb+(top?1:-1)*(D/2+ri(-.2,.3)),rnd()<.7?(top?0:180):(top?180:0)) } }
  a.l=l; const dw=drive; if(dw!==null) area(m,rect(o,dw-3.4,y1-.3,dw+3.4,y1+(o._yard-(y1-o._b[3]))+3.6),1); return a};
const put=(k,o,x,y,r=0,ex)=>{const [X,Y]=loc(o,x,y);const v=ob(k,X,Y,o.r+r,ex);const a=art[k]; occ.push({x:X,y:Y,r:v.r*rad,w:a.w/2,h:a.h/2,k});return v};
const hedge=(o,x0,y0,x1,y1,k='p08')=>{const a=loc(o,x0,y0),b=loc(o,x1,y1),L=Math.hypot(b[0]-a[0],b[1]-a[1]),s=k==='p12'?2.44:2.44,n=Math.max(1,Math.round(L/s)),an=Math.atan2(b[1]-a[1],b[0]-a[0])/rad;for(let i=0;i<n;i++){const t=(i+.5)/n;ob(k,a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,an,{sx:+(L/n/s).toFixed(3)})}};
const TREES=['g03','g04','g08','g06','g07','g05'];
// a house with driveway, path, tree, fence
const house=(k,s,t,side,o={},{yard=8,set='mid',dv=1,fence=0,trees=['g04','g03']}={})=>{ const h=front(k,s,t,side,yard,o),b=h._b,g=h._yard; const x=dv>0?b[2]+2.6:b[0]-2.6; if(dv){ area('t07',rect(h,x-1.7,b[3]-6,x+1.7,b[3]+g+2.6),1); occ.push({x:loc(h,x,b[3])[0],y:loc(h,x,b[3])[1],r:h.r*rad,w:2,h:9,k:'drive'}); if(!o.pr&&rnd()<.75) car(set,h,x,b[3]-1.5+ri(-1,1),rnd()<.7?0:180) }
  area('t22',rect(h,-.7,b[3]-.2,.7,b[3]+g+.2),1); put('p25',h,x-(dv>0?-2.4:2.4),b[3]+g-.6,0); if(rnd()<.8) put(pick(trees),h,(dv>0?-1:1)*(b[2]-b[0])*.33,b[3]+g*.5,ri(0,360),{s:+ri(.65,.9).toFixed(2)}); put(pick(['g10','g12','g13','g18']),h,ri(1.6,3),b[3]+1.4,ri(0,360)); put(pick(['g10','g12','g13']),h,-ri(1.6,3),b[3]+1.4,ri(0,360));
  const D=14; area('t02',[],1); areas.pop(); const back=b[1]-D; if(fence){ hedge(h,b[0]-5,b[1]-1,b[0]-5,back,'p10'); hedge(h,b[0]-5,back,b[2]+5,back,'p10'); hedge(h,b[2]+5,back,b[2]+5,b[1]-1,'p10') } occ.push({x:loc(h,(b[0]+b[2])/2,(back+b[1])/2)[0],y:loc(h,(b[0]+b[2])/2,(back+b[1])/2)[1],r:h.r*rad,w:(b[2]-b[0])/2+4,h:D/2,k:'yard'});
  const yard1=pick(['p65','p37','p34','p21','p36','p66','p57','']); if(yard1) ob(yard1,...loc(h,ri(b[0]+3,b[2]-3),b[1]-6),h.r+pick([0,90,180])); if(rnd()<.8) ob(pick(TREES),...loc(h,b[0]+ri(0,3),back+4),ri(0,360),{s:+ri(.7,1).toFixed(2)}); return h };
// ----- Palm Court: the trailer park
{ const row=(s,ts,side,mine)=>ts.forEach((t,i)=>{ const h=front('h01',s,t,side,5,i===mine?{id2:'home',use:'own',n:'Your trailer'}:{use:'npc'}),b=h._b; const x=b[2]+4.6; area('t13',rect(h,x-1.7,b[1]+5,x+1.7,b[3]+5.4),1);
    if(i!==mine) car('cheap',h,x,b[3]-3+ri(-1.5,1.5),rnd()<.6?0:180); else { const [X,Y]=loc(h,x,b[3]-1.5); ob('v01',X,Y,h.r+180,{who:'start'}); h.id='home' }
    hedge(h,b[2]+7.6,b[1],b[2]+7.6,b[3]+3.4,'p07'); hedge(h,b[0]-3,b[1]-3,b[2]+7.6,b[1]-3,'p07'); put('p25',h,x+2.2,b[3]+4.4); const e=pick([['p34',b[0]-1.6,2],['p39',b[2]+1.9,3],['p05',b[0]-1,4],['p24',b[0]-1.2,3],['p44',b[0]-1.2,0],['p51',b[2]+1.8,-3],['p45',b[0]-1.2,3]]); ob(e[0],...loc(h,e[1],e[2]),h.r+(i*37%90)); if(i===mine){ob('p01',...loc(h,b[2]+2,b[3]+1),h.r+4,{crate:1});ob('p42',...loc(h,b[0]-1.4,3),h.r+90)} ob('g01',...loc(h,b[0]-1.9,b[3]+2+ri(0,2)),ri(0,360),{s:+ri(.8,1.1).toFixed(2)}); ob('p14',...loc(h,b[2]+1.6,b[3]+2.4),h.r) });
  row('pA-pB',[.13,.25,.37,.49,.61,.73,.85],-1,3); row('pA-pB',[.16,.28,.40,.52,.64,.76],1); row('pC-pD',[.14,.27,.40,.53,.66,.79],-1); }
ob('p75',612,1212,90); ob('p15',392,1176,90,{tall:1}); ob('p56',516,1244,0); for(const [x,y,r] of [[513.5,1244,270],[518.5,1244,90],[516,1241,0]]) ob('p20',x,y,r);
// ----- Shoreline: small homes near the sea
for(const [k,s,t,side,o,x] of [['h03','b1-b2',.22,1,{pr:18000,use:'buy',n:'Shell Road cottage'}],['h03','b1-b2',.48,1],['h04','b1-b2',.75,1],['h04','b1-b2',.2,-1],['h02','b1-b2',.45,-1,{pr:7500,use:'buy',n:'Shell Road double-wide'}],['h03','b1-b2',.7,-1],
 ['h03','b3-b4',.2,-1],['h04','b3-b4',.45,-1,{pr:26000,use:'buy',n:'Pelican Street bungalow'}],['h03','b3-b4',.72,-1],['h05','b3-b4',.24,1],['h03','b3-b4',.52,1],['h04','b3-b4',.77,1],['h02','pB-b1',.42,-1],['h03','pB-b1',.72,-1]]) house(k,s,t,side,o||{},{set:'mid',yard:7,fence:rnd()<.5,trees:['g01','g02','g06','g04'],dv:k==='h04'?0:1});
// ----- Maple Heights
for(const [k,s,t,side,o] of [['h06','m2-m3',.24,1],['h05','m2-m3',.5,1,{pr:38000,use:'buy',n:'Maple Street ranch house'}],['h06','m2-m3',.76,1],['h08','m2-m3',.22,-1],['h06','m2-m3',.48,-1],['h04','m2-m3',.76,-1],
 ['h05','m3-m4',.26,1],['h08','m3-m4',.54,1,{pr:70000,use:'buy',n:'Maple Street Victorian'}],['h06','m3-m4',.8,1],['h06','m3-m4',.24,-1],['h05','m3-m4',.5,-1],['h08','m3-m4',.76,-1],
 ['h06','n1-n2',.22,-1],['h04','n1-n2',.46,-1],['h05','n1-n2',.74,-1],['h05','n1-n2',.24,1],['h06','n1-n2',.5,1,{pr:55000,use:'buy',n:'Cedar Street family house'}],['h04','n1-n2',.77,1],['h06','n2-g1',.24,-1],['h04','n2-g1',.48,-1],['h06','n2-g1',.76,-1]]) house(k,s,t,side,o||{},{set:rnd()<.8?'mid':'old',yard:8,fence:rnd()<.75,dv:k==='h03'||k==='h08'?1:0});
// ----- Vista Hills
for(const [k,s,t,side,o] of [['h13','v2-v3',.6,-1,{pr:400000,use:'buy',n:'Vista mansion',top:1}],['h14','v3-v4',.5,-1,{pr:550000,use:'buy',n:'Skyline modern mansion',top:1}],['h09','v2-v3',.5,1,{pr:220000,use:'buy',n:'Spanish villa',top:1}],['h10','v3-v4',.44,1,{pr:110000,use:'buy',n:'Vista modern house'}],['h09','v4-v5',.5,-1],['h10','m4-v2',.55,-1],['h13','m4-v2',.52,1],['h10','v5-g4',.3,-1]]){ const h=house(k,s,t,side,o||{},{set:'lux',yard:k==='h13'?16:k==='h14'?15:12,dv:0,trees:['g09','g01','g07']}); const b=h._b; hedge(h,b[0]-4,b[3]+(h._yard-1.2),b[0]+(b[2]-b[0])*.3,b[3]+(h._yard-1.2),'p12'); hedge(h,b[2]-(b[2]-b[0])*.3,b[3]+(h._yard-1.2),b[2]+4,b[3]+(h._yard-1.2),'p12') }
// ----- farm
{ const h=house('h07','f1-f2',.62,1,{pr:45000,use:'buy',n:'Farm Road farmhouse'},{set:'cheap',yard:16}); const b=front('c20','f2-f3',.45,1,14,{use:'npc',n:'Green Valley barn'}); put('v04',b,14,14,20,{park:1}); put('p60',b,-8,11,40);
  for(const [x0,y0,x1,y1,k,st] of [[596,752,696,826,'g23',3.4],[728,722,846,796,'g22',2.9]]) for(let y=y0;y<y1;y+=st)for(let x=x0;x<x1;x+=st) if(free(x,y,2.6)&&Math.abs(((x-x0)/st|0)%9-8)>0) ob(k,x,y,k==='g22'?0:pick([0,90,180,270])); front('h07','f2-f3',.86,-1,12,{use:'npc'}); front('c20','f1-f2',.28,-1,12,{use:'npc'}) }
// ----- downtown. Blocks run between 1st and 5th Street
const biz=(k,s,t,side,yard,n,o={})=>front(k,s,t,side,yard,{n,...o});
{ let b;
  b=biz('c05','g1-g2',.5,1,12,'Police station',{use:'in',biz:'police'}); lot(b,-13,13,b._b[3]+1.5,b._b[3]+11.6,{set:'v37',fill:.6});
  b=biz('c07','g2-g3',.32,1,8,'El Capitan Bank',{use:'in',biz:'bank'}); biz('c21','g2-g3',.72,1,5,'Capitan Coffee',{use:'in',biz:'cafe'}); 
  b=biz('c04','g3-g4',.5,1,14,'El Capitan Hospital',{use:'in',biz:'hospital'}); lot(b,-2,19,b._b[3]+1.5,b._b[3]+12.6,{fill:.6}); put('v57',b,-9,b._b[3]+7,90,{park:1});
  b=biz('c06','g4-g5',.42,1,12,'Fire station',{use:'npc'}); area('t07',rect(b,-10,b._b[3],10,b._b[3]+15),1); put('v59',b,-3,b._b[3]+6,180,{park:1});
  b=biz('c02','w3-d1',.5,1,26,'ValueMart',{use:'in',biz:'mart'}); lot(b,-30,30,b._b[3]+2.5,b._b[3]+23,{rows:2,fill:.55,drive:20}); put('p106',b,-14,b._b[3]+11); put('p106',b,10,b._b[3]+11); for(let i=0;i<5;i++) put('p33',b,-6+i*.4,b._b[3]+1.2,90);
  biz('c14','d1-d2',.27,1,6,'Orion Tower',{use:'npc'}); biz('c14','d1-d2',.73,1,6,'Capitan Tower',{use:'npc'}); biz('c14','d2-d3',.27,1,6,'Bayview Tower',{use:'npc'});
  biz('c09','d2-d3',.72,1,9,"Tony's Pizza",{use:'in',biz:'pizza'}); b=biz('c08','h2-h3',.72,-1,14,'Starlight Diner',{use:'in',biz:'diner'}); lot(b,-10,10,b._b[3]+2,b._b[3]+13,{set:'old',fill:.6});
  b=biz('c11','d3-d4',.5,1,19,'Furnitri',{use:'in',biz:'furn'}); lot(b,-18,18,b._b[3]+2,b._b[3]+17,{fill:.4});
  b=biz('c23','b2-h1',.5,1,15,'1st Street shops',{use:'in',biz:'strip'}); lot(b,-19,19,b._b[3]+2,b._b[3]+14,{fill:.6}); biz('h15','b2-h1',.45,-1,6,'Park Street Apartments',{use:'npc'}); biz('h15','h1-h2',.35,-1,6,'Grand Apartments',{use:'npc'}); biz('h11','h3-h4',.32,-1,5,'Townhouses',{use:'npc'}); biz('h11','h3-h4',.68,-1,5,'Townhouses',{use:'npc'});
  biz('h16','h3-h4',.34,1,7,'Penthouse Tower',{use:'buy',pr:260000,top:1}); biz('c14','h3-h4',.72,1,5,'Harbor Tower',{use:'npc'}); biz('h15','k3-k4',.5,-1,6,'5th Street Apartments',{use:'npc'}); biz('h15','b4-k1',.5,-1,6,'Palm Street Apartments',{use:'npc'});
  biz('h11','b4-k1',.3,1,5,'Townhouses',{use:'npc'}); biz('h11','b4-k1',.68,1,5,'Townhouses',{use:'npc'}); biz('h15','s3-s4',.5,-1,6,'Ocean Apartments',{use:'npc'});
  b=biz('c23','k1-k2',.5,1,15,'Palm Street shops',{use:'npc'}); lot(b,-19,19,b._b[3]+2,b._b[3]+14,{fill:.7}); biz('h11','s4-s5',.32,-1,5,'Townhouses',{use:'npc'}); biz('h11','s4-s5',.7,-1,5,'Townhouses',{use:'npc'});
  b=biz('c12','k2-k3',.32,1,8,'PetGo shelter',{use:'in',biz:'pet'}); biz('c21','k2-k3',.74,1,5,'Palm Coffee',{use:'in',biz:'cafe'}); biz('h15','s5-s6',.5,-1,6,'Sea View Apartments',{use:'npc'});
  biz('c14','k3-k4',.3,1,6,'Palm Tower',{use:'npc'}); biz('c14','k3-k4',.72,1,6,'Ocean Tower',{use:'npc'}); biz('c24','g4-g5',.5,-1,12,'Community church',{use:'npc'}); b=biz('c15','n2-g1',.45,1,14,'El Capitan School',{use:'npc'}); put('v54',b,-14,b._b[3]+9,90,{park:1}); area('t07',rect(b,-22,b._b[3]+5,20,b._b[3]+13),1);
  // Ocean Drive, beach side
  b=biz('c16','s2-s3',.55,1,7,'Dolphin Motel',{use:'npc'}); biz('c22','s4-s5',.42,1,9,'Grand Beach Hotel',{use:'npc'}); biz('c08','s5-s6',.62,1,6,'Beach Diner',{use:'in',biz:'diner'}); biz('c21','s3-s4',.55,1,6,'Beach Coffee',{use:'in',biz:'cafe'}); biz('c09','s6-s7',.35,1,6,'Slice of the Sea',{use:'in',biz:'pizza'});
  // north of Bank Street
  biz('h15','g1-g2',.5,-1,8,'Bank Street Apartments',{use:'npc'}); biz('c14','g2-g3',.3,-1,8,'City Hall Tower',{use:'npc'}); biz('h15','g2-g3',.76,-1,8,'Vista Apartments',{use:'npc'}); biz('h15','g3-g4',.4,-1,8,'North Apartments',{use:'npc'});
  // Capitan Avenue west and east
  b=biz('c01','w1-w2',.3,-1,21,'Capitan Gas',{use:'in',biz:'gas'}); gas(b); b=biz('c19','w1-w2',.72,-1,13,'Relco Auto Repair',{use:'in',biz:'repair'}); lot(b,-10,10,b._b[3]+1.5,b._b[3]+12,{set:'cheap',fill:.5});
  b=biz('c03','w2-w3',.24,1,13,'Splash Paint Shop',{use:'in',biz:'paint'}); lot(b,-9,9,b._b[3]+1.5,b._b[3]+12,{fill:.4}); b=biz('c18','w2-w3',.64,1,20,'Bus depot',{use:'in',biz:'bus'}); area('t05',rect(b,-21,b._b[3]+1,21,b._b[3]+17),1); area('t05',rect(b,-4,b._b[3]+16.8,4,b._b[3]+24),1); for(const [i,k] of [[-15,'v55'],[-10,'v54'],[-5,'v56'],[12,'v55']]) put(k,b,i,b._b[3]+9,0,{park:1});
  b=biz('c10','d4-e1',.5,-1,16,'Elite Autos',{use:'in',biz:'elite'}); area('t25',rect(b,-17,b._b[3]+1,17,b._b[3]+14),1); for(const [i,k,r] of [[-11,'v05',25],[-3.6,'v06',-25],[3.6,'v09',25],[11,'v10',-25]]) put(k,b,i,b._b[3]+7.5,r,{park:1,show:1});
  b=biz('c01','e1-i1',.55,-1,20,'Harbor Gas',{use:'in',biz:'gas'}); gas(b); b=biz('c26','i1-i2',.5,1,18,'EZmove depot',{use:'in',biz:'ez'}); lot(b,-12,12,b._b[3]+1.5,b._b[3]+15,{set:'biz',fill:.5}); b=biz('c13','i1-i2',.5,-1,18,'Harbor warehouse',{use:'in',biz:'ware'}); lot(b,-17,17,b._b[3]+1.5,b._b[3]+15,{set:'biz',fill:.35});
  b=biz('c13','i2-i4',.5,1,16,'Cannery warehouse',{use:'npc'}); put('v46',b,-8,b._b[3]+7,90,{park:1}); put('v52',b,6,b._b[3]+7,90,{park:1}); biz('c13','h4-i1',.5,1,14,'Dock Street storage',{use:'npc'}); biz('c13','k4-i2',.5,1,14,'Cannery Road storage',{use:'npc'});
  // junkyard next to the cannery
  { const o={x:1344,y:1222,r:0}; for(let i=0;i<14;i++){const x=1312+(i%7)*9+ri(-1,1),y=1222+(i/7|0)*9+ri(-1,1); if(!hitOcc(x,y,2)) {ob(pick(['v20','v25','v01','v19','v33','v15']),x,y,ri(0,360),{park:1,junk:1});occ.push({x,y,r:0,w:2,h:2})}} for(const [x,y] of [[1310,1244],[1372,1216],[1330,1246]]) ob('p45',x,y,0); ob('p59',1368,1240,60); occ.push({x:1342,y:1226,r:0,w:36,h:18,k:'junk'}) } }
function gas(b){ const x0=-16,x1=16,y0=b._b[3]+.4,y1=b._b[3]+17.6; area('t05',rect(b,x0,y0,x1,y1),1); for(const d of [-11,11]) area('t05',rect(b,d-3.6,y1-.2,d+3.6,b._b[3]+b._yard+3.6),1); for(const [x,y] of [[-4,8],[4,8]]) {const q=put('p41',b,x,b._b[3]+y,0);q.pump=1} put('p42',b,-5.6,b._b[3]+1); put('p22',b,5.6,b._b[3]+1.1) }
// ----- the park
{ const c=[1080,1240]; const o={x:c[0],y:c[1],r:0}; for(const p of [[[-92,-1.6],[92,-1.6],[92,1.6],[-92,1.6]],[[-1.6,-50],[1.6,-50],[1.6,50],[-1.6,50]]]) area('t22',p.map(q=>[c[0]+q[0],c[1]+q[1]]),1); const cir=(x,y,r,n=40)=>[...Array(n)].map((_,i)=>[x+Math.cos(i/n*6.2832)*r,y+Math.sin(i/n*6.2832)*r]); area('t22',cir(...c,11),2); put('p50',o,0,0); for(let i=0;i<8;i++){const a=i*45+22; put(i%2?'p20':'p86',o,Math.cos(a*rad)*8.4,Math.sin(a*rad)*8.4,a+90)}
  area('w04',spline([[1022,1208],[1040,1202],[1056,1212],[1050,1226],[1030,1228]],6),2,{water:1}); occ.push({x:1038,y:1215,r:0,w:20,h:15}); area('t38',[],1);areas.pop(); area('t09',[[1114,1254],[1142,1254],[1142,1282],[1114,1282]],2,{l:[[1114.3,1268,1141.7,1268]]}); put('p64',o,48,15.6,0,{hoop:1}); put('p64',o,48,40.4,180,{hoop:1}); occ.push({x:1128,y:1268,r:0,w:15,h:15}); put('p37',o,60,-28); put('p37',o,66,-20,90); put('p94',o,14,10); put('p93',o,-14,-9,180); for(const [x,y] of [[-60,20],[-52,28],[-66,30],[30,-26]]) put('p21',o,x,y,ri(0,90)) }
// ----- beach
for(let i=0;i<26;i++){ const x=840+i*17.5+ri(-5,5),y=ri(1494,1520); if(hitOcc(x,y,3)) continue; ob('p38',x,y,ri(0,90)); occ.push({x,y,r:0,w:2,h:2}); ob(pick(['p39','p40']),x-1.7,y+1,ri(-12,12)); if(rnd()<.6) ob(pick(['p39','p40']),x+1.6,y+.8,ri(-12,12)) }
for(const x of [900,1040,1220]) put('p54',{x,y:1516,r:0},0,0,180); for(const [x,y] of [[960,1520],[963,1520.5],[1100,1518]]) ob('p53',x,y,ri(0,40)); ob('p52',1168,1522,80); ob('p52',1172,1524,95);
area('t27',[[1126,1470],[1134,1470],[1134,1612],[1126,1612]],3,{pier:1}); area('t27',[[1112,1612],[1148,1612],[1148,1636],[1112,1636]],3,{pier:1}); for(let y=1480;y<1630;y+=16) {ob('p20',1127,y,270);ob('p20',1133,y+8,90)} area('t27',[[850,1468],[1300,1468],[1300,1474],[850,1474]],2);
// ----- marina
{ const b=ob('c17',1536,1160,270,{use:'in',biz:'marina',n:'Capitan Marina'}); take(b,bb('c17')); area('t27',[[1516,1130],[1562,1130],[1562,1188],[1516,1188]],2,{pier:1}); for(const y of [1134,1160,1184]) area('t27',[[1558,y-2],[1604,y-2],[1604,y+2],[1558,y+2]],3,{pier:1}); for(const [k,x,y,r] of [['b03',1572,1140,90],['b05',1584,1140.5,90],['b06',1594,1152,90],['b04',1570,1166,90],['b08',1584,1168,90],['b09',1590,1200,90]]) ob(k,x,y,r,{boat:1}); ob('b07',1600,1118,90,{boat:1,ferry:1}); area('t05',[[1494,1140],[1516,1140],[1516,1180],[1494,1180]],1); }
// ----- lighthouse and camp
{ const b=ob('c25',1600,672,0,{use:'npc',n:'El Capitan Lighthouse'}); take(b,[-4,-4,9,9]); for(const [x,y] of [[1352,1006],[1372,1012],[1394,1008]]) put('p57',{x,y,r:ri(0,360)},0,0); put('p56',{x:1374,y:1000,r:0},0,0); area('t12',[[1480,1012],[1486,1012],[1486,1000],[1420,1000],[1420,1006],[1480,1006]],1); put('v45',{x:1410,y:1024,r:80},0,0,0,{park:1}); area('t27',[[1396,972],[1400,972],[1400,948],[1396,948]],3,{pier:1}); ob('b04',1404,955,10,{boat:1}) }
// ----- Pelican Key
{ const h=ob('h12',1784,1500,0,{use:'buy',pr:160000,n:'Pelican Key beach house',top:1}); take(h,bb('h12'),6); area('t27',[[1700,1498],[1730,1498],[1730,1502],[1700,1502]],3,{pier:1}); area('t22',[[1728,1499.3],[1772,1499.3],[1772,1500.7],[1728,1500.7]],1); ob('b05',1704,1508,90,{boat:1}) }
// ----- fill the blocks between the named buildings
{ const okBox=(o,b,pad)=>{ for(let x=b[0]-pad;x<=b[2]+pad+.01;x+=Math.max(2,(b[2]-b[0]+2*pad)/8))for(let y=b[1]-pad;y<=b[3]+pad+.01;y+=Math.max(2,(b[3]-b[1]+2*pad)/8)){const [X,Y]=loc(o,x,y);if(hitOcc(X,Y,.4)||R.hitSeg(X,Y,.2)||nearNode(X,Y,14)||!S.landAt(X,Y)||areas.some(a=>S.inside(a.p,X,Y)))return false}return true };
  const row=(ss,kinds,yard,nm)=>{ for(const s of ss)for(const side of [1,-1])for(let t=.08;t<.93;t+=.03){ const k=kinds[rnd()*kinds.length|0],b=bb(k),q=on(s,t,side,0),d=yard+b[3],o={x:q.x+q.n[0]*d,y:q.y+q.n[1]*d,r:q.r}; const inC=S.at(o.x,o.y); if(!okBox(o,b,1.6)||nm&&inC!==M.walk&&nm==='city'||nm==='ind'&&inC!==M.gravel) continue; front(k,s,t,side,yard,{use:'npc'}) } };
  const D=id=>S.D.segs.has(id); const city=[...S.D.segs.values()].filter(s=>/^(1st|2nd|3rd|4th|5th|Bank|Park|Palm) Street$/.test(s.n)||/^d\d-d\d$/.test(s.id)||/^s[3-6]-s[4-7]$/.test(s.id)).map(s=>s.id); row(city,['c14','h15','h15','h11','h11','c21'],5,'city'); row(city,['h11','c21'],4,'city');
  const ind=[...S.D.segs.values()].filter(s=>/^(Harbor|Dock|Cannery|Marina)/.test(s.n)).map(s=>s.id); row(ind,['c13','c13','c26','c03'],9,'ind');
  const okR=(x,y,w,h)=>{for(let a=-w/2;a<=w/2+.01;a+=w/6)for(let b=-h/2;b<=h/2+.01;b+=h/6)if(hitOcc(x+a,y+b,.8)||R.hitSeg(x+a,y+b,1)||nearNode(x+a,y+b,17)||S.at(x+a,y+b)!==okR.m||areas.some(q=>S.inside(q.p,x+a,y+b)))return false;return true};
  okR.m=M.walk; const rr=(x,y,w,h,r=2)=>{const p=[];for(const [a,b,q] of [[1,-1,-90],[1,1,0],[-1,1,90],[-1,-1,180]])for(let i=0;i<=4;i++){const t=(q+i*22.5)*rad;p.push([x+a*(w/2-r)+Math.cos(t)*r,y+b*(h/2-r)+Math.sin(t)*r])}return p};
  let np=0; for(const [w,h,ty] of [[30,17,'lot'],[34,24,'gar'],[24,17,'lot'],[24,16,'gar'],[16,22,'gar'],[14,12,'gar'],[9,9,'gar'],[7,14,'gar'],[14,7,'gar']]) for(let y=964;y<1410;y+=5)for(let x=886;x<1276;x+=5){ if(!okR(x,y,w,h)) continue; const o={x,y,r:0};
    if(ty==='lot'&&np<13){ np++; const a=area('t05',rr(x,y,w,h,1),1),l=[]; for(let u=-w/2+1.2;u<=w/2-1;u+=2.75){l.push([x+u,y-h/2+.4,x+u,y-h/2+5.5],[x+u,y+h/2-.4,x+u,y+h/2-5.5]);if(u+2.75<w/2-.8){if(rnd()<.6)car('mid',o,u+1.38,-h/2+3,rnd()<.5?0:180);if(rnd()<.55)car(rnd()<.8?'mid':'cheap',o,u+1.38,h/2-3,rnd()<.5?0:180)}} a.l=l.map(q=>q.map(v=>+v.toFixed(2))); occ.push({x,y,r:0,w:w/2,h:h/2,k:'lot'}); ob('p16',x-w/2-.7,y,90,{lamp:1}) }
    else { area('t02',rr(x,y,w,h,Math.min(w,h)*.22),1); occ.push({x,y,r:0,w:w/2+.6,h:h/2+.6,k:'gar'}); const n=Math.max(1,Math.round(w*h/70)); for(let i=0;i<n;i++)ob(pick(['g04','g03','g07','g06','g05']),x+ri(-.34,.34)*w,y+ri(-.34,.34)*h,ri(0,360),{s:+ri(.55,.85).toFixed(2)}); for(let i=0;i<n;i++)ob(pick(['g10','g12','g13','g11']),x+ri(-.42,.42)*w,y+ri(-.42,.42)*h,ri(0,360)); if(w>20){ob('p20',x-w*.25,y+h/2+.9,0);ob('p20',x+w*.25,y+h/2+.9,0);ob('p22',x,y+h/2+.9,0)} } }
  okR.m=M.gravel; for(const [w,h,ty] of [[26,14,'cont'],[16,12,'crates'],[10,8,'crates']]) for(let y=1134;y<1470;y+=7)for(let x=1296;x<1560;x+=7){ if(!okR(x,y,w,h)||rnd()<.45) continue; const o={x,y,r:0}; occ.push({x,y,r:0,w:w/2+2,h:h/2+2,k:'yard'}); if(ty==='cont'){area('t07',rr(x,y,w,h,1),1);for(let i=0;i<4;i++)if(rnd()<.85)ob(pick(['v51','v52','v51']),x+(i<2?-1:1)*ri(6.3,6.8),y+(i%2?1:-1)*3,90,{park:1})}else {for(let a=-w/2+2;a<w/2-1;a+=2.1)for(let b=-h/2+2;b<h/2-1;b+=2.1)if(rnd()<.6)ob(pick(['p02','p02','p03','p06','p05','p04']),x+a+ri(-.15,.15),y+b+ri(-.15,.15),pick([0,90,180,3,-4]));if(rnd()<.5)ob('p59',x+w/2+1.6,y,ri(0,360))} }
}
// ---------- street furniture, following every street
const STOPS=[['w1-w2',.52,1],['d1-d2',.5,-1],['s4-s5',.85,1],['g2-g3',.52,1],['k2-k3',.5,-1],['e1-i1',.3,1],['m2-m3',.36,1],['s1-s2',.5,1],['pA-pD',.5,1],['n2-g1',.12,1]],STOPQ=STOPS.map(([s,t,side])=>on(s,t,side,-1.1));
for(const s of S.D.segs.values()){ const g=R.geo(s.id),L=g.m.L; if(s.dw) continue; const w=s.swF; for(const side of [1,-1]){ const step=s.swF?s.f>1?34:38:70; for(let d=g.s0+10+(side<0?step/2:0);d<g.s1-6;d+=step){ const t=d/L; if(!w&&s.mph<30) {} const q=on(s.id,t,side,w?-w+.5:.9); if(!hitOcc(q.x,q.y,.6)||w) ob('p16',q.x,q.y,q.r+180,{lamp:1}) }
    if(!w){ if(side>0&&s.mph>30) for(let d=g.s0+20;d<g.s1-8;d+=42){const q=on(s.id,d/L,1,5); if(!hitOcc(q.x,q.y,2)) ob('p58',q.x,q.y,q.r)} continue }
    for(let d=g.s0+8+rnd()*8;d<g.s1-6;d+=ri(11,22)){ const q=on(s.id,d/L,side,-.7),nw=w>2.5; const k=rnd(); if(hitOcc(q.x,q.y,.9)) continue; if(k<.42&&nw){ const e=on(s.id,d/L,side,-w+.95); const near=areas.some(a=>a.o===1&&S.inside(a.p,e.x,e.y)); if(near) continue; ob('p84',e.x,e.y,q.r); ob(s.n==='Ocean Drive'?'g01':pick(['g04','g07','g06']),e.x,e.y,ri(0,360),{s:s.n==='Ocean Drive'?.95:.55}) } else if(k<.5) ob('p22',q.x,q.y,q.r); else if(k<.57&&nw) ob('p20',q.x,q.y,q.r+180); else if(k<.62&&nw) ob('p73',q.x,q.y,q.r+180); else if(k<.68) ob('p19',...(e=>[e.x,e.y])(on(s.id,d/L,side,-w+.45)),q.r); else if(k<.72&&nw) ob('p85',q.x,q.y,q.r); else if(k<.75) ob('p74',q.x,q.y,q.r+180); else if(k<.78&&nw) ob('p78',q.x,q.y,q.r) }
    // cars parked along the curb
    if(side>0?s.pkF:s.pkB) for(let d=g.s0+12;d<g.s1-12;d+=6.2) if(rnd()<(s.n.match(/Street$/)&&s.swF>2.5?.5:.22)){ const q=on(s.id,d/L,side,-w-1.15); if(STOPQ.some(b=>Math.hypot(b.x-q.x,b.y-q.y)<15)) continue; if(areas.some(a=>a.o===1&&S.inside(a.p,q.x-q.n[0]*-3,q.y-q.n[1]*-3))) continue; const v=ob(pick(CARS[rnd()<.75?'mid':rnd()<.5?'cheap':rnd()<.5?'old':'lux']),q.x,q.y,Math.atan2(q.uy*side,q.ux*side)/rad+90,{park:1}) }
  } }
for(const n of S.D.nodes.values()){ const j=R.joint(n.id); if(!j||j.kind!=='cross') continue; for(const a of j.A){ const nIn=a.e==='a'?a.s.b:a.s.f; if(!nIn) continue; const g=R.geo(a.id),d=a.e==='a'?g.s0:g.s1,side=a.e==='a'?-1:1,q=on(a.id,d/g.m.L,side,a.s.swF?-a.s.swF+.5:.6); const fx=a.ux,fy=a.uy; if(j.ctl==='signals') ob('p17',q.x,q.y,q.r+180,{sig:n.id,arm:a.id+':'+a.e}); else if(R.mustStop(a.id,a.e)) ob('p18',q.x+a.ux*1,q.y+a.uy*1,Math.atan2(a.ux,-a.uy)/rad+180) } if(j.A[0]){const a=j.A[0],q=R.geo(a.id),p=on(a.id,(a.e==='a'?q.s0:q.s1)/q.m.L,a.e==='a'?1:-1,a.s.swF?-.6:1.4); ob('p70',p.x,p.y,ri(0,20)) } }
for(const [s,t,side] of STOPS){const q=on(s,t,side,-1.1);ob('p29',q.x,q.y,q.r+180,{bus:1});}
for(const [x,y,r] of [[640,1041,0],[1340,1090,10],[470,900,60],[1240,822,-20]]) if(!hitOcc(x,y,3)) ob('p15',x,y,r,{tall:1});
// ---------- plants, by the ground they stand on
const scatter=(n,x0,y0,x1,y1,f)=>{for(let i=0;i<n;i++){const x=ri(x0,x1),y=ri(y0,y1),m=S.at(x,y),q=f(m,x,y); if(!q) continue; const [k,r,s]=q; if(hitOcc(x,y,r)||R.hitSeg(x,y,r+1)||nearNode(x,y,13+r)||areas.some(a=>S.inside(a.p,x,y))) continue; ob(k,x,y,ri(0,360),{s:+s.toFixed(2)}); occ.push({x,y,r:0,w:r,h:r,k})}};
scatter(5200,320,580,1640,1540,(m,x,y)=>{ if(m===M.forest){const k=rnd();return k<.55?['g08',2.4,ri(.8,1.25)]:k<.72?['g03',3,ri(.8,1.1)]:k<.85?['g18',.8,ri(.8,1.2)]:k<.9?['g25',1.4,1]:k<.94?['g24',.7,1]:['g04',2.8,ri(.8,1.1)]}
  if(m===M.grass||m===M.tall){const k=rnd(); if(rnd()<.35) return; return k<.2?['g03',3.6,ri(.8,1.1)]:k<.4?['g04',3.2,ri(.8,1.1)]:k<.5?['g08',2.6,ri(.8,1.1)]:k<.6?['g06',2.4,1]:k<.66?['g05',2.8,1]:k<.8?['g10',.9,ri(.8,1.3)]:k<.9?['g19',1,1]:['g12',1,1]}
  if(m===M.dry){const k=rnd(); if(rnd()<.5) return; return y>1100?(k<.4?['g01',2,ri(.8,1.15)]:k<.6?['g02',1.6,1]:k<.8?['g14',.9,1]:['g15',.9,1]):(k<.25?['g03',3.6,1]:k<.5?['g19',1,1]:k<.7?['g10',1,1]:k<.8?['g26',2,1]:['g06',2.4,1])}
  if(m===M.lawn){const k=rnd(); return k<.3?['g01',2,1]:k<.45?['g07',3.2,ri(.8,1)]:k<.6?['g09',.9,1]:k<.8?['g12',1,1]:k<.9?['g03',4,1]:['g21',1.4,1]}
  if(m===M.sand){return rnd()<.12&&y<1505?['g01',2,ri(.8,1.2)]:rnd()<.05?['g19',1,1]:null} if(m===M.rock){return rnd()<.25?['p55',1.2,ri(.7,1.4)]:null} });
scatter(120,1700,1420,1860,1590,(m)=>m===M.grass||m===M.sand&&rnd()<.4?['g01',2,ri(.8,1.2)]:null);
for(let i=0;i<70;i++){const a=rnd()*6.283,q=lake[(a/6.283*lake.length)|0]; if(!R.hitSeg(q[0],q[1],2)) ob(pick(['g20','g20','g27','p55']),q[0]+ri(-2,2),q[1]+ri(-2,2),ri(0,360))}
for(const [x,y] of [[1640,1180],[1660,1360],[1500,1560],[1180,1640],[700,1600],[380,1460],[1680,640]]) ob('w08',x,y,0,{buoy:1});
// ---------- neighborhoods
const Z=(n,p,o)=>S.put('zones',{id:id('z'),n,p,...o});
Z('Green Valley',[[380,560],[900,560],[900,730],[860,830],[380,850]],{lux:20,age:45,ty:{pickup:80,semi:10}}); Z('Vista Hills',[[880,560],[1250,600],[1225,900],[900,900]],{lux:92,age:85,ty:{sport:22,semi:0}}); Z('Pine Lake',[[1225,560],[1700,560],[1700,1050],[1300,1050],[1225,900]],{lux:35,age:60,ty:{rv:16,suv:60}}); Z('Maple Heights',[[430,840],[890,840],[870,1048],[430,1048]],{lux:45,age:70,ty:{suv:55}}); Z('Palm Court',[[300,1100],[640,1100],[640,1320],[560,1350],[300,1400]],{lux:8,age:38,ty:{pickup:60,rv:12}}); Z('Shoreline',[[640,1070],[870,1070],[870,1396],[640,1396]],{lux:38,age:62,ty:{}}); Z('Downtown',[[870,940],[1290,940],[1290,1396],[870,1396]],{lux:55,age:80,ppl:95,ty:{bus:10,police:6}}); Z('Ocean Beach',[[480,1396],[1420,1380],[1420,1660],[480,1660]],{lux:60,age:70,ppl:80,ty:{muscle:14}}); Z('Harbor District',[[1290,1050],[1620,1050],[1620,1400],[1290,1390]],{lux:30,age:62,ty:{semi:30,truck:30}}); Z('Pelican Key',[[1690,1400],[1880,1400],[1880,1600],[1690,1600]],{lux:90});
// ---------- check and write
const B=occ.filter(q=>/^[hc]\d/.test(q.k||'')); for(const q of B){ for(const [u,v] of [[-1,-1],[1,-1],[1,1],[-1,1],[0,1],[0,-1],[1,0],[-1,0]]){const c=Math.cos(q.r),s=Math.sin(q.r),x=q.x+u*q.w*c-v*q.h*s,y=q.y+u*q.w*s+v*q.h*c; const h=R.hitSeg(x,y,-.6); if(h) {console.log('building on street',q.k,q.id,x|0,y|0,h.id);break} const o=B.find(p=>{if(p===q)return;const C=Math.cos(p.r),S=Math.sin(p.r),dx=x-p.x,dy=y-p.y;return Math.abs(dx*C+dy*S)<p.w-.5&&Math.abs(-dx*S+dy*C)<p.h-.5}); if(o){console.log('buildings overlap',q.k,o.k,x|0,y|0);break} if(!S.landAt(x,y)&&q.k!=='c17') {console.log('building in water',q.k,x|0,y|0);break} } }
const out=objs.filter(o=>{ if(/^[gp]/.test(o.k)&&!o.sig&&!o.lamp&&!o.pump&&!/^p(17|18|70|84|2|7|0|1)/.test(o.k)){const q=B.find(p=>{const C=Math.cos(p.r),S=Math.sin(p.r),dx=o.x-p.x,dy=o.y-p.y;return Math.abs(dx*C+dy*S)<p.w-1.2&&Math.abs(-dx*S+dy*C)<p.h-1.2}); if(q&&!/^p4/.test(o.k)) return false} return true }).map(({_yard,_b,...o})=>o);
fs.writeFileSync(dir+'map.json',JSON.stringify({name:'El Capitan',cell:S.CELL,n:S.N,ground:S.rlenc(S.ground),nodes:[...S.D.nodes.values()],segs:[...S.D.segs.values()],zones:[...S.D.zones.values()],areas,objs:out}));
console.log(out.length,'objects',areas.length,'surfaces',S.D.segs.size,'streets',(fs.statSync(dir+'map.json').size/1e3|0)+' KB');
