// Drawing. One WebGL2 canvas: ground, streets, shadows, sprites by height, light, then weather and color on top.
import * as S from './data.js';
export const TILES=['w02','w04','w03','t01','t02','t03','t04','t14','t15','t16','t17','t18','t13','t19','t20','t21','t22','t23','t24','t25','t26','t27','t28','t05','t06','t07','t08','t09','t12','t30','t31','t32','t33','t34','t35','t36','t37','t38','t39'];
const GM=['w02','w04','w03','t01','t02','t03','t04','t14','t15','t16','t17','t18','t13','t19','t20','t21','t21','t22']; // ground material number -> tile
export const TL=Object.fromEntries(TILES.map((t,i)=>[t,i])); export const FLAT=99;
export let gl,cv,art; export const LAY={decal:0,low:1,car:2,ppl:3,roof:4,tall:5,air:6};
let P={},Q={},F={},arr,idxT,distT,quad,meshes={},W=0,H=0,opt={},atlas,maxA=0,frame=0,bytes=0;
const HEAD=`#version 300 es
precision highp float;precision highp int;precision highp sampler2DArray;`;
const NOISE=`float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}`;
const PAT=/t(07|20|2[2-7]|3[0-5]|39)/; const TEX=`uniform sampler2DArray tx;uniform float ts[${TILES.length}];const int pt[${TILES.length}]=int[${TILES.length}](${TILES.map(t=>+PAT.test(t))});
vec3 T(int m,vec2 w){float s=ts[m];vec2 u=w/s;vec2 dx=dFdx(u),dy=dFdy(u);vec3 a=textureGrad(tx,vec3(u,m),dx,dy).rgb;
 if(pt[m]==1)return a*(.94+.12*n(w*.13+float(m)*7.)); // bricks and boards keep their pattern
 mat2 R=mat2(.8,.6,-.6,.8)*.61;vec3 b=textureGrad(tx,vec3(R*u+.37,m),R*dx,R*dy).rgb;return mix(a,b,smoothstep(.3,.7,n(w*.11+float(m)*7.)));}`;
const VQ=HEAD+`in vec2 p;uniform vec4 M;uniform vec2 O;out vec2 w,s;void main(){s=p*.5+.5;w=O+p.x*M.xy+p.y*M.zw;gl_Position=vec4(p,0,1);}`;
const FG=HEAD+`in vec2 w;out vec4 o;uniform sampler2D idx,dst;uniform float time,wet,storm,zm;uniform int gm[18];${NOISE}${TEX}
int at(ivec2 c){return (c.x<0||c.y<0||c.x>=${S.N}||c.y>=${S.N})?0:int(texelFetch(idx,c,0).r*255.+.5);}
float D(vec2 p){return (texture(dst,p/${S.SIZE}.).r-.502)*127.5;}
vec3 sea(vec2 q,int m){ float d=-D(q); if(q.x<0.||q.y<0.||q.x>${S.SIZE}.||q.y>${S.SIZE}.) d=64.; vec2 f1=vec2(time*.35,time*.22),f2=vec2(-time*.27,time*.31);
 vec2 wv=vec2(n(q*.23+f1),n(q*.23+f2+9.))-.5; vec2 p=q+wv*1.6;
 float a=n(p*.55+f1)+.5*n(p*1.3+f2)+.25*n(p*3.1-f1*2.); a/=1.75; float b=n(p*.8-f2)+.5*n(p*2.1+f1); b/=1.5;
 float cr=1.-abs(a-b)*3.2; cr=clamp(cr,0.,1.); float near=smoothstep(2.6,11.,zm);
 vec3 deep=vec3(.035,.20,.275),mid=vec3(.06,.36,.42),sh=vec3(.33,.62,.58);
 if(m==1){deep=vec3(.075,.20,.19);mid=vec3(.11,.27,.23);sh=vec3(.27,.36,.26);d*=2.2;}
 float swell=n(q*.045+f1*.4)*.5+n(q*.11-f2*.5)*.5; float dd=d+(swell-.5)*7.; vec3 c=mix(sh,mid,smoothstep(0.,13.,dd)); c=mix(c,deep,smoothstep(9.,46.,dd));
 c*=.9+.2*a+.1*swell; c+=vec3(.20,.24,.24)*pow(cr,9.)*mix(.12,.42,near)*(1.-storm*.5); c+=vec3(.10,.13,.12)*smoothstep(.62,.95,b)*.35*(1.-smoothstep(0.,16.,d));
 c=mix(c,c*vec3(.62,.72,.76),storm*.7); c+=vec3(.35)*smoothstep(.72,.9,n(p*.35+f1*2.)*.6+n(p*2.3)*.4)*storm*.5;
 if(m!=1){ float t=time*.42+n(q*.03)*6.; float r=3.2+2.*sin(t); float edge=n(q*.5+f1)*2.4+n(q*2.2-f2)*.9; float f=smoothstep(1.6,0.,abs(d-r-edge*.8+1.))*.75; f+=smoothstep(1.5,0.,d-edge*.35)*.8; float r2=8.+2.5*sin(t*.8+2.); f+=smoothstep(1.,0.,abs(d-r2-edge))*.32*smoothstep(.35,.6,n(q*.1+3.)); f*=.55+.65*n(q*3.4+f2); c=mix(c,vec3(.93,.96,.95),clamp(f,0.,.92)); }
 return c;}
vec3 mat(int m,vec2 q){ if(m<3) return sea(q,m); vec3 c=T(gm[m],q); if(m==3)c*=vec3(1.16,.98,1.2);else if(m==4)c*=vec3(1.04,1.,1.22);else if(m==5)c=mix(c,vec3(dot(c,vec3(.33))),.22)*vec3(1.0,1.02,1.08);else if(m==6)c*=vec3(1.,1.02,1.3);else if(m==13)c=mix(c,vec3(dot(c,vec3(.33))),.3)*vec3(.62,.64,.6); float v=n(q*.021)*.6+n(q*.055+4.)*.4; c*=.955+.09*v; if(m==3||m==4||m==6) c=mix(c,c*vec3(1.05,1.0,.86),smoothstep(.45,.8,n(q*.03+11.))*.35);
 float d=D(q); if(m==10||m==11){ c=mix(c,c*vec3(.70,.66,.62),smoothstep(6.,1.2,d+n(q*.4)*1.6+sin(time*.42+n(q*.03)*6.)*.8)); } return c;}
void main(){ vec2 e=w; ivec2 i0=ivec2(floor(w/${S.CELL}.-.5)); bool pv=at(i0)==17||at(i0+ivec2(1,0))==17||at(i0+ivec2(0,1))==17||at(i0+1)==17; if(zm>1.2&&!pv) e+=(vec2(n(w*.7),n(w*.7+9.))-.5)*1.5+(vec2(n(w*3.1),n(w*3.1+5.))-.5)*.5;
 vec2 g=e/${S.CELL}.-.5,f=fract(g);ivec2 i=ivec2(floor(g));f=pv?smoothstep(.46,.54,f):smoothstep(.12,.88,f);
 int a=at(i),b=at(i+ivec2(1,0)),c=at(i+ivec2(0,1)),d=at(i+ivec2(1,1)); vec3 r; bool wat=a<3;
 if(a==b&&a==c&&a==d) r=mat(a,w); else { float A=(1.-f.x)*(1.-f.y),B=f.x*(1.-f.y),C=(1.-f.x)*f.y,E=f.x*f.y; if(b==a){A+=B;B=0.;} if(c==a){A+=C;C=0.;}else if(c==b){B+=C;C=0.;} if(d==a){A+=E;E=0.;}else if(d==b){B+=E;E=0.;}else if(d==c){C+=E;E=0.;}
  r=vec3(0); if(A>.004)r+=mat(a,w)*A; if(B>.004)r+=mat(b,w)*B; if(C>.004)r+=mat(c,w)*C; if(E>.004)r+=mat(d,w)*E; }
 if(!wat){ r*=1.-.24*wet; float pu=smoothstep(.70,.76,n(w*.21+2.)*.7+n(w*.9)*.3)*wet; r=mix(r,r*.55+vec3(.16,.19,.22),pu*.75); }
 o=vec4(r,1);}`;
