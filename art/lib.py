import bpy,numpy as np,math,json,os,random
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); DIM=json.load(open(HERE+'/dims.json'))
R=np.random.default_rng(1)
_m={}
def reset():
    global R
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    for b in (bpy.data.meshes,bpy.data.curves,bpy.data.materials):
        for x in list(b): b.remove(x)
    _m.clear(); R=np.random.default_rng(1)
    return R
def hexc(h):
    if not isinstance(h,str): return tuple(h)[:3]
    h={'carbon':'#0f1012','vinyl':'#1c1510'}.get(h,h).lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
# ---------- materials
def _new(key):
    m=bpy.data.materials.new(str(key)[:50]); m.use_nodes=True
    _m[key]=m; nt=m.node_tree; return m,nt,nt.nodes['Principled BSDF']
def mat(col='#888888',rough=.5,metal=0,coat=0,emit=0,spec=.5,trans=0,alpha=1,noise=0,nscale=8,bump=0,bscale=40,sheen=0,sss=0):
    key=('p',str(col),rough,metal,coat,emit,spec,trans,alpha,noise,nscale,bump,bscale,sheen,sss)
    if key in _m: return _m[key]
    m,nt,b=_new(key); c=hexc(col); I=b.inputs
    I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.04; I['Specular IOR Level'].default_value=spec
    I['Transmission Weight'].default_value=trans; I['Alpha'].default_value=alpha; I['Sheen Weight'].default_value=sheen
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.02,.008,.004)
    if emit: I['Emission Color'].default_value=(*c,1); I['Emission Strength'].default_value=emit
    N=nt.nodes; Lk=nt.links
    if noise:
        g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nscale; n.inputs['Detail'].default_value=8
        n.inputs['Roughness'].default_value=.65
        Lk.new(g.outputs['Position'],n.inputs['Vector'])
        r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.3; r.inputs['From Max'].default_value=.7
        r.inputs['To Min'].default_value=1-noise; r.inputs['To Max'].default_value=1+noise*.5; Lk.new(n.outputs['Fac'],r.inputs['Value'])
        x=N.new('ShaderNodeVectorMath'); x.operation='SCALE'; x.inputs[0].default_value=c; Lk.new(r.outputs[0],x.inputs['Scale']); Lk.new(x.outputs[0],I['Base Color'])
    if bump:
        g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=6
        Lk.new(g.outputs['Position'],n.inputs['Vector']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.02
        Lk.new(n.outputs['Fac'],u.inputs['Height']); Lk.new(u.outputs[0],I['Normal'])
    return m
def smat(col,st='#6b5a48',amt=.7,scale=1.2,rough=.5,metal=0,lo=.52,hi=.70,nz=.06):
    "painted surface with irregular dirt / rust patches"
    key=('s',col,st,amt,scale,rough,metal,lo,hi)
    if key in _m: return _m[key]
    m,nt,b=_new(key); N=nt.nodes; L=nt.links; g=N.new('ShaderNodeNewGeometry'); f=[]
    for sc,d in((scale,10),(scale*9,6)):
        q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=.7; q.inputs['Distortion'].default_value=.4; L.new(g.outputs['Position'],q.inputs['Vector']); f.append(q)
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; r.inputs[4].default_value=amt; L.new(f[0].outputs[0],r.inputs[0])
    v=N.new('ShaderNodeMapRange'); v.inputs[1].default_value=.3; v.inputs[2].default_value=.7; v.inputs[3].default_value=1-nz*2; v.inputs[4].default_value=1+nz; L.new(f[1].outputs[0],v.inputs[0])
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*hexc(col),1); x.inputs[7].default_value=(*hexc(st),1)
    y=N.new('ShaderNodeVectorMath'); y.operation='SCALE'; L.new(x.outputs[2],y.inputs[0]); L.new(v.outputs[0],y.inputs['Scale']); L.new(y.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def paint(col,rough=.25): return mat(col,rough,0,1)
def chrome(): return mat('#d8d8da',.08,1)
def steel(): return mat('#a8aaad',.32,1)
def rubber(): return mat('#161616',.8)
def black(r=.45): return mat('#0c0c0d',r)
def glass(col='#0a1014',a=.55): 
    return mat(col,.03,0,0,0,.6,0,a)
def lamp(col='#fff4dc',e=0): return mat(col,.08,0,1,e)
def img(n,s):
    p=f'{HERE}/tex/{n}_{s}.jpg'
    for i in bpy.data.images:
        if i.filepath==p: return i
    i=bpy.data.images.load(p)
    if s!='c': i.colorspace_settings.name='Non-Color'
    return i
def tex(n,scale=1,tint=None,mix=1,rot=0,rough=None,nrm=1,bright=1,sat=1,stain=0,stcol='#3a3028',stscale=.6,off=(0,0),coat=0,metal=0,contrast=0):
    """photo-scanned CC0 material; UVs are metres; scale>1 = bigger pattern"""
    key=('t',n,scale,str(tint),mix,rot,rough,nrm,bright,sat,stain,stcol,stscale,off,coat,metal,contrast)
    if key in _m: return _m[key]
    m,nt,b=_new(key); N=nt.nodes; L=nt.links
    uv=N.new('ShaderNodeUVMap'); mp=N.new('ShaderNodeMapping'); s=1/(DIM.get(n,2)*scale)
    mp.inputs['Scale'].default_value=(s,s,s); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); mp.inputs['Location'].default_value=(*off,0)
    L.new(uv.outputs[0],mp.inputs[0])
    def im(k):
        t=N.new('ShaderNodeTexImage'); t.image=img(n,k); L.new(mp.outputs[0],t.inputs[0]); return t
    c=im('c').outputs[0]
    h=N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=bright; L.new(c,h.inputs['Color']); c=h.outputs[0]
    if contrast:
        bc=N.new('ShaderNodeBrightContrast'); bc.inputs['Contrast'].default_value=contrast; L.new(c,bc.inputs[0]); c=bc.outputs[0]
    if tint:
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=mix
        L.new(c,x.inputs[6]); x.inputs[7].default_value=(*[min(v*1.0,4) for v in hexc(tint)],1); c=x.outputs[2]
    if stain:
        g=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=stscale; q.inputs['Detail'].default_value=9; q.inputs['Roughness'].default_value=.62
        L.new(g.outputs['Position'],q.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.48; r.inputs['From Max'].default_value=.72
        r.inputs['To Max'].default_value=stain; L.new(q.outputs['Fac'],r.inputs['Value'])
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MIX'; L.new(r.outputs[0],x.inputs[0]); L.new(c,x.inputs[6]); x.inputs[7].default_value=(*hexc(stcol),1); c=x.outputs[2]
    L.new(c,b.inputs['Base Color'])
    if rough is None and os.path.exists(f'{HERE}/tex/{n}_r.jpg'): L.new(im('r').outputs[0],b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value=.6 if rough is None else rough
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Metallic'].default_value=metal
    if nrm:
        q=N.new('ShaderNodeNormalMap'); q.inputs[0].default_value=nrm; L.new(im('n').outputs[0],q.inputs[1]); L.new(q.outputs[0],b.inputs['Normal'])
    return m
def tcol(n,k='c'):pass
def blend(a,b,sa=1,sb=1,scale=.25,lo=.4,hi=.6,ta=None,tb=None,rough=.8,ba=1,bb=1,mask=None):
    "two photo-scanned grounds mixed by large noise; hides tiling"
    key=('bl',a,b,sa,sb,scale,lo,hi,ta,tb,ba,bb)
    if key in _m: return _m[key]
    m,nt,bs=_new(key); N=nt.nodes; L=nt.links; g=N.new('ShaderNodeNewGeometry'); C=[];NN=[]
    for n,s,t,br in((a,sa,ta,ba),(b,sb,tb,bb)):
        mp=N.new('ShaderNodeMapping'); q=1/(DIM.get(n,2)*s); mp.inputs['Scale'].default_value=(q,q,q); L.new(g.outputs['Position'],mp.inputs[0]); o=[]
        for k in 'cn':
            i=N.new('ShaderNodeTexImage'); i.image=img(n,k); L.new(mp.outputs[0],i.inputs[0]); o.append(i.outputs[0])
        h=N.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=br; L.new(o[0],h.inputs['Color']); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(h.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*hexc(t or '#ffffff'),1); C.append(x.outputs[2]); NN.append(o[1])
    q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=scale; q.inputs['Detail'].default_value=9; q.inputs['Roughness'].default_value=.68; L.new(g.outputs['Position'],q.inputs['Vector'])
    r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; L.new(q.outputs['Fac'],r.inputs[0])
    out=[]
    for P in(C,NN):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(r.outputs[0],x.inputs[0]); L.new(P[0],x.inputs[6]); L.new(P[1],x.inputs[7]); out.append(x.outputs[2])
    L.new(out[0],bs.inputs['Base Color']); nm=N.new('ShaderNodeNormalMap'); L.new(out[1],nm.inputs[1]); L.new(nm.outputs[0],bs.inputs['Normal']); bs.inputs['Roughness'].default_value=rough; return m
# ---------- meshes
def mk(v,f,m,uv=None,smooth=False,name='o'):
    """v Nx3; f = Mx4/Mx3 array or list of lists; uv per-vertex Nx2 or None=box projection in metres"""
    v=np.asarray(v,np.float32); me=bpy.data.meshes.new(name)
    if isinstance(f,np.ndarray): k=f.shape[1]; li=f.ravel().astype(np.int32); st=np.arange(len(f),dtype=np.int32)*k; 
    else: li=np.array([i for q in f for i in q],np.int32); ln=[len(q) for q in f]; st=np.concatenate([[0],np.cumsum(ln)[:-1]]).astype(np.int32)
    me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel())
    me.loops.add(len(li)); me.loops.foreach_set('vertex_index',li)
    me.polygons.add(len(st)); me.polygons.foreach_set('loop_start',st)
    me.update(calc_edges=True); me.validate()
    if len(me.loops)==len(li):
        u=me.uv_layers.new(name='UVMap')
        if uv is not None: d=np.asarray(uv,np.float32)[li]
        else:
            n=np.empty(len(st)*3,np.float32); me.polygons.foreach_get('normal',n); n=np.abs(n.reshape(-1,3)); ax=np.argmax(n+np.array([0,0,.02]),1)
            cnt=np.diff(np.append(st,len(li))); A=np.repeat(ax,cnt); p=v[li]
            d=np.where((A==2)[:,None],p[:,:2],np.where((A==0)[:,None],p[:,[1,2]],p[:,[0,2]]))
        u.data.foreach_set('uv',d.astype(np.float32).ravel())
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o
def rotz(p,a,c=(0,0)):
    a=math.radians(a); p=np.array(p,float); x=p[...,0]-c[0]; y=p[...,1]-c[1]
    q=p.copy(); q[...,0]=c[0]+x*math.cos(a)-y*math.sin(a); q[...,1]=c[1]+x*math.sin(a)+y*math.cos(a); return q
def bev(o,w,seg=3):
    if w>0:
        b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(30)
        o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); b.harden_normals=True
    return o
