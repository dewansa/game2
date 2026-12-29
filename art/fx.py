from ppl import *
from nat import *
from bld import *
from bld import V
import mathutils
def gmesh(w,h,a,b,H=None,mk_=None,dark=None,wet=None,sa=1.4,sb=1.2,ta=None,tb=None,ba=1,bb=1,res=900,cx=0,cy=0,wc=.42):
    "photo ground with per-point height, second texture, darkening and wetness"
    nx=res; ny=int(res*h/w); X,Y=np.meshgrid(np.linspace(cx-w/2,cx+w/2,nx),np.linspace(cy-h/2,cy+h/2,ny)); Z=H(X,Y) if H else 0*X
    m,nt,bs=lib._new(('gm',R.random())); N=nt.nodes; L=nt.links; g=N.new('ShaderNodeNewGeometry'); at_=N.new('ShaderNodeAttribute'); at_.attribute_name='col'; sp=N.new('ShaderNodeSeparateColor'); L.new(at_.outputs[0],sp.inputs[0]); C=[];NN=[]
    for n,s,t,br in((a,sa,ta,ba),(b,sb,tb,bb)):
        mp=N.new('ShaderNodeMapping'); q=1/(lib.DIM.get(n,2)*s); mp.inputs['Scale'].default_value=(q,q,q); L.new(g.outputs['Position'],mp.inputs[0]); o=[]
        for k in 'cn':
            i=N.new('ShaderNodeTexImage'); i.image=lib.img(n,k); L.new(mp.outputs[0],i.inputs[0]); o.append(i.outputs[0])
        hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=br; L.new(o[0],hs.inputs['Color']); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(hs.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*hexc(t or '#ffffff'),1); C.append(x.outputs[2]); NN.append(o[1])
    out=[]
    for P in(C,NN):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(sp.outputs[0],x.inputs[0]); L.new(P[0],x.inputs[6]); L.new(P[1],x.inputs[7]); out.append(x.outputs[2])
    d=N.new('ShaderNodeVectorMath'); d.operation='SCALE'; L.new(out[0],d.inputs[0]); L.new(sp.outputs[1],d.inputs['Scale']); L.new(d.outputs[0],bs.inputs['Base Color'])
    nm=N.new('ShaderNodeNormalMap'); L.new(out[1],nm.inputs[1]); inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; inv.use_clamp=True; L.new(sp.outputs[2],inv.inputs[1]); L.new(inv.outputs[0],nm.inputs[0]); L.new(nm.outputs[0],bs.inputs['Normal'])
    r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=.85; r.inputs[4].default_value=.03; L.new(sp.outputs[2],r.inputs[0]); L.new(r.outputs[0],bs.inputs['Roughness'])
    i=np.arange(nx*ny).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); o=mk(np.stack([X,Y,Z],-1).reshape(-1,3),F,m,smooth=True)
    f=lambda q,v:(np.clip(q(X,Y),0,3) if q else np.full(X.shape,v)).ravel(); M=f(mk_,0); D=f(dark,1); W=f(wet,0); D=D*(1-(1-wc)*np.minimum(W*1.3,1)); A=o.data.color_attributes.new('col','FLOAT_COLOR','POINT'); A.data.foreach_set('color',np.c_[M,D,W,1+0*M].astype(np.float32).ravel()); return o
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def dpoly(X,Y,P):
    d=1e9+0*X; 
    for a,b in zip(P[:-1],P[1:]): vx,vy=b[0]-a[0],b[1]-a[1]; t=np.clip(((X-a[0])*vx+(Y-a[1])*vy)/(vx*vx+vy*vy+1e-9),0,1); d=np.minimum(d,np.hypot(X-a[0]-t*vx,Y-a[1]-t*vy))
    return d
def sole(X,Y,x,y,a,s=1,side=1):
    c,q=math.cos(a),math.sin(a); u=((X-x)*c+(Y-y)*q)/s; v=(-(X-x)*q+(Y-y)*c)/s; u=u+side*.012*np.sin(v*18)
    f=np.hypot(u/.048,(v-.065)/.085); h=np.hypot(u/.036,(v+.095)/.05); br=np.hypot(u/.028,(v+.02)/.09); return np.minimum(np.minimum(f,h),br),v
def steps(p,n,st=.36,wid=.10,a0=0,turn=0):
    o=[]; a=a0; x,y=p
    for i in range(n): s=1 if i%2 else -1; o.append((x+s*wid*math.cos(a),y+s*wid*math.sin(a),a-s*.12,s)); x-=st*math.sin(a); y+=st*math.cos(a); a+=turn
    return o