const VM=HEAD+`in vec2 a;in float l;in vec4 c;uniform vec4 V;uniform vec2 O;out vec2 w;flat out int L;out vec4 k;void main(){w=a;L=int(l+.5);k=c;vec2 d=a-O;gl_Position=vec4(d.x*V.x+d.y*V.z,d.x*V.y+d.y*V.w,0,1);}`;
const FM=HEAD+`in vec2 w;flat in int L;in vec4 k;out vec4 o;uniform float wet,alpha,zm,time;${NOISE}${TEX}
void main(){ vec3 c; float a=k.a*alpha; if(L==98){ c=k.rgb; a*=mix(.95,.6,smoothstep(.42,.86,n(mat2(.8,.6,-.6,.8)*w*2.9)*.45+n(mat2(.6,.8,-.8,.6)*w*9.7)*.33+n(mat2(.28,.96,-.96,.28)*w*27.)*.22)); } else if(L>=90) c=k.rgb; else if(L<3){ vec2 q=w+vec2(n(w*.6+time*.4),n(w*.6-time*.3))*.8; c=T(L,q)*k.rgb*1.15; } else { c=T(L,w)*k.rgb; c*=.965+.07*n(w*.045); }
 if(wet>.01&&L!=${FLAT}&&L>2){ c*=1.-.34*wet; float pu=smoothstep(.62,.7,n(w*.16+5.)*.65+n(w*.7)*.35)*wet; c=mix(c,c*.5+vec3(.17,.2,.235),pu*.8);} o=vec4(c*a,a);}`;
