// The clock, the sun and the weather. One day is 26 real minutes: sunrise 2, day 15, sunset 2, night 7.
export const DAY=1560, RISE=120, SET0=1020, SET1=1140;
export const W={kind:'sunny',next:280,rain:0,cloud:0,wet:0,wind:1,storm:0,flash:0};
const KINDS=[['sunny',40],['partly',32],['cloudy',9],['rain',11],['storm',8]];
const T={sunny:[0,0,.6,0],partly:[0,1,.9,0],cloudy:[0,.45,1.2,.15],rain:[.55,.2,1.5,.45],storm:[1,.1,2.6,1]};
export function pickWeather(){ let r=Math.random()*100; for(const [k,w] of KINDS)if((r-=w)<0)return k; return 'sunny' }
let bolt=0; export let thunder=false;
export function weather(dt){ W.next-=dt; if(W.next<=0){const o=W.kind;do{W.kind=pickWeather()}while(o===W.kind&&Math.random()<.6);W.next=(W.rain||/rain|storm/.test(W.kind)?170:300)+Math.random()*120} const t=T[W.kind],k=Math.min(1,dt*.07); W.rain+=(t[0]-W.rain)*k;if(W.rain<.012&&!t[0])W.rain=0; W.cloud+=(t[1]-W.cloud)*k;W.wind+=(t[2]-W.wind)*k;W.storm+=(t[3]-W.storm)*k; W.wet+=(W.rain>.08?dt*.03*W.rain:-dt*.006)*1;W.wet=Math.max(0,Math.min(1,W.wet)); thunder=false; W.flash=Math.max(0,W.flash-dt*3.5); if(W.rain>.8){bolt-=dt;if(bolt<0){bolt=14+Math.random()*30;W.flash=.55;thunder=true}} }
const K=[[0,[.62,.56,.60],.25],[60,[.95,.76,.62],.6],[140,[1.05,.97,.88],.9],[300,[1.06,1.03,.98],1],[820,[1.07,1.03,.97],1],[1010,[1.05,.92,.76],.9],[1080,[.92,.62,.5],.55],[1140,[.42,.38,.52],.12],[1190,[.27,.32,.47],0],[1500,[.27,.32,.47],0],[1560,[.62,.56,.60],.25]];
export function sky(t){ let i=0;while(i<K.length-2&&K[i+1][0]<=t)i++;const a=K[i],b=K[i+1],f=Math.max(0,Math.min(1,(t-a[0])/(b[0]-a[0])));const c=a[1].map((v,j)=>v+(b[1][j]-v)*f);const g=1-.2*W.storm-.09*(W.kind==='cloudy'?1:0)*(1-W.storm);const gray=(c[0]+c[1]+c[2])/3;const m=W.storm*.5;const amb=c.map(v=>(v+(gray-v)*m)*g);
  const sun=(a[2]+(b[2]-a[2])*f)*(1-W.storm*.92)*(1-(W.kind==='cloudy'?.55:0)); const night=t>SET1?Math.min(1,(t-SET1+60)/80)*(t>1500?1-(t-1500)/75:1):t>1060?(t-1060)/160:t<70?Math.max(0,.25-t/280):0; return {amb,sun,night:Math.max(0,Math.min(1,night)),sunI:6+3*Math.min(1,t/SET1)} }
export const part=t=>t<RISE?'sunrise':t<SET0?'day':t<SET1?'sunset':'night';
// clock face: sunrise 6-7, day 7-19, sunset 19-20, night 20-6
export function clock(t){ let h=t<RISE?6+t/RISE:t<SET0?7+(t-RISE)/(SET0-RISE)*12:t<SET1?19+(t-SET0)/(SET1-SET0):20+(t-SET1)/(DAY-SET1)*10; h%=24; let m=Math.floor(h%1*60/5)*5,H=Math.floor(h); return (H%12||12)+':'+String(m).padStart(2,'0')+(H<12?' AM':' PM') }
export const canSleep=t=>t>=SET0-120||t<RISE*.5;