def box(x,y,z,sx,sy,sz,m,b=.01,rot=0,seg=2):
    "centre x,y ; z = bottom"
    X=sx/2;Y=sy/2
    v=np.array([[-X,-Y,0],[X,-Y,0],[X,Y,0],[-X,Y,0],[-X,-Y,sz],[X,-Y,sz],[X,Y,sz],[-X,Y,sz]])
    f=np.array([[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
    o=mk(v,f,m); o.location=(x,y,z); o.rotation_euler[2]=math.radians(rot)
    return bev(o,min(b,sx*.45,sy*.45,sz*.45),seg)
def soft(x,y,z,sx,sy,sz,m,e=.35,rot=0,nz=.0,n=40,tilt=(0,0),nf=5,ez=None):
    "puffy cushion: superellipsoid with wrinkles; z=bottom"
    ez=ez or max(e,.45)
    u=np.linspace(-math.pi,math.pi,2*n,endpoint=False); w=np.linspace(-math.pi/2,math.pi/2,n)
    U,Wv=np.meshgrid(u,w); s=lambda a,k:np.sign(a)*np.abs(a)**k
    P=np.stack([s(np.cos(Wv),ez)*s(np.cos(U),e)*sx/2,s(np.cos(Wv),ez)*s(np.sin(U),e)*sy/2,s(np.sin(Wv),ez)*sz/2],-1).reshape(-1,3)
    if nz:
        q=P*nf/max(sx,sy,.01)*2; ph=R.random(6)*9
        dd=(np.sin(q[:,0]*2.1+ph[0]+1.5*np.sin(q[:,1]*1.7+ph[1]))*np.sin(q[:,1]*2.6+ph[2])+.6*np.sin(q[:,0]*4.3+q[:,1]*3.1+ph[3]+np.sin(q[:,1]*5+ph[4])))
        P=P*(1+nz*dd[:,None]); 
    idx=np.arange(2*n*n).reshape(n,2*n); a=idx[:-1]; b=idx[1:]
    F=np.stack([a,np.roll(a,-1,1),np.roll(b,-1,1),b],-1).reshape(-1,4)
    o=mk(P,F,m,uv=P[:,:2]+[x,y],smooth=True); o.location=(x,y,z+sz/2); o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot)); return o
def lathe(prof,x,y,z,m,seg=48,smooth=True,b=0):
    p=np.array(prof,float); n=len(p); a=np.linspace(0,2*math.pi,seg,endpoint=False)
    V=np.stack([p[:,0,None]*np.cos(a),p[:,0,None]*np.sin(a),np.repeat(p[:,1,None],seg,1)],-1).reshape(-1,3)
    i=np.arange(n*seg).reshape(n,seg); A=i[:-1];B=i[1:]
    F=np.stack([A,np.roll(A,-1,1),np.roll(B,-1,1),B],-1).reshape(-1,4)
    o=mk(V,F,m,uv=V[:,:2]+[x,y],smooth=smooth); o.location=(x,y,z)
    if smooth: 
        e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(35)
    return o
def cyl(x,y,z,r,h,m,seg=48,b=.004,r2=None):
    r2=r if r2 is None else r2; b=min(b,r*.4,h*.4)
    return lathe([(0,0),(r-b,0),(r,b),(r2,h-b),(r2-b*.3,h-b*.3),(r2-b,h),(0,h)],x,y,z,m,seg)
def tube(pts,r,m,seg=10,closed=False):
    P=np.array(pts,float); n=len(P)
    T=np.gradient(P,axis=0) if not closed else np.roll(P,-1,0)-np.roll(P,1,0)
    T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    up=np.where(np.abs(T[:,2:3])>.9,np.array([[1,0,0.]]),np.array([[0,0,1.]]))
    A=np.cross(T,up); A/=np.linalg.norm(A,axis=1)[:,None]; B=np.cross(T,A)
    a=np.linspace(0,2*math.pi,seg,endpoint=False); rr=np.broadcast_to(np.asarray(r,float),(n,))[:,None,None]
    V=(P[:,None]+rr*(A[:,None]*np.cos(a)[None,:,None]+B[:,None]*np.sin(a)[None,:,None])).reshape(-1,3)
    i=np.arange(n*seg).reshape(n,seg); a_,b_=(i,np.roll(i,-1,0)) if closed else (i[:-1],i[1:])
    F=np.stack([a_,np.roll(a_,-1,1),np.roll(b_,-1,1),b_],-1).reshape(-1,4)
    f=[list(q) for q in F]
    if not closed: f+= [list(i[0][::-1]),list(i[-1])]
    return mk(V,f,m,smooth=True)
def ring(x,y,z,Rr,r,m,seg=48,sx=1,sy=1):
    a=np.linspace(0,2*math.pi,seg,endpoint=False); return tube(np.stack([x+Rr*sx*np.cos(a),y+Rr*sy*np.sin(a),0*a+z],-1),r,m,closed=True)
def prism(pts,z0,z1,m,b=0):
    P=np.array(pts,float); n=len(P)
    if np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])<0: P=P[::-1]
    V=np.vstack([np.c_[P,np.full(n,z0)],np.c_[P,np.full(n,z1)]])
    f=[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]
    return bev(mk(V,f,m),b)