const VS=HEAD+`in vec2 p;in vec4 A;in vec4 B;in vec4 U;in vec4 C;uniform vec4 V;uniform vec2 O;uniform float time,wind;out vec2 u,q,wp;out vec4 c;flat out float al,sh;
void main(){ vec2 e=p; float s=sin(B.x),k=cos(B.x); vec2 l=e*A.zw*.5; if(B.z>0.){ float ph=A.x*.37+A.y*.21; float g=(sin(time*1.7+ph)+.5*sin(time*3.1+ph*2.))*B.z*wind; l+=vec2(g,g*.6);} vec2 w=A.xy+vec2(l.x*k-l.y*s,l.x*s+l.y*k); wp=w; vec2 d=w-O; gl_Position=vec4(d.x*V.x+d.y*V.z,d.x*V.y+d.y*V.w,0,1); q=e; u=mix(U.xy,U.zw,e*.5+.5); c=C; al=B.y; sh=B.w; }`;
const FS=HEAD+`in vec2 u,q,wp;in vec4 c;flat in float al,sh;out vec4 o;uniform sampler2D t,m,sd;uniform vec2 rs;uniform float sun,dirt;uniform int mk,mode;
void main(){ vec4 x=texture(t,u); if(mode==1){ float a=x.a*al; o=vec4(a,a*sh,a*step(.75,sh),1); return;} if(mode==2){ float a=x.r*al; o=vec4(a,a*sh,a*step(.75,sh),1); return;}
 if(c.a>1.5){ vec3 k=mk==1?texture(m,u).rgb:vec3(0); vec3 g=x.rgb*c.rgb*1.2; x.rgb=mix(x.rgb,min(g,vec3(x.a)),k.r); } else x.rgb*=c.rgb;
 if(sh>0.){ float s=texture(sd,gl_FragCoord.xy/rs).g; x.rgb*=1.-s*sun*sh; }
 o=x*al; }`;
// character: red skin, green top, blue pants in the mask
const FQ=HEAD+`in vec2 w,s;out vec4 o;uniform sampler2D sd;uniform float sun;void main(){float a=texture(sd,s).r*sun;o=vec4(vec3(.05,.065,.12)*a,a);}`;
const VL=HEAD+`in vec2 p;in vec4 A;in vec4 B;in vec4 C;uniform vec4 V;uniform vec2 O;out vec2 q;out vec3 c;flat out float ty;void main(){float s=sin(B.x),k=cos(B.x);vec2 l=p*A.zw*.5;vec2 w=A.xy+vec2(l.x*k-l.y*s,l.x*s+l.y*k);vec2 d=w-O;gl_Position=vec4(d.x*V.x+d.y*V.z,d.x*V.y+d.y*V.w,0,1);q=p;c=C.rgb*C.a;ty=B.y;}`;
const FL=HEAD+`in vec2 q;in vec3 c;flat in float ty;out vec4 o;void main(){ float a; if(ty<.5){float r=length(q);a=pow(max(0.,1.-r),2.)*(1.+.15*exp(-r*r*18.));} else if(ty<1.5){ float y=(1.-q.y)*.5; float w=.16+y*.72; float x=abs(q.x)/w; a=smoothstep(1.,.15,x)*pow(1.-y,1.5)*smoothstep(0.,.05,y);} else if(ty<2.5){vec2 e=smoothstep(vec2(1.),vec2(.72),abs(q));a=e.x*e.y;} else {float r=length(q);a=smoothstep(1.,.0,r);a*=a;a+=smoothstep(.34,.2,r)*.9;} o=vec4(c*a,a);}`;
const FC=HEAD+`in vec2 w,s;out vec4 o;uniform sampler2D sc,li,sd,cl;uniform float clouds,time,rain,night,vig,zm,flash,cloud,fade,sat;uniform vec2 rs,rv;uniform vec3 tint;${NOISE}
void main(){ vec3 c=texture(sc,s).rgb; vec3 L=texture(li,s).rgb*2.; float mL=max(L.r,max(L.g,L.b)); L*=mix(1.,(mL>.45?.45+(1.-exp(-(mL-.45)*1.1))*.5:mL)/max(mL,.001),night);
 if(cloud>0.){ float k=smoothstep(.45,.75,n(w*.0075+time*.012)*.65+n(w*.02+time*.02)*.35)*cloud; L*=1.-k*.34; }
 c*=L+flash; 
 if(rain>.01){ if(zm>5.){ vec2 g=w*1.7; for(int i=0;i<2;i++){ vec2 id=floor(g),f=fract(g)-.5; float r=h(id+float(i)*17.); float t=fract(time*1.5+r*9.); float on=step(1.-rain*.26,h(id+floor(time*1.5+r*9.)*3.1+float(i))); vec2 cc=(vec2(h(id+3.),h(id+7.))-.5)*.6; float d=length(f-cc); c+=vec3(.55,.6,.66)*on*smoothstep(.035,.0,abs(d-t*.3))*(1.-t)*.4; g=g*1.31+5.; } }
  vec2 v=(s-.5)*vec2(rs.x/rs.y,1.)-rv; float an=atan(v.y,v.x),rd=length(v); for(int i=0;i<2;i++){ float N=90.+60.*float(i); float a=an*N/6.283; float id=floor(a); float r=h(vec2(id,float(i)*3.)); float t=fract(r*7.+time*(1.9+r)); float d=abs(rd-(.10+1.25*(1.-t)*(1.-t))); float w1=abs(fract(a)-.5); float st=smoothstep(.02+.05*(1.-t),.0,d)*smoothstep(.20,.0,w1*rd*1.6)*step(1.-rain*.8,h(vec2(id,floor(r*7.+time*(1.9+r))))); c+=vec3(.5,.56,.62)*st*.20*(.4+rd); }
  c=mix(c,vec3(dot(c,vec3(.33)))*vec3(.92,1.,1.08),rain*.28); }
 if(clouds>.001){ vec2 q=w*.0046+vec2(time*.006,time*.002); mat2 R=mat2(1.6,1.2,-1.2,1.6); vec2 p=q; float d=0.,am=.5; for(int i=0;i<6;i++){d+=am*n(p);p=R*p+3.7;am*=.5;} vec2 q2=q+vec2(.11,.14); float d2=0.;am=.5;p=q2; for(int i=0;i<4;i++){d2+=am*n(p);p=R*p+3.7;am*=.5;} float se=texture(cl,w/2048.+(vec2(d,d2)-.48)*.03).r; if(w.x<0.||w.y<0.||w.x>2048.||w.y>2048.)se=0.; float k=smoothstep(.12,.46,d+.16-se*1.05)*clouds; float lit=smoothstep(-.16,.2,d-d2+(d-.5)*.55); c=mix(c,mix(vec3(.66,.73,.82),vec3(.99),lit)*(1.-night*.62),k*.985); }
 c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,sat)*tint; c=c*(1.+c*.12)/(1.+c*.09); vec2 v=s-.5; c*=1.-vig*dot(v,v)*.9; c+=(h(gl_FragCoord.xy+fract(time)*61.)-.5)*.012; o=vec4(mix(c,vec3(0),fade),1);}`;
