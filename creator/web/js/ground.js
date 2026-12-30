// The painted ground, drawn with WebGL: blended edges, shallow water and foam along every coast.
import * as S from './store.js'; import {cat,picReady} from './art.js';
// Material numbers are stored in saved maps: only ever add to the end of this list.
export const MATS=['w02','w04','w03','t01','t02','t03','t04','t14','t15','t16','t17','t18','t13','t19','t20','t21','t22','t23','t24','t25','t26','t27','t28','t29','t05','t06','t07','t08','t09','t12'];
export const matOf=id=>MATS.indexOf(id);
const VS=`#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0.,1.);}`;
const FS=`#version 300 es
precision highp float;precision highp sampler2DArray;
uniform sampler2D idx;uniform sampler2DArray tx;uniform vec2 cam,res;uniform float z,time;uniform float ts[${MATS.length}];uniform float rdy[${MATS.length}];uniform vec3 av[${MATS.length}];
out vec4 o;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fb(vec2 p){float a=0.,k=.5;for(int i=0;i<4;i++){a+=k*n(p);p=mat2(.8,.6,-.6,.8)*p*2.07+7.3;k*=.5;}return a*1.07;}
vec3 T(int m,vec2 w){ if(rdy[m]<.5)return av[m]; float s=ts[m];float d=1./(z*s);
 vec3 a=textureGrad(tx,vec3(w/s,m),vec2(d,0),vec2(0,d)).rgb; vec2 r=vec2(w.x*.8-w.y*.6,w.x*.6+w.y*.8)*.43;
 vec3 b=textureGrad(tx,vec3(r/s+.37,m),vec2(d*.35,d*.26),vec2(-d*.26,d*.35)).rgb; return mix(a,b,.45*smoothstep(.35,.65,fb(w*.05)));}
vec3 mat(int m,vec2 w){ vec2 uv=w/${S.SIZE}.;
 if(m<3){ float l1=textureLod(idx,uv,1.6).g,l3=textureLod(idx,uv,3.4).g,l5=textureLod(idx,uv,5.).g; vec2 q=w+vec2(sin(w.y*.08+time*.5),cos(w.x*.07+time*.4))*.6;
  vec3 deep=T(0,q)*mix(.72,1.,smoothstep(0.,.3,l5)),sh=T(2,q*1.1); float k=smoothstep(.03,.62,l3*.7+l5*.5+(n(w*.09)-.5)*.16);
  vec3 c=m==1?mix(T(1,q),T(1,q)*1.18+.02,k):m==2?mix(sh,deep,.12):mix(deep,sh,k*.92);
  float f=l1+(n(w*.55+time*.35)-.5)*.32; float foam=smoothstep(.2,.3,f)*(1.-smoothstep(.36,.5,f)); foam+=.5*smoothstep(.03,.07,l3+(n(w*.3-time*.2)-.5)*.1)*(1.-smoothstep(.08,.13,l3+(n(w*.3-time*.2)-.5)*.1))*n(w*1.3);
  return mix(c,vec3(.93,.96,.95),clamp(foam*(m==0?.75:m==1?.12:.4)*smoothstep(.12,.8,z),0.,1.)); }
 float wet=1.-textureLod(idx,uv,1.8).g; vec3 c=T(m,w)*(.9+.2*fb(w*.012))*(.95+.1*n(w*.17)); return c*mix(1.,.68,smoothstep(.12,.55,wet)); }
int at(ivec2 c){return (c.x<0||c.y<0||c.x>=${S.N}||c.y>=${S.N})?0:int(texelFetch(idx,c,0).r*255.+.5);}
void main(){ vec2 w=cam+(vec2(gl_FragCoord.x,res.y-gl_FragCoord.y)-res*.5)/z; vec2 e=w; if(z>.15) e+=(vec2(n(w*.7),n(w*.7+9.))-.5)*2.2+(vec2(n(w*3.1),n(w*3.1+5.))-.5)*.7;
 vec2 g=e/${S.CELL}.-.5,f=fract(g);ivec2 i=ivec2(floor(g));f=smoothstep(.22,.78,f);
 int a=at(i),b=at(i+ivec2(1,0)),c=at(i+ivec2(0,1)),d=at(i+ivec2(1,1)); vec3 r;
 if(a==b&&a==c&&a==d) r=mat(a,w); else { float A=(1.-f.x)*(1.-f.y),B=f.x*(1.-f.y),C=(1.-f.x)*f.y,E=f.x*f.y; if(b==a){A+=B;B=0.;} if(c==a){A+=C;C=0.;}else if(c==b){B+=C;C=0.;} if(d==a){A+=E;E=0.;}else if(d==b){B+=E;E=0.;}else if(d==c){C+=E;E=0.;}
  r=vec3(0); if(A>.004)r+=mat(a,w)*A; if(B>.004)r+=mat(b,w)*B; if(C>.004)r+=mat(c,w)*C; if(E>.004)r+=mat(d,w)*E; }
 o=vec4(r,1.);}`;