def smoke(x,y,z,r,dx,dy,n=9,a=.16,col='#e6e8ea',seed=1):
    q=np.random.default_rng(seed)
    for i in range(n): t=i/(n-1); spot(x+dx*t+q.normal()*.12*r*(.3+t),y+dy*t+q.normal()*.12*r*(.3+t),r*(.28+1.0*t),col,a*(1.25-t*.85),rough=1,z=z+i*.05,sharp=.62,ns=1.8,seed=seed*7+i,noise=.6)
def spotl(p,t,e,col=(1,.88,.68),ang=60,bl=.6,size=.05):
    d=bpy.data.lights.new('s','SPOT'); d.energy=e; d.color=col; d.spot_size=math.radians(ang); d.spot_blend=bl; d.shadow_soft_size=size; o=bpy.data.objects.new('s',d); bpy.context.scene.collection.objects.link(o); o.location=p; o.rotation_euler=(mathutils.Vector(t)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler()
def ptl(p,e,col=(1,.8,.55),size=.1):
    d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=col; d.shadow_soft_size=size; o=bpy.data.objects.new('p',d); bpy.context.scene.collection.objects.link(o); o.location=p
def sky(s): 
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type=='BACKGROUND': n.inputs[1].default_value=s
def car_k(id,x,y,rot=0,**kw):
    t,s,k=V[id]; k=dict(k); k.pop('rack',None); k['g']=.012; k.update(kw)
    with at(x,y,rot): car(**k); roofkit(id)
def E_(id,t,sub,w,h=None,g=None,**k): return reg(id,t,'effects',w,h or w,g,sub=sub,px=k.pop('px',950),**k)
@E_('e01','Footprints in sand','They stay behind you on the beach',2.6)
def f():
    S=steps((-.55,-1.5),11,.40,.09,-.42,.02)+steps((.95,1.5),9,.40,.09,math.pi+.25,-.03)
    def H(X,Y):
        z=.035*fbm(X,Y,1.1,3,5)+.012*np.sin(X*14+Y*5+fbm(X,Y,2,1)*6)*.5
        for x,y,a,s in S: d,v=sole(X,Y,x,y,a,1,s); z=z-.022*(1-ss(.75,1.1,d))+.007*np.exp(-((d-1.3)/.22)**2)+.003*(1-ss(.8,1,d))*np.sign(np.sin(v*260))
        return z
    def D(X,Y):
        k=1+0*X
        for x,y,a,s in S: d,_=sole(X,Y,x,y,a,1,s); k=k-.16*(1-ss(.8,1.1,d))
        return k
    gmesh(3,3,'Ground080','Ground054',H,None,D,res=1100)
@E_('e02','Wet footprints','After you step in a puddle',2.6)
def f():
    S=steps((-.62,-.55),8,.38,.09,-.62,.0); pud=lambda X,Y:1-ss(.80,1.0,np.hypot((X+.85)/.62,(Y+.95)/.52)+.5*(fbm(X,Y,1.6,5)-.5))
    def W(X,Y):
        w=pud(X,Y)
        for i,(x,y,a,s) in enumerate(S): d,v=sole(X,Y,x,y,a,1,s); n=fbm(X,Y,14,2,4); w=np.maximum(w,(1-ss(.85,1.05,d+.25*(n-.5)))*ss(.18+.07*i,.30+.07*i,n+.12)*(.62-.045*i))
        return w
    gmesh(3,3,'concrete_pavement','concrete_pavement',None,None,None,W,sa=1,res=1000)
RP=[(R.uniform(-2.2,2.2),R.uniform(-2.2,2.2),R.uniform(.03,.26)) for _ in range(95)]
def ripple(X,Y,am=.0016):
    z=0*X
    for x,y,r in RP: d=np.hypot(X-x,Y-y)-r; z+=am*np.exp(-(d/.028)**2)*np.cos(d*150)*(1.2-r*3)
    return z
def drops(w,h,n,L=.22,z=(.4,4)):
    m=mat('#dfe8ee',.2,0,0,.15,alpha=.38); p=np.c_[R.uniform(-w/2,w/2,n),R.uniform(-h/2,h/2,n),R.uniform(*z,n)]
    for x,y,q in p: tube([[x,y,q],[x+.035*L/.2+x*.02,y-.05*L/.2+y*.02,q+L]],.0022,m,4)
def splash(P,z=.01):
    m=mat('#eef4f6',.1,0,0,.1,alpha=.7)
    for x,y in P: [cyl(x+R.normal()*.018,y+R.normal()*.018,z+R.uniform(0,.05),R.uniform(.002,.005),.004,m,8) for _ in range(9)]
@E_('e03','Puddles in rain','Drops make rings on the water',3.4,nosun=True,exposure=1.45)
def f():
    P=lambda X,Y:1-ss(.44,.50,fbm(X+3,Y+1,.42,11,4)); gmesh(4,4,'asphalt_02','asphalt_04',lambda X,Y:ripple(X,Y,.0024)*P(X,Y),None,None,lambda X,Y:.25+.75*P(X,Y),res=1300); drops(3.6,3.6,170); splash([(x,y) for x,y,r in RP[:70]])
@E_('e04','Heavy rain','15% of the time',7.5,5.2,nosun=True,exposure=1.55)
def f():
    P=lambda X,Y:1-ss(.45,.52,fbm(X+3,Y+1,.3,4,4)); gmesh(9,7,'asphalt_02','asphalt_04',lambda X,Y:ripple(X/1.8,Y/1.8,.004)*P(X,Y),None,None,lambda X,Y:.45+.55*P(X,Y),res=1300); sky(.42); car_k('v19',.2,-.2,90); drops(8,6,900,.34,(2,7)); splash([(R.uniform(-3.7,3.7),R.uniform(-2.6,2.6)) for _ in range(150)]); splash([(R.uniform(-1.6,1.6),R.uniform(-.8,.4)) for _ in range(50)],1.45)
@E_('e05','Steam from the exhaust','When it is cold',5.4,3.8,'asphalt',nosun=True,exposure=1.05)
def f(): car_k('v18',1.2,0,-90); smoke(-1.55,-.55,.35,.62,-1.5,.35,11,.34)
@E_('e06','Steam from a chimney','When it is cold',6,4.4,'lawn',el=30)
def f(): gable(.6,0,9,7,3,1.6,tex('grey_roof_01',1,tint='#8a7a70',bright=1.3)); chimney(.9,.8,3.7,1.4,.9,.9); smoke(.9,.8,5.4,.95,-2.6,.9,12,.34)
@E_('e07','Tire tracks in dirt','',5)
def f():
    c=[lambda Y:.9*np.sin(Y*.28)+.4,lambda Y:-1.9+.10*Y]
    def T(X,Y):
        k=0*X
        for g in c:
            for s in(-.74,.74): k=np.maximum(k,1-ss(.085,.13,np.abs(X-g(Y)-s)))
        return k
    def H(X,Y):
        t=T(X,Y); r=0*X
        for g in c:
            for s in(-.74,.74): u=X-g(Y)-s; r+=.012*np.exp(-((np.abs(u)-.15)/.03)**2)+t*.009*np.sign(np.sin(Y*95+np.abs(u)*55))*(np.abs(u)<.11)
        return .06*fbm(X,Y,.9,5)-.030*t+r
    gmesh(5.4,5.4,'dirt_floor','Ground003',H,None,lambda X,Y:1-.26*T(X,Y),res=1300); p=(R.random((2600,2))-.5)*5.2; p=p[T(p[:,0],p[:,1])<.1]; p=p[fbm(p[:,0],p[:,1],.8,9)>.56]; tuft(p,.10,('#5a6a2a','#a89a58'),.006)
@E_('e08','Skid marks','From drifting and hard braking',9)
def f():
    def D(X,Y):
        k=1+0*X; n=fbm(X*3,Y*.6,3,3)
        for s in(-.75,.75):
            u=np.abs(X-1.7-s-1.6*ss(-3,3,Y)*np.sin(Y*.5)); k-=.62*(1-ss(.08,.14,u))*ss(-3.8,-1.5,Y)*(1-ss(3.4,4.6,Y))*(.55+.8*n)
            r=np.hypot(X+2.6,Y+1.2); k-=.55*(1-ss(.09,.15,np.abs(r-2.1-s*.8)))*ss(-.6,.6,X+2.6+Y*.2)*(.5+.9*n)
        return np.clip(k,.18,1)
    gmesh(9.6,9.6,'asphalt_02','asphalt_04',None,None,D,res=1000,bb=.8); [mark(s-4.1,0,.10,30,'#c99a1c') for s in(-.09,.09)]; mark(4.2,0,.12,30)
@E_('e09','Headlights at night','',11.4,6.6,night=True,nosun=True,exposure=1.5,cx=-.4)
def f():
    road(tex('asphalt_02',1.3)); car_k('v19',-2.0,-.0,0) if 0 else None
def nightroad(rain=False):
    with at(0,0,90): fill(tex('asphalt_02',1.3)); [mark(s-1.9,0,.10,30,'#c99a1c') for s in(-.09,.09)]; mark(1.75,0,.12,30); box(2.3,0,0,.3,30,.13,tex('Concrete034',1),.02); box(4.6,0,0,4.3,30,.12,tex('concrete_pavement',1),.0)
S['e09']['fn']=lambda:(nightroad(),sun(az=120,el=50,e=.22,col=(.55,.7,1),ang=2),car_k('v19',-2.4,0,-90),[spotl((.62,s*.66,.62),(3.6,s*.95,-.1),900,(1,.93,.8),108,1.0) for s in(-1,1)],[box(-5.2,s*.62,.80,.06,.34,.05,lamp('#ff1808',9),.01) for s in(-1,1)],[ptl((-5.4,s*.62,.7),9,(1,.06,.03)) for s in(-1,1)],[box(.46,s*.66,.66,.08,.34,.05,lamp('#fff2d8',14),.02) for s in(-1,1)])
def carpair():
    car_k('v19',-1.35,0,0,color='#8c1a1c',dirt=2.6); car_k('v19',1.35,0,0,color='#8c1a1c',dirt=0)
    P=np.c_[R.uniform(.55,2.15,900),R.uniform(-2.2,2.2,900)]
@E_('e10','Dirty car, then clean after rain','Dirt roads make it dirty, rain washes it',6.4,6,'asphalt')
def f(): carpair()
@E_('e11','Grass swaying in the wind','Gusts move across it as waves',4)
def f(): fill(tex('Ground003',1)); blades(4.4,110000,.30,'#46661f','#b0b45e',.008,lean=lambda p:np.c_[1.0*ss(.30,.75,fbm(p[:,0]+p[:,1]*.4,p[:,1]*.45,.8,8,2))+.2,-.3*ss(.3,.75,fbm(p[:,0],p[:,1],.8,8,2))])
def daypart():
    fill(blend('Grass001','Grass004',1.2,1.2,.22,.42,.62,ba=1.25,bb=.95),60); slab(3.4,0,3.4,14,tex('Concrete034',1.5,bright=.8)); gable(-3.6,1.6,8,6.4,3,1.5,tex('grey_roof_01',1,tint='#8a7a70',bright=2.3),rot=90); slab(-1.2,-4.2,5,1.1,tex('concrete_pavement',1)); car_k('v21',3.4,-1.2,0); tree(1.6,4.2,'#24421a','#6a8a38',n=26000,x=-1.4,y=-6) if 0 else bush(.7,-2.2,.7); bush(.7,2.6,.6); bush(.7,.6,.6); bush(5.9,3,.9); bush(6.1,-3.2,.8)
    cyl(5.6,.2,0,.06,3.4,black()); soft(5.6,.2,3.4,.4,.4,.2,mat('#caccca',.3),.5)
for i,(t,s,az,el,e,col,sk,ex) in enumerate((('Sunrise','2 minutes',62,16,3.6,(1,.74,.55),.5,.95),('Day','15 minutes',135,57,3.8,(1,.93,.82),.75,.12),('Sunset','2 minutes',205,15,4.2,(1,.52,.26),.38,1.05),('Night','7 minutes, can be skipped by sleeping',0,0,0,None,.6,1.5))):
    def mkf(az=az,el=el,e=e,col=col,sk=sk):
        def f():
            daypart()
            if e: sky(sk); sun(az=az,el=el,e=e,col=col,ang=1.5)
            else: sun(az=120,el=50,e=.10,col=(.55,.7,1),ang=2); spotl((5.6,.2,3.3),(5.2,.2,0),650,(1,.74,.42),150,.6,.1); [box(-.42,y,1.2,.05,1.1,1.0,lamp('#ffcf80',5),0) for y in(0,3.4)]; [spotl((-.5,y,1.7),(1.6,y,0),160,(1,.76,.45),120,.9,.3) for y in(0,3.4)]
        return f
    E_(f'e{12+i}',t,s,14,10,nosun=True,exposure=ex,night=(e==0))(mkf())
def aerial():
    fill(blend('Grass001','Grass004',9,9,.03,.42,.62,ba=1.2,bb=.95),400); rd=tex('asphalt_02',4)
    for x in(-34,6,46): plane(x,0,.02,9,200,rd); plane(x,0,.03,.25,200,mat('#c99a1c'))
    for y in(-26,22): plane(0,y,.025,300,9,rd); plane(0,y,.035,300,.25,mat('#c99a1c'))
    q=np.random.default_rng(4); T=['#8a6a5a','#6a6e74','#a08a70','#5a5048','#9a5a44']
    for x in(-52,-20,-6,20,33,60):
        for y in(-44,-12,5,38): 
            hip(x+q.uniform(-1,1),y+q.uniform(-1,1),12,9,3,2.2,tex('grey_roof_01',2,tint=T[q.integers(5)],bright=1.6),rot=0)
            for _ in range(3): bush(x+q.uniform(-7,7),y+7+q.uniform(-1.5,1.5),q.uniform(1,2),n=700)
@E_('e16','Exploration clouds','They cover places you have not visited',110,76,exposure=.05)
def f():
    aerial(); m=mat('#f2f4f6',1,sss=.0); q=np.random.default_rng(3)
    from scipy.ndimage import gaussian_filter
    n=1300; X,Y=np.meshgrid(np.linspace(-62,62,n),np.linspace(-44,44,int(n*.71))); wx=X+16*(fbm(X,Y,.05,11,5)-.5)*2; wy=Y+16*(fbm(X,Y,.05,12,5)-.5)*2; d=np.hypot((wx-4)/36,(wy+2)/25)
    f=lambda ox,oy,o=7:.62*fbm(wx+ox,wy+oy,.045,2,o)+.38*(1-np.abs(fbm(wx+ox,wy+oy,.11,6,o)-.5)*2)*.62
    den=f(0,0); den=(den-den.mean())/den.std(); t=ss(.62,1.35,d+.16*den); sd=gaussian_filter(den,3)-gaussian_filter(np.roll(den,(-9,9),(0,1)),5); big=gaussian_filter(den,26)
    a=np.clip(t*(1.25+.12*den),0,1); a=ss(.08,.9,a)*.985; c=np.clip(.72+.17*sd+.08*big+.05*den,.34,1.0); mm,nt,bs=lib._new(('cloud',1)); at_=nt.nodes.new('ShaderNodeAttribute'); at_.attribute_name='col'; em=nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value=1.45; nt.links.new(at_.outputs[0],em.inputs[0]); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(at_.outputs['Alpha'],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
    i=np.arange(X.size).reshape(X.shape); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); o=mk(np.stack([X,Y,0*X+16],-1).reshape(-1,3),F,mm,smooth=True); A=o.data.color_attributes.new('col','FLOAT_COLOR','POINT'); cc=c.ravel(); A.data.foreach_set('color',np.c_[cc*.97,cc*.985,cc,a.ravel()].astype(np.float32).ravel())
@E_('e17','Door closing','Open, half way, closed',6.2,2.1)
def f():
    fill(tex('oak_wood_planks',1)); wl=mat('#e4e0d6',.7,bump=.05); d=tex('Planks021',.7,bright=.9)
    for i,a in enumerate((92,45,0)):
        x=-1.8+i*1.8; box(x-.67,.1,0,.44,.16,2.4,wl,.0); box(x+.67,.1,0,.44,.16,2.4,wl,0); [box(x+s*.44,.1,0,.03,.2,2.2,mat('#f0eee8',.5),.004) for s in(-1,1)]
        with at(x-.42,.04,-a): box(.42,0,0,.84,.045,2.1,d,.004); [cyl(.77,s*.045,1,.025,.02,steel()) for s in(-1,1)]; [tube([[.77,s*.06,1.0],[.66,s*.06,1.0]],.011,steel()) for s in(-1,1)]
# ---------------- page 1, as the game would show it
RUT=[[(3.0+.72*s+.0,6.2),(3.05+.72*s,3.5),(2.9+.72*s,1.0),(2.75+.72*s,-.6)] for s in(-1,1)]+[[(5.6+.72*s,6.2),(5.0+.72*s,2),(5.3+.72*s,-2),(6.2+.72*s,-6.2)] for s in(-1,1)]
def ptop(P,n=30): 
    P=np.array(P,float); t=np.linspace(0,1,len(P)); from scipy.interpolate import CubicSpline; return CubicSpline(t,P)(np.linspace(0,1,n))
@reg('s01','Your page 1 scene','scene',17,10.6,None,sub='',px=2300,samples=20,el=50)
def scene():
    RR=[ptop(p) for p in RUT]
    def T(X,Y): return np.max([1-ss(.09,.15,dpoly(X,Y,p)) for p in RR],0)
    def gr(X,Y): return ss(.47,.70,fbm(X*.6+2,Y*1.5,.42,21,6)+.30*(fbm(X,Y,3.2,12,5)-.5)+.16*ss(-1.2,-3.6,X+.32*Y)-.10*ss(1.5,4,X)*0-.2*(1-ss(.5,1.4,np.abs(dpoly(X,Y,RR[0])))))
    q=np.random.default_rng(8); fp=steps((-1.9,.1),4,.42,.09,-1.7)+steps((.2,-2.6),6,.42,.09,.12)
    def foot(X,Y): return np.max([1-ss(.8,1.1,sole(X,Y,x,y,a,1,s)[0]) for x,y,a,s in fp],0)
    def H(X,Y): t=T(X,Y); b=np.min([np.abs(dpoly(X,Y,p)-.17) for p in RR],0); return .07*fbm(X,Y,.6,5)-.028*t+.010*np.exp(-(b/.035)**2)+.005*t*np.sign(np.sin(Y*80))-.008*foot(X,Y)
    gmesh(18,11.4,'dirt_floor','Grass004',H,lambda X,Y:gr(X,Y)*.85*(1-.85*T(X,Y)),lambda X,Y:(1-.24*T(X,Y)-.14*foot(X,Y))*(.86+.28*fbm(X,Y,.25,31,3)),sa=1.5,sb=1.1,ta='#d8d2c4',tb='#d2c69a',res=1500)
    p=np.c_[q.uniform(-8.6,8.6,60000),q.uniform(-5.4,5.4,60000)]; g=gr(p[:,0],p[:,1])*(1-T(p[:,0],p[:,1])); k=q.random(len(p))<g*.8+.012*(T(p[:,0],p[:,1])<.1); tuft(p[k],.115,('#4c5f28','#b5a868'),.0065,z=.03)
    with at(-4.75,.0,19): trailer_home(W=3.5,L=10.4)
    a19=math.radians(19)
    def tr(x,y): return -4.75+x*math.cos(a19)-y*math.sin(a19),x*math.sin(a19)+y*math.cos(a19)
    dx,dy=tr(1.80,1.35)
    with at(dx,dy,-28): box(.45,0,.55,.9,.06,1.95,mat('#8b8d84',.5),.01); cyl(.8,-.05,1.5,.03,.03,steel())
    sx,sy=tr(2.22,.72)
    with at(sx,sy,19): wp=tex('weathered_planks',.7); box(0,0,0,.85,1.0,.42,wp,.01); box(.58,0,0,.36,1.0,.22,wp,.01)
    
    with at(z=.045): stones([(-1.75,.05),(-1.35,-.55),(-.75,-.12),(-.30,-.62)],tex('rock_face',.7,bright=1.7,sat=.25))
    
    ac(-1.85,1.72,.0,.95,.95,1,-20); ac(-.55,-2.75,0,1.0,1.0,1,-8); agave(-2.65,2.35,.62) if 0 else agave(-2.85,2.75,.60); agave(-.75,-4.15,.72); agave(7.0,3.3,.42)
    F1=[(-4.0,3.75),(-2.0,3.5),(-.72,1.95),(-.05,.45)]; F2=[(.02,-.95),(.42,-2.3),(.62,-3.7),(.35,-4.9),(-.2,-5.9)]
    for F in(F1,F2): [fence(*u,*v,'rail') for u,v in zip(F[:-1],F[1:])]
    with at(.02,-.95,3): [box(.55,0,z,1.05,.04,.1,wood(.5,rot=90,bright=1.2),.008) for z in(.35,.85)]; [box(x,.03,.2,.08,.03,.85,wood(.5,bright=1.2),.005) for x in(.08,.55,1.02)]
    crate(1.35,1.25,1.05,-8)
    with at(.72,.28,-34): person('reach',**PL)
    with at(2.62,-2.72,167): 
        t,s,k=V['v01']; k=dict(k); k.pop('rack',None); k['g']=.02; car(**k); roofkit('v01'); L=5.05; [box(s*.84,-L/2-.02,.86,.24,.10,.12,lamp('#e01008',1.6),.01) for s in(-1,1)]; [ptl((s*.84,-L/2-.22,.7),1.6,(1,.07,.03)) for s in(-1,1)]
    [rock(q.uniform(-1,8.4),q.uniform(-5.2,5.2),q.uniform(.02,.075)) for _ in range(46)]
if __name__=='__main__': main()