function prog(v,f){ const p=gl.createProgram(); for(const [t,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const q=gl.createShader(t);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(q)+s.split('\n').slice(0,0));gl.attachShader(p,q)} gl.linkProgram(p); if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p)); const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS); for(let i=0;i<n;i++){const k=gl.getActiveUniform(p,i).name.replace('[0]','');u[k]=gl.getUniformLocation(p,k)} return {p,u} }
export function init(canvas,A,o){ cv=canvas;art=A;opt=o; gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance',preserveDrawingBuffer:!!o.keep}); if(!gl) throw new Error('nogl');
  P.ground=prog(VQ,FG);P.mesh=prog(VM,FM);P.spr=prog(VS,FS);P.shq=prog(VQ,FQ);P.light=prog(VL,FL);P.comp=prog(VQ,FC);
  quad=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,quad); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  for(const k of ['ground','shq','comp']){ const v=gl.createVertexArray();gl.bindVertexArray(v);const l=gl.getAttribLocation(P[k].p,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);P[k].v=v }
  for(const k of ['spr','light']){ const v=gl.createVertexArray(),b=gl.createBuffer(),st=64;gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,quad);let l=gl.getAttribLocation(P[k].p,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,b);(k==='spr'?['A','B','U','C']:['A','B','C']).forEach((n,i)=>{l=gl.getAttribLocation(P[k].p,n);if(l<0)return;gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,4,gl.FLOAT,false,st,i*16);gl.vertexAttribDivisor(l,1)});P[k].v=v;P[k].b=b;P[k].st=st }
  const ex=gl.getExtension('EXT_texture_filter_anisotropic'); maxA=ex?Math.min(4,gl.getParameter(ex.MAX_TEXTURE_MAX_ANISOTROPY_EXT)):0;
  const sz=o.tile||512; arr=gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D_ARRAY,arr); gl.texStorage3D(gl.TEXTURE_2D_ARRAY,Math.log2(sz)+1,gl.RGBA8,sz,sz,TILES.length); gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); if(maxA)gl.texParameterf(gl.TEXTURE_2D_ARRAY,ex.TEXTURE_MAX_ANISOTROPY_EXT,maxA);
  TILES.forEach((t,i)=>{const a=art[t]?.a||[120,120,120],b=new Uint8Array(sz*sz*4);for(let k=0;k<b.length;k+=4){b[k]=a[0];b[k+1]=a[1];b[k+2]=a[2];b[k+3]=255}gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,sz,sz,1,gl.RGBA,gl.UNSIGNED_BYTE,b)}); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); arr.sz=sz; resize(); }
// a picture that fails to load is tried again, a little later each time
export const grab=async u=>{ for(let i=0;;i++){ try{ const r=await fetch(u); if(r.ok) return await r.blob(); if(r.status===404||i>4) throw 0 }catch(e){ if(e===0||i>4) throw Error('could not load '+u) } await new Promise(f=>setTimeout(f,400*2**i)) } };
const img=async(u,pm=true)=>createImageBitmap(await grab(u),{premultiplyAlpha:pm?'premultiply':'none',colorSpaceConversion:'none'});
export async function loadTiles(prog=()=>{}){ let n=0; await Promise.all(TILES.map(async(t,i)=>{ if(art[t]) try{ let b=await img('a/'+t+'.webp'); if(b.width!==arr.sz) b=await createImageBitmap(b,{resizeWidth:arr.sz,resizeHeight:arr.sz,resizeQuality:'high'}); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D_ARRAY,arr); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,arr.sz,arr.sz,1,gl.RGBA,gl.UNSIGNED_BYTE,b); b.close() }catch(e){console.warn('tile',t,e)} prog(++n/TILES.length) })); gl.activeTexture(gl.TEXTURE1); gl.generateMipmap(gl.TEXTURE_2D_ARRAY);
  const B=await img('a/atlas.webp'); atlas={t:mk(B),w:B.width,h:B.height}; const c=new OffscreenCanvas(B.width/2,B.height/2),x=c.getContext('2d',{willReadFrequently:true}); x.drawImage(B,0,0,B.width/2,B.height/2); const d=x.getImageData(0,0,B.width/2,B.height/2); alphaMap=new Uint8Array(d.width*d.height); for(let i=0;i<alphaMap.length;i++)alphaMap[i]=d.data[i*4+3]; aw=d.width }