let gl,cv,U={},tex,arr,dirty=new Set(),ok=false,ready=new Float32Array(MATS.length),redraw=()=>{};
export const hasGL=()=>ok;
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
function setup(){
  gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'}); if(!gl) return false;
  const P=gl.createProgram(); for(const [t,s] of [[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q); if(!gl.getShaderParameter(q,gl.COMPILE_STATUS)){console.error(gl.getShaderInfoLog(q));return false} gl.attachShader(P,q)}
  gl.linkProgram(P); if(!gl.getProgramParameter(P,gl.LINK_STATUS)) return false; gl.useProgram(P); for(const k of ['idx','tx','cam','res','z','time','ts','rdy','av']) U[k]=gl.getUniformLocation(P,k);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW); const l=gl.getAttribLocation(P,'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  tex=gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,tex); gl.texStorage2D(gl.TEXTURE_2D,8,gl.RG8,S.N,S.N); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  arr=gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D_ARRAY,arr); gl.texStorage3D(gl.TEXTURE_2D_ARRAY,10,gl.RGBA8,512,512,MATS.length); gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
  const an=gl.getExtension('EXT_texture_filter_anisotropic'); if(an) gl.texParameterf(gl.TEXTURE_2D_ARRAY,an.TEXTURE_MAX_ANISOTROPY_EXT,2);
  gl.uniform1i(U.idx,0); gl.uniform1i(U.tx,1); gl.uniform1fv(U.ts,MATS.map(m=>cat[m]?.w||4)); gl.uniform3fv(U.av,MATS.flatMap(m=>rgb(cat[m]?.a||'#777777'))); ready.fill(0); gl.uniform1fv(U.rdy,ready);
  for(let k=0;k<S.NC*S.NC;k++) dirty.add(k); return ok=true;
}
export function init(canvas,rd){ cv=canvas; redraw=rd; const go=()=>{ if(setup()) load() }; go();
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=false}); cv.addEventListener('webglcontextrestored',()=>{go();redraw()}); }
async function load(){ const g=gl; await Promise.all(MATS.map(async(m,i)=>{ if(!cat[m]) return; const p=await picReady(m); if(!ok||g!==gl) return; g.activeTexture(g.TEXTURE1); g.texSubImage3D(g.TEXTURE_2D_ARRAY,0,0,0,i,512,512,1,g.RGBA,g.UNSIGNED_BYTE,p); ready[i]=1 })); if(ok&&g===gl){ g.activeTexture(g.TEXTURE1); g.generateMipmap(g.TEXTURE_2D_ARRAY); g.uniform1fv(U.rdy,ready); redraw() } }
S.onGround(k=>dirty.add(k));
export function draw(cam,w,h,dpr,time){
  if(!ok) return; const W=Math.round(w*dpr),H=Math.round(h*dpr); if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H} gl.viewport(0,0,W,H);
  if(dirty.size){ gl.activeTexture(gl.TEXTURE0); gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); const C=S.CH,b=new Uint8Array(C*C*2); for(const k of dirty){const cx=k%S.NC*C,cy=(k/S.NC|0)*C; let j=0; for(let y=0;y<C;y++){let i=(cy+y)*S.N+cx; for(let x=0;x<C;x++){const v=S.ground[i++]; b[j++]=v; b[j++]=v>2?255:0}} gl.texSubImage2D(gl.TEXTURE_2D,0,cx,cy,C,C,gl.RG,gl.UNSIGNED_BYTE,b)} gl.generateMipmap(gl.TEXTURE_2D); dirty.clear() }
  gl.uniform2f(U.cam,cam.x,cam.y); gl.uniform2f(U.res,W,H); gl.uniform1f(U.z,cam.z*dpr); gl.uniform1f(U.time,time); gl.drawArrays(gl.TRIANGLES,0,3);
}
// plain colors when the browser has no WebGL2
export function draw2d(ctx,cam,w,h){ const st=Math.max(1,Math.ceil(4/(cam.z*S.CELL))),q=S.CELL*st; const x0=Math.floor((cam.x-w/2/cam.z)/q)*q,y0=Math.floor((cam.y-h/2/cam.z)/q)*q; ctx.fillStyle=cat.w02.a; ctx.fillRect(x0,y0,w/cam.z+2*q,h/cam.z+2*q);
  for(let y=y0;y<cam.y+h/2/cam.z;y+=q)for(let x=x0;x<cam.x+w/2/cam.z;x+=q){const m=S.at(x+1,y+1); if(m){ctx.fillStyle=cat[MATS[m]].a;ctx.fillRect(x,y,q*1.02,q*1.02)}} }
