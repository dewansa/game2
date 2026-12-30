// The map records: same names and fields as the map creator's file, so a map can go back and forth.
export const COLLS=['objs','areas','nodes','segs','zones'];
export const D={}; for(const c of COLLS) D[c]=new Map();
export const N=1024, CELL=2, SIZE=N*CELL; // ground cells per side, meters per cell
export const ground=new Uint8Array(N*N);
const subs=[]; export const onChange=f=>subs.push(f);
export const put=(c,v)=>{const a=D[c].get(v.id); D[c].set(v.id,v); for(const f of subs)f(c,v.id,a,v); return v};
export const at=(x,y)=>{const a=x/CELL|0,b=y/CELL|0; return x<0||y<0||a>=N||b>=N?0:ground[b*N+a]};
export const landAt=(x,y)=>at(x,y)>2;
// stand-in for the browser's Path2D that remembers its points, so streets can be turned into triangles
export class Path{ constructor(){this.s=[]} moveTo(x,y){this.s.push([[x,y]])} lineTo(x,y){this.s.length?this.s[this.s.length-1].push([x,y]):this.moveTo(x,y)}
  quadraticCurveTo(a,b,x,y){const p=this.s[this.s.length-1],[u,v]=p[p.length-1]; for(let i=1;i<=10;i++){const t=i/10,k=1-t;p.push([k*k*u+2*k*t*a+t*t*x,k*k*v+2*k*t*b+t*t*y])}}
  arc(x,y,r,a,b){const f=b-a>=6.28?0:0,n=Math.max(8,Math.ceil(Math.abs(b-a)*Math.max(4,Math.sqrt(r)*4))); if(!this.s.length||b-a>=6.28)this.s.push([]); const p=this.s[this.s.length-1]; for(let i=0;i<=n;i++){const t=a+(Math.min(b,a+Math.PI*2)-a)*i/n;p.push([x+Math.cos(t)*r,y+Math.sin(t)*r])}}
  closePath(){const p=this.s[this.s.length-1]; if(p&&p.length)p.push([...p[0]])} }
export const rlenc=a=>{const o=[];let p=-1,n=0;for(const v of a){if(v===p)n++;else{if(n)o.push(p,n);p=v;n=1}}o.push(p,n);return o};
export const rldec=(o,a)=>{let i=0;for(let k=0;k<o.length;k+=2){a.fill(o[k],i,i+o[k+1]);i+=o[k+1]}};
export const inside=(p,x,y)=>{let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