let alphaMap,aw=0; export const atlasInfo=()=>atlas;
// how solid a picture is at a point given in its own meters
export function alphaAt(id,x,y){ const a=art[id]; if(!a?.l||!alphaMap) return 0; const u=(x-a.cx)/a.w+.5,v=(y-a.cy)/a.h+.5; if(u<0||v<0||u>=1||v>=1) return 0; return alphaMap[((a.l[1]+v*a.l[3])/2|0)*aw+((a.l[0]+u*a.l[2])/2|0)]/255 }
function mk(b){ const t=gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,b); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); return t }
const T=new Map(); let busy=0; const wait=[];
export function tex(name){ let t=T.get(name); if(!t&&name.startsWith('me.'))return null; if(!t){ t={n:name,t:null,last:frame,sz:0}; T.set(name,t); wait.push(t); pump() } t.last=frame; return t.t?t:null }
// a picture made in the browser, such as a footprint or the player's own clothes
export function addTex(name,src){ const old=T.get(name); if(old?.t)gl.deleteTexture(old.t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true); const t0=mk(src); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false); const t={n:name,t:t0,last:1e12,sz:0,gen:1,w:src.width,h:src.height}; T.set(name,t); return t }
async function pump(){ while(busy<6&&wait.length){ const t=wait.pop(); if(frame-t.last>240){T.delete(t.n);continue} busy++; img('a/'+t.n+'.webp',!/\.(s|m)$/.test(t.n)).then(b=>{t.t=mk(b);t.w=b.width;t.h=b.height;t.sz=b.width*b.height*5.4;bytes+=t.sz;b.close();t.at=performance.now()}).catch(()=>{}).finally(()=>{busy--;pump()}) } }
function evict(){ if(bytes<(opt.mem||360)*1e6) return; const L=[...T.values()].filter(t=>t.t&&!t.gen&&frame-t.last>90).sort((a,b)=>a.last-b.last); for(const t of L){ if(bytes<(opt.mem||360)*8e5) break; gl.deleteTexture(t.t);bytes-=t.sz;T.delete(t.n) } }
export const loading=()=>busy+wait.length; export const stats=()=>({bytes,tex:T.size,calls,n:drawn});
// ---- target pictures
function fbo(w,h,f,ms){ const o={w,h,f:gl.createFramebuffer(),t:gl.createTexture()}; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,o.t); gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h); for(const [k,v] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v); gl.bindFramebuffer(gl.FRAMEBUFFER,o.f); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,o.t,0); if(ms){o.mf=gl.createFramebuffer();o.rb=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,o.rb);gl.renderbufferStorageMultisample(gl.RENDERBUFFER,Math.min(ms,gl.getParameter(gl.MAX_SAMPLES)),f,w,h);gl.bindFramebuffer(gl.FRAMEBUFFER,o.mf);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.RENDERBUFFER,o.rb)} return o }
const kill=o=>{if(!o)return;gl.deleteFramebuffer(o.f);gl.deleteTexture(o.t);if(o.mf){gl.deleteFramebuffer(o.mf);gl.deleteRenderbuffer(o.rb)}};
export function setOpt(o){ Object.assign(opt,o); W=0; resize() }
export function resize(){ const d=Math.min(window.devicePixelRatio||1,opt.dpr||2)*(opt.scale||1),w=Math.max(2,Math.round(cv.clientWidth*d)),h=Math.max(2,Math.round(cv.clientHeight*d)); if(w===W&&h===H) return; W=w;H=h;cv.width=w;cv.height=h; for(const k in F)kill(F[k]); F.sc=fbo(w,h,gl.RGBA8,opt.ms||0); const s=opt.shd||.5; F.sh=fbo(Math.max(2,w*s|0),Math.max(2,h*s|0),gl.RGBA8); F.li=fbo(Math.max(2,w>>2),Math.max(2,h>>2),gl.RGBA8) }
export const size=()=>({w:W,h:H,css:cv.clientWidth?W/cv.clientWidth:1});
// ---- map data
export function setGround(){ const N=S.N; idxT=gl.createTexture(); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D,idxT); gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); gl.texStorage2D(gl.TEXTURE_2D,1,gl.R8,N,N); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RED,gl.UNSIGNED_BYTE,S.ground); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
  // distance to the shore, positive on land
  const INF=1e9,A=new Float32Array(N*N),B=new Float32Array(N*N); for(let i=0;i<N*N;i++){const l=S.ground[i]>2;A[i]=l?0:INF;B[i]=l?INF:0} const sw=a=>{const d=1.4142;for(let y=0;y<N;y++)for(let x=0;x<N;x++){const i=y*N+x;let v=a[i];if(x)v=Math.min(v,a[i-1]+1);if(y){v=Math.min(v,a[i-N]+1);if(x)v=Math.min(v,a[i-N-1]+d);if(x<N-1)v=Math.min(v,a[i-N+1]+d)}a[i]=v} for(let y=N-1;y>=0;y--)for(let x=N-1;x>=0;x--){const i=y*N+x;let v=a[i];if(x<N-1)v=Math.min(v,a[i+1]+1);if(y<N-1){v=Math.min(v,a[i+N]+1);if(x)v=Math.min(v,a[i+N-1]+d);if(x<N-1)v=Math.min(v,a[i+N+1]+d)}a[i]=v}}; sw(A);sw(B);
  shore=new Float32Array(N*N); const o=new Uint8Array(N*N); for(let i=0;i<N*N;i++){const d=(B[i]-A[i])*S.CELL;shore[i]=d;o[i]=Math.max(0,Math.min(255,128+d*2))}
  distT=gl.createTexture(); gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D,distT); gl.texStorage2D(gl.TEXTURE_2D,1,gl.R8,N,N); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RED,gl.UNSIGNED_BYTE,o); for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); }