def quad(pts,m,uv=None): return mk(np.array(pts,float),[list(range(len(pts)))],m,uv)
def plane(x,y,z,sx,sy,m): return quad([[x-sx/2,y-sy/2,z],[x+sx/2,y-sy/2,z],[x+sx/2,y+sy/2,z],[x-sx/2,y+sy/2,z]],m)
def grid(x0,x1,y0,y1,nx,ny,fn,m,smooth=True):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); Z=fn(X,Y)
    i=np.arange(nx*ny).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    return mk(np.stack([X,Y,Z],-1).reshape(-1,3),F,m,uv=np.stack([X,Y],-1).reshape(-1,2),smooth=smooth)
_font={}
def text(s,size,x,y,z,m,ext=.01,rot=0,bold=True,align='CENTER'):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.extrude=ext; c.align_x=align; c.align_y='CENTER'
    p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    for q in ('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',p):
        if os.path.exists(q): c.font=bpy.data.fonts.load(q,check_existing=True); break
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler[2]=math.radians(rot); c.materials.append(m); return o
def fbm(X,Y,s=1,seed=0,o=5):
    from scipy.ndimage import map_coordinates
    r=np.random.default_rng(seed); g=r.random((64,64)); t=0*X; a=1; T=0
    for k in range(o):
        t=t+a*map_coordinates(g,[(Y*s*2**k+k*7.3)%64,(X*s*2**k+k*3.1)%64],order=1,mode='grid-wrap'); T+=a; a*=.55
    return t/T