export let shore; export const shoreAt=(x,y)=>{const a=x/S.CELL|0,b=y/S.CELL|0;return x<0||y<0||a>=S.N||b>=S.N?-200:shore[b*S.N+a]};
// a mesh is a flat list: x,y,layer,rgba
export function mesh(name,data,dyn){ let m=meshes[name]; if(!m){m=meshes[name]={b:gl.createBuffer(),v:gl.createVertexArray()};gl.bindVertexArray(m.v);gl.bindBuffer(gl.ARRAY_BUFFER,m.b);[['a',2,0],['l',1,8],['c',4,12]].forEach(([n,s,o])=>{const l=gl.getAttribLocation(P.mesh.p,n);gl.enableVertexAttribArray(l);n==='c'?gl.vertexAttribPointer(l,4,gl.UNSIGNED_BYTE,true,16,12):gl.vertexAttribPointer(l,s,gl.FLOAT,false,16,o)});gl.bindVertexArray(null)} gl.bindBuffer(gl.ARRAY_BUFFER,m.b); gl.bufferData(gl.ARRAY_BUFFER,data,dyn?gl.DYNAMIC_DRAW:gl.STATIC_DRAW); m.n=data.byteLength/16; m.chunks=null; return m }
export class Buf{ constructor(n=4096){this.a=new ArrayBuffer(n*16);this.f=new Float32Array(this.a);this.u=new Uint32Array(this.a);this.n=0} v(x,y,l,c){ if((this.n+1)*16>this.a.byteLength){const b=new ArrayBuffer(this.a.byteLength*2);new Uint8Array(b).set(new Uint8Array(this.a));this.a=b;this.f=new Float32Array(b);this.u=new Uint32Array(b)} const i=this.n++*4;this.f[i]=x;this.f[i+1]=y;this.f[i+2]=l;this.u[i+3]=c } data(){return new Uint8Array(this.a,0,this.n*16)} }
export const col=(h,a=1)=>{const v=typeof h==='string'?parseInt(h.slice(1),16):h;return ((a*255&255)<<24|(v&255)<<16|(v>>8&255)<<8|(v>>16&255))>>>0};
export const rgb=h=>{const v=parseInt(h.slice(1),16);return [(v>>16)/255,(v>>8&255)/255,(v&255)/255]};
let seenT=null; export function setSeen(a){ gl.activeTexture(gl.TEXTURE6); if(!seenT){seenT=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,seenT);for(const [k,v] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v)} gl.bindTexture(gl.TEXTURE_2D,seenT); gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); const n=Math.sqrt(a.length); gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,n,n,0,gl.RED,gl.UNSIGNED_BYTE,a.map(v=>v?255:0)) }
// ---- per frame lists
class Batch{constructor(){this.d=new Float32Array(16*32);this.n=0} add(...v){if((this.n+1)*16>this.d.length){const e=new Float32Array(this.d.length*2);e.set(this.d);this.d=e}this.d.set(v,this.n++*16)}}
const layers=[...Array(7)].map(()=>new Map()), shad=[new Map(),new Map()], lights=new Batch(), glows=new Batch();
let cam={x:0,y:0,z:10,r:0},calls=0,drawn=0;
const bat=(M,k,t,m)=>{let b=M.get(k);if(!b){b=new Batch();M.set(k,b)}b.t=t;b.m=m;return b};
const W1=[1,1,1];
export function begin(c){ cam=c;frame++;for(const L of layers)for(const b of L.values())b.n=0;for(const L of shad)for(const b of L.values())b.n=0;lights.n=0;glows.n=0;drawn=0; if(frame%60===0)evict(); if(frame%600===0)for(const L of [...layers,...shad])for(const [k,b] of L)if(!b.n)L.delete(k) }
// draw picture `id` with its model origin at x,y. r in radians. o: a alpha, s size, sx stretch, tint, sway, sheet frame
export function sprite(lay,id,x,y,r=0,o={}){ const a=art[id]; if(!a) return; const s=o.s||1,sx=(o.sx||1)*s; let cx=x,cy=y; if(a.cx||a.cy){const c=Math.cos(r),q=Math.sin(r),u=a.cx*sx,v=a.cy*s;cx+=u*c-v*q;cy+=u*q+v*c} const al=o.a??1; if(al<.01) return; drawn++;
  const px=cam.z*Math.max(a.w,a.h)*s, far=px<(a.l?Math.max(a.l[2],a.l[3])*.62:0); const t=far&&!o.sheet?null:tex(o.sheet?id+'.'+o.sheet:id); const k=o.tint||W1; let w=a.w*sx,h=a.h*s; const shr=o.sh??.42;
  if(!t){ if(!a.l) return; if(o.tint&&a.m&&!far){} const l=a.l,iw=1/atlas.w,ih=1/atlas.h; const tk=o.tint?mixTint(a,k):W1; bat(layers[lay],'@',atlas.t,null).add(cx,cy,w,h,r,al,o.sway||0,shr,l[0]*iw,l[1]*ih,(l[0]+l[2])*iw,(l[1]+l[3])*ih,tk[0],tk[1],tk[2],1); return }
  let m=null; if(o.tint&&a.m) m=tex(o.sheet?id+'.'+o.sheet+'.m':id+'.m'); let u0=0,u1=1; if(o.sheet){const f=o.frames||8;u0=(o.f%f)/f;u1=u0+1/f; if(o.w){w=o.w*s;h=o.w*s*t.h/(t.w/f);cx=x;cy=y}}
  bat(layers[lay],t.n+(m?'*':''),t.t,m?.t).add(cx,cy,w,h,r,al,o.sway||0,shr,u0,0,u1,1,k[0],k[1],k[2],m?2:1); }
const mixTint=(a,k)=>a.m?[.35+k[0]*.75,.35+k[1]*.75,.35+k[2]*.75]:W1;
// raw picture (character parts and the like)
export function part(lay,t,x,y,w,h,r,o={}){ if(!t)return; const k=o.tint||W1; bat(layers[lay],t.n+(o.m?'*':'')+(o.k||''),t.t,o.m).add(x,y,w,h,r,o.a??1,o.sway||0,o.sh??.42,o.u0||0,0,o.u1??1,1,k[0],k[1],k[2],o.m?2:1) }
let sunI=0; export const setSun=v=>sunI=v; // 0..8, counterclockwise from the upper left in steps of 45 degrees
export function shadow(id,x,y,r=0,o={}){ const a=art[id]; if(!a) return; const tall=(a.ht||0)>2.6&&!o.low?1:0,s=o.s||1; const al=o.a??1; const T0=a.sw?tex(id+'.s'):null;
  if(T0){ let v=((sunI+r*4/Math.PI)%8+8)%8; const i=Math.floor(v),f=v-i; for(const [c,k] of [[i%8,Math.min(1,2-2*f)],[(i+1)%8,Math.min(1,2*f)]]){ if(k<.05) continue; const u=(c%4)/4,w=(c>>2)/2,e=.002; bat(shad[1],T0.n,T0.t).add(x,y,a.sw*s,a.sw*s,r,al*k,o.sway||0,tall,u+e,w+e,u+.25-e,w+.5-e,1,1,1,1) } return }
  if(!a.l) return; const d=Math.min(o.ht??a.ht,14)*.55*s,an=-(sunI*45+45)*Math.PI/180; // away from the sun
  const dx=-Math.cos(Math.PI+Math.PI/4-sunI*Math.PI/4)*d,dy=-Math.sin(Math.PI+Math.PI/4-sunI*Math.PI/4)*d; const c=Math.cos(r),q=Math.sin(r),u=a.cx*s,v=a.cy*s,l=a.l,iw=1/atlas.w,ih=1/atlas.h; const ns=o.low?2:Math.max(3,Math.min(28,Math.ceil(d/.22))); for(let i=1;i<=ns;i++){ const f=o.low?i*.42:i/ns*.9; bat(shad[0],'@',atlas.t).add(x+u*c-v*q+dx*f,y+u*q+v*c+dy*f,a.w*s,a.h*s,r,al*.92,o.sway||0,tall,l[0]*iw,l[1]*ih,(l[0]+l[2])*iw,(l[1]+l[3])*ih,1,1,1,1) } }