def spot(x,y,r,col='#0c0a09',alpha=.7,rough=.4,z=.006,sx=1,sy=1,sharp=.35,ns=3.0,seed=None,metal=0,noise=.55):
    "soft irregular stain / puddle"
    sd=float(R.random()*50) if seed is None else seed
    m,nt,b=_new(('spot',x,y,r,col,sd)); N=nt.nodes; L=nt.links; u=N.new('ShaderNodeUVMap'); vl=N.new('ShaderNodeVectorMath'); vl.operation='LENGTH'; L.new(u.outputs[0],vl.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['W'].default_value=sd; n.inputs['Scale'].default_value=ns; n.inputs['Detail'].default_value=6; L.new(u.outputs[0],n.inputs['Vector'])
    a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=noise*2; L.new(n.outputs[0],a.inputs[0]); L.new(vl.outputs['Value'],a.inputs[2])
    q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=.72+noise-.0; q.inputs[2].default_value=.72+noise-sharp; q.inputs[4].default_value=alpha; L.new(a.outputs[0],q.inputs[0])
    b.inputs['Base Color'].default_value=(*hexc(col),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; L.new(q.outputs[0],b.inputs['Alpha'])
    X=r*sx*1.35;Y=r*sy*1.35; return mk([[x-X,y-Y,z],[x+X,y-Y,z],[x+X,y+Y,z],[x-X,y+Y,z]],[[0,1,2,3]],m,uv=np.array([[-1.35,-1.35],[1.35,-1.35],[1.35,1.35],[-1.35,1.35]]))
# many small leaves/blades in one mesh. shape: list of (along, halfwidth)
def leaves(pos,d,L,W,m,shape=((0,.1),(.35,1),(.7,.7),(1,0.02)),droop=.3,up=None,cols=None,fold=.15,name='leaf'):
    pos=np.asarray(pos,float); d=np.asarray(d,float); d=d/(np.linalg.norm(d,axis=1)[:,None]+1e-9); N=len(pos)
    L=np.broadcast_to(np.asarray(L,float),(N,)); W=np.broadcast_to(np.asarray(W,float),(N,))
    u=np.tile([0,0,1.],(N,1)) if up is None else np.asarray(up,float)
    s=np.cross(d,u); s/=np.linalg.norm(s,axis=1)[:,None]+1e-6; nn=np.cross(s,d); k=len(shape); V=np.empty((N,k,3,3))
    for i,(t,w) in enumerate(shape):
        c=pos+d*(L*t)[:,None]; c[:,2]-=droop*L*t*t
        V[:,i,1]=c; V[:,i,0]=c-s*(W*w/2)[:,None]+nn*(W*w*fold)[:,None]; V[:,i,2]=c+s*(W*w/2)[:,None]+nn*(W*w*fold)[:,None]
    b=np.arange(N)[:,None]*k*3; fs=[]
    for i in range(k-1):
        for j in range(2): fs.append(b+np.array([[i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j]]))
    F=np.stack(fs,1).reshape(-1,4); o=mk(V.reshape(-1,3),F,m,uv=np.zeros((N*k*3,2)),smooth=True,name=name)
    if cols is not None:
        a=o.data.color_attributes.new('col','FLOAT_COLOR','POINT'); c=np.repeat(np.asarray(cols,float),k*3,0); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
    return o
def leafmat(rough=.45,tr=.35):
    key=('leaf',rough,tr)
    if key in _m: return _m[key]
    m,nt,b=_new(key); a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='col'; nt.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    t=nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(a.outputs[0],t.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr
    out=nt.nodes['Material Output']; nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(t.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],out.inputs[0]); return m
def vary(c1,c2,n,p=1,j=.12):
    t=R.random(n)[:,None]**p; c=np.array(hexc(c1))*(1-t)+np.array(hexc(c2))*t; return np.clip(c*(1+j*(R.random((n,1))*2-1)),0,1)
# heightfield with per-vertex material
def hfmat():
    key=('hf',)
    if key in _m: return _m[key]
    m,nt,b=_new(key); N=nt.nodes; L=nt.links
    a=N.new('ShaderNodeAttribute'); a.attribute_name='base'; p=N.new('ShaderNodeAttribute'); p.attribute_name='props'; e=N.new('ShaderNodeAttribute'); e.attribute_name='emit'
    s=N.new('ShaderNodeSeparateColor'); L.new(p.outputs[0],s.inputs[0]); L.new(a.outputs[0],b.inputs['Base Color']); L.new(s.outputs[0],b.inputs['Roughness']); L.new(s.outputs[1],b.inputs['Metallic'])
    L.new(a.outputs['Alpha'],b.inputs['Coat Weight']); b.inputs['Coat Roughness'].default_value=.03
    L.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1
    t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.72,.76,.76,1); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02
    fr=N.new('ShaderNodeFresnel'); gn=N.new('ShaderNodeNewGeometry'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1.4; mr.inputs[4].default_value=1/1.4; L.new(gn.outputs['Backfacing'],mr.inputs[0]); L.new(mr.outputs[0],fr.inputs[0]); q=N.new('ShaderNodeMixShader'); L.new(fr.outputs[0],q.inputs[0]); L.new(t.outputs[0],q.inputs[1]); L.new(g.outputs[0],q.inputs[2])
    x=N.new('ShaderNodeMixShader'); L.new(s.outputs[2],x.inputs[0]); L.new(b.outputs[0],x.inputs[1]); L.new(q.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); return m
def hf(X,Y,Z,inside,F,zlow=.13):
    ny,nx=X.shape; i=np.arange(nx*ny).reshape(ny,nx)
    keep=inside>-1e-6; q=keep[:-1,:-1]|keep[:-1,1:]|keep[1:,1:]|keep[1:,:-1]
    Zc=np.where(keep,Z,zlow)
    f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1)[q]
    o=mk(np.stack([X,Y,Zc],-1).reshape(-1,3),f,hfmat(),uv=np.stack([X,Y],-1).reshape(-1,2),smooth=True); me=o.data
    for n,arr in (('base',np.concatenate([F['col'],F['coat'][...,None]],-1)),('props',np.stack([F['rough'],F['metal'],F['glass'],0*F['glass']+1],-1)),('emit',np.concatenate([F['emit'],0*F['coat'][...,None]+1],-1))):
        a=me.color_attributes.new(n,'FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.clip(arr,0,50).astype(np.float32).ravel())
    return o
# ---------- render
def setup(samples=14,sunrot=0,exposure=.25,night=False):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.08; s.render.use_persistent_data=False
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transparent_max_bounces=12; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exposure
    w=s.world or bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputWorld'); b=nt.nodes.new('ShaderNodeBackground'); nt.links.new(b.outputs[0],o.inputs[0])
    if night: b.inputs[0].default_value=(.02,.035,.08,1); b.inputs[1].default_value=.5
    else:
        e=nt.nodes.new('ShaderNodeTexEnvironment'); p=HERE+'/tex/sky1k.hdr'; p=p if os.path.exists(p) else HERE+'/tex/sky.hdr'
        e.image=next((i for i in bpy.data.images if i.filepath==p),None) or bpy.data.images.load(p)
        mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs[0],mp.inputs[0]); mp.inputs['Rotation'].default_value[2]=math.radians(sunrot); nt.links.new(mp.outputs[0],e.inputs[0])
        mn=nt.nodes.new('ShaderNodeVectorMath'); mn.operation='MINIMUM'; mn.inputs[1].default_value=(6,6,6); nt.links.new(e.outputs[0],mn.inputs[0]); nt.links.new(mn.outputs[0],b.inputs[0]); b.inputs[1].default_value=.75
def sun(az=135,el=57,e=3.8,ang=1.0,col=(1,.93,.82)):
    "az: compass-math angle the light comes FROM (135=upper left)"
    d=bpy.data.lights.new('sun','SUN'); d.energy=e; d.angle=math.radians(ang); d.color=col; o=bpy.data.objects.new('sun',d); bpy.context.scene.collection.objects.link(o)
    a=math.radians(az);l=math.radians(el); v=Vector((math.cos(a)*math.cos(l),math.sin(a)*math.cos(l),math.sin(l))); o.rotation_euler=v.to_track_quat('Z','Y').to_euler(); return o
def shoot(path,w,h,px=1000,cx=0,cy=0,transparent=False,top=120):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h); c.clip_end=500; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=(cx,cy,top); s.camera=o
    k=px/max(w,h); s.render.resolution_x=round(w*k); s.render.resolution_y=round(h*k); s.render.resolution_percentage=100; s.render.film_transparent=transparent
    s.render.image_settings.file_format='PNG' if transparent else 'JPEG'; s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'; s.render.image_settings.quality=93; s.render.filepath=path; bpy.ops.render.render(write_still=True)