export const light=(x,y,w,h,r,c,i,ty=0)=>{ if(lights.n<900) lights.add(x,y,w,h,r,ty,0,0,c[0],c[1],c[2],i,0,0,0,0) };
export const glow=(x,y,w,c,i,ty=3,h=w,r=0)=>{ if(glows.n<700) glows.add(x,y,w,h,r,ty,0,0,c[0],c[1],c[2],i,0,0,0,0) };
function run(b,pr){ const n=b.n; if(!n) return; const st=16; gl.bindBuffer(gl.ARRAY_BUFFER,pr.b); gl.bufferData(gl.ARRAY_BUFFER,b.d.subarray(0,n*st),gl.STREAM_DRAW); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,n); calls++ }
function sprites(L,mode){ for(const b of L.values()){ if(!b.n) continue; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,b.t); if(b.m){gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,b.m);gl.uniform1i(P.spr.u.mk,1)} else gl.uniform1i(P.spr.u.mk,0); gl.uniform1i(P.spr.u.mode,mode); run(b,P.spr) } }
// env: time wind wet storm sun(0..1) amb[3] rain night cloud tint[3] vig flash fade; meshesBelow/inside: names in order
export function render(env,list,inner){ calls=0; const {w,h}=F.sc; const c=Math.cos(cam.r),s=Math.sin(cam.r),kx=2*cam.z/w,ky=2*cam.z/h; // screen right = (c,s) in the world, screen down = (-s,c)
  const V=[c*kx,s*ky,s*kx,-c*ky], M=[c/kx,s/kx,s/ky,-c/ky]; const cx=cam.x,cy=cam.y; const cu=(p,k)=>{gl.useProgram(p.p);const u=p.u; if(u.M){gl.uniform4f(u.M,...M);gl.uniform2f(u.O,cx,cy)} if(u.V){gl.uniform4f(u.V,...V);gl.uniform2f(u.O,cx,cy)} if(u.time)gl.uniform1f(u.time,env.time); if(u.wet)gl.uniform1f(u.wet,env.wet); if(u.zm)gl.uniform1f(u.zm,cam.z/(size().css||1)); if(p.v)gl.bindVertexArray(p.v)};
  // V maps world to clip: x' = dx*V.x+dy*V.z, y' = dx*V.y+dy*V.w
  V[0]=c*kx;V[2]=s*kx;V[1]=s*ky;V[3]=-c*ky; 
  gl.disable(gl.DEPTH_TEST);gl.enable(gl.BLEND);
  // shadows
  gl.bindFramebuffer(gl.FRAMEBUFFER,F.sh.f);gl.viewport(0,0,F.sh.w,F.sh.h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT); if(env.sun>.02){gl.blendEquation(gl.MAX);gl.blendFunc(gl.ONE,gl.ONE);cu(P.spr);gl.uniform1i(P.spr.u.t,0);gl.uniform1i(P.spr.u.m,4);gl.uniform1i(P.spr.u.sd,5);gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,null);gl.uniform1f(P.spr.u.wind,env.wind);sprites(shad[0],1);sprites(shad[1],2);gl.blendEquation(gl.FUNC_ADD)}
  gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,F.sh.t);
  // scene
  gl.bindFramebuffer(gl.FRAMEBUFFER,F.sc.mf||F.sc.f);gl.viewport(0,0,w,h);gl.disable(gl.BLEND); gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D_ARRAY,arr);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,idxT);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,distT);
  cu(P.ground); if(!P.ground.s){P.ground.s=1;gl.uniform1i(P.ground.u.idx,2);gl.uniform1i(P.ground.u.dst,3);gl.uniform1i(P.ground.u.tx,1);gl.uniform1fv(P.ground.u.ts,TILES.map(t=>art[t]?.w||4));gl.uniform1iv(P.ground.u.gm,GM.map(t=>TL[t]))} gl.uniform1f(P.ground.u.storm,env.storm);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA); const me=names=>{cu(P.mesh); if(!P.mesh.s){P.mesh.s=1;gl.uniform1i(P.mesh.u.tx,1);gl.uniform1fv(P.mesh.u.ts,TILES.map(t=>art[t]?.w||4))} for(const q of names){const nm=q.n||q,m=meshes[nm]; if(!m||!m.n) continue; gl.uniform1f(P.mesh.u.alpha,q.a??1); if(q.dry!==undefined)gl.uniform1f(P.mesh.u.wet,0); gl.bindVertexArray(m.v); gl.drawArrays(gl.TRIANGLES,0,m.n);calls++; if(q.dry!==undefined)gl.uniform1f(P.mesh.u.wet,env.wet)}};
  const sp=L=>{cu(P.spr);gl.uniform1i(P.spr.u.t,0);gl.uniform1i(P.spr.u.m,4);gl.uniform1i(P.spr.u.sd,5);gl.uniform1f(P.spr.u.wind,env.wind);gl.uniform1f(P.spr.u.sun,env.sun);gl.uniform2f(P.spr.u.rs,w,h);sprites(L,0)};
  me(list); sp(layers[0]);
  if(env.sun>.02){cu(P.shq);gl.uniform1i(P.shq.u.sd,5);gl.uniform1f(P.shq.u.sun,env.sun*.62);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
  if(inner?.length) me(inner); sp(layers[1]);sp(layers[2]);sp(layers[3]); sp(layers[4]);sp(layers[5]);sp(layers[6]);
  if(F.sc.mf){gl.bindFramebuffer(gl.READ_FRAMEBUFFER,F.sc.mf);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,F.sc.f);gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT,gl.NEAREST);gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.COLOR_ATTACHMENT0])}
  // light, stored at half strength
  gl.bindFramebuffer(gl.FRAMEBUFFER,F.li.f);gl.viewport(0,0,F.li.w,F.li.h);gl.clearColor(env.amb[0]*.5,env.amb[1]*.5,env.amb[2]*.5,1);gl.clear(gl.COLOR_BUFFER_BIT); if(env.room) {gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);me([env.room]);} gl.blendFunc(gl.ONE,gl.ONE);cu(P.light);run(lights,P.light);
  // final picture
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.disable(gl.BLEND);cu(P.comp);const u=P.comp.u;gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,F.sc.t);gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,F.li.t);gl.uniform1i(u.sc,0);gl.uniform1i(u.li,4); gl.uniform1i(u.cl,6); for(const k of ['rain','vig','clouds','flash','cloud','fade','sat'])if(u[k])gl.uniform1f(u[k],env[k]||0); gl.uniform3f(u.tint,...(env.tint||W1)); if(u.rs)gl.uniform2f(u.rs,W,H); if(u.rv)gl.uniform2f(u.rv,...(env.rv||[0,0])); gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  if(glows.n){gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);cu(P.light);run(glows,P.light)} }
export const toWorld=(sx,sy)=>{const d=size().css,dx=(sx*d-W/2)/cam.z,dy=(sy*d-H/2)/cam.z,c=Math.cos(cam.r),s=Math.sin(cam.r);return [cam.x+dx*c-dy*s,cam.y+dx*s+dy*c]};
export const toScreen=(x,y)=>{const d=size().css,dx=x-cam.x,dy=y-cam.y,c=Math.cos(cam.r),s=Math.sin(cam.r);return [((dx*c+dy*s)*cam.z+W/2)/d,((-dx*s+dy*c)*cam.z+H/2)/d]};
