from bld import *
from boats import cleat,wheel
def T_(id,t,sub='',s=4,cat='textures',**k): return reg(id,t,cat,s,s,None,sub=sub,px=900,**k)
def fill(m,s=30,z=0): plane(0,0,z,s,s,m)
def blades(w,n,L,c1,c2,wd=.006,lean=None,x=0,y=0,h=None,z=0,mask=None):
    p=(R.random((n,2))-.5)*[w,h or w]
    if mask is not None: p=p[mask(p)]; n=len(p)
    a=R.random(n)*2*np.pi; d=np.c_[np.cos(a)*.55,np.sin(a)*.55,R.uniform(.5,1.3,n)]
    if lean is not None: d[:,:2]=d[:,:2]*.5+lean(p)
    c=vary(c1,c2,n,j=.25); leaves(np.c_[p+[x,y],np.full(n,z)],d,R.uniform(.55,1.2,n)*L,wd,leafmat(.5,.3),shape=((0,1),(.55,.8),(1,.05)),droop=.45,cols=c,fold=.1)
def cracks(n,w=8,l=2,wd=.018,m=None,z=.004,seed=2):
    r=np.random.default_rng(seed); m=m or mat('#0e0d0c',.9)
    for i in range(n):
        p=(r.random(2)-.5)*w; a=r.random()*6.28; P=[p]
        for k in range(int(l/.12)): a+=r.normal()*.45; p=p+.12*np.array([math.cos(a),math.sin(a)]); P.append(p)
        P=np.array(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; ww=(wd*r.uniform(.3,1,len(P)))[:,None]; ww[0]=ww[-1]=.001; q=len(P); mk(np.c_[np.vstack([P+N*ww,P-N*ww]),np.full(2*q,z+i*2e-5)],[[i_,q+i_,q+i_+1,i_+1] for i_ in range(q-1)],m)
def patch(x,y,w,d,m,seal=True,z=.006):
    k=28; a=np.linspace(0,2*np.pi,k,endpoint=False); e=.22; s=lambda v:np.sign(v)*np.abs(v)**e; P=np.c_[x+w/2*s(np.cos(a))*(1+.02*R.normal(size=k)),y+d/2*s(np.sin(a))*(1+.02*R.normal(size=k))]; prism(P,-.02,z,m,.004)
    if seal: tube(np.c_[P,np.full(k,z-.012)],.028,mat('#0b0b0b',.35),8,True)
LN=lambda c='#dedcd2',w=.35:smat(c,'#6d6a64',w,4,.7,lo=.42,hi=.6)
def mark(x,y,w,d,c='#dedcd2',wear=.35,rot=0,z=.008): box(x,y,z-.01,w,d,.01,LN(c,wear),0,rot)
@T_('t01','Perfect grass','Freshly mown, with stripes',3)
def f(): fill(tex('Grass001',1,bright=.9)); blades(3.3,150000,.045,'#274d12','#5f9a2c',.005,lean=lambda p:np.c_[0*p[:,0],np.where(np.floor(p[:,0]/.75)%2==0,1.1,-1.1)])
@T_('t02','Normal grass','',3)
def f():
    fill(tex('Grass004',1,bright=.9)); blades(3.3,110000,.07,'#2f4f16','#7d9a3c',.006); n=260; p=(R.random((n,2))-.5)*3.2; 
    q=np.repeat(p[:90],6,0); a=np.tile(np.arange(6)*np.pi/3,90); leaves(np.c_[q,np.full(len(q),.03)],np.c_[np.cos(a),np.sin(a),0*a+.3],.05,.03,leafmat(),cols=vary('#3f7020','#6aa03a',len(q)))
    q=np.repeat(p[90:105],14,0); a=np.tile(np.arange(14)*2*np.pi/14,15); leaves(np.c_[q,np.full(len(q),.07)],np.c_[np.cos(a),np.sin(a),0*a+.2],.022,.009,leafmat(),cols=vary('#e8c020','#f0d040',len(q)),shape=((0,.6),(1,.8)))
@T_('t03','Dry grass','',3)
def f(): fill(blend('withered_grass','dirt',1,1,.6)); blades(3.3,70000,.08,'#8a7638','#cdb878',.006)
@T_('t04','Tall wild grass','',3)
def f(): fill(tex('Ground003',1)); blades(3.4,60000,.32,'#4d6420','#a8a45a',.009)
def road(m,lines_=True,edge=True):
    fill(m)
    if lines_:
        for s in(-.09,.09): mark(s,0,.10,30,'#c99a1c')
        if edge:
            for s in(-3.6,3.6): mark(s,0,.12,30)
@T_('t05','New road','',9)
def f(): road(tex('clean_asphalt',1.2,bright=.62))
@T_('t06','Older road','',9)
def f():
    fill(blend('asphalt_02','asphalt_04',1.3,1.3,.35,.45,.7,bb=.75)); [mark(s,0,.10,30,'#b99a4c',.95) for s in(-.09,.09)]; [mark(s,0,.12,30,'#c5c2b6',.95) for s in(-3.6,3.6)]; cracks(26,9,3)
    for x in(-2.6,-1.1,1.1,2.6): plane(x,0,.004,.5,30,mat('#1b1a19',.6,alpha=.22))
@T_('t07','Concrete road','',9)
def f():
    fill(tex('Concrete034',1.6,bright=.72,tint='#e8e2d6',stain=.35,stcol='#5b554c')); j=mat('#25231f',.9); [box(0,y,-.02,30,.035,.026,j,0) for y in(-4,0,4)]; box(0,0,-.02,.035,30,.026,j,0); [mark(s,0,.10,30,'#c99a1c',.5) for s in(-.13,.13)]; cracks(6,8,2.4,.012); [plane(x,0,.004,.6,30,mat('#2b2926',.6,alpha=.16)) for x in(-2.6,-1.1,1.1,2.6)]
def tarsnake(x,y,a,l,k,w=.03,z=-.010):
    "crack filled with hot tar: thin, wandering, slightly raised and glossy"
    q=np.random.default_rng(int(k)); n=int(l/.03)+3; t=np.linspace(0,1,n); ph=q.random(6)*6.28; from_=l*(.022*np.sin(t*l*2.1+ph[0])+.012*np.sin(t*l*5.3+ph[1])+.006*np.sin(t*l*12+ph[2])+.003*np.sin(t*l*27+ph[3])); from_-=np.linspace(from_[0],from_[-1],n); X=x+t*l*math.cos(a)-from_*math.sin(a)*2.2; Y=y+t*l*math.sin(a)+from_*math.cos(a)*2.2
    T=np.gradient(np.c_[X,Y],axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; ww=(w*(1+.3*np.sin(np.arange(n)*.31+k)+.22*np.sin(np.arange(n)*.83+2*k)).clip(.45,1.9))[:,None]; ww[0]=ww[-1]=.004
    P=np.c_[X,Y]; mk(np.c_[np.vstack([P+N*ww,P-N*ww]),np.full(2*n,.0045+k*3e-5)],[[i,n+i,n+i+1,i+1] for i in range(n-1)],smat('#1a1918','#44423e',.6,9,.5,0,.42,.66))
def cutpatch(x,y,w,d,m,k=0,rot=0,seal=.035,z=.0025,wear=.35):
    "saw-cut asphalt repair: straight edges, thin worn tar seal, tyre-polished surface level with the road"
    q=np.random.default_rng(int(k)+50); c=np.array([[-w/2,-d/2],[w/2,-d/2],[w/2,d/2],[-w/2,d/2]])+q.normal(size=(4,2))*.018; P=[]
    for i in range(4):
        a,b=c[i],c[(i+1)%4]; n=max(4,int(np.linalg.norm(b-a)/.07)); t=np.arange(n)/n; P.append(a+(b-a)*t[:,None]+q.normal(size=(n,2))*.0045)
    P=np.vstack(P); P=rotz(np.c_[P,0*P[:,0]],rot)[:,:2]+[x,y]; n=len(P); h=z+k*1.2e-4; mk(np.c_[P,np.full(n,h)],[list(range(n))],m)
    C=P.mean(0); T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; o=(seal*(.8+.3*np.sin(np.arange(n)*.23+k)+.2*np.sin(np.arange(n)*.71+2*k)).clip(.3,1.7))[:,None]
    mk(np.c_[np.vstack([P+N*o,P-N*o*.45]),np.full(2*n,h+.0008)],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],smat('#171615','#4a4845',wear*1.6,5,.5,0,.45,.65))
def wheelpaths(a=.035,xs=(-2.75,-1.15,1.15,2.75)): [plane(x,0,.0062+j*2e-5,.2+j*.11,30,mat('#141312',.5,alpha=a)) for x in xs for j in range(6)]
def patched(P=9,per=None):
    fill(blend('asphalt_02','asphalt_04',1.4,1.4,.3,.42,.72,ba=1.0,bb=.8)) 
    old=lambda b:tex('asphalt_02',1.0,bright=b,rot=90,stain=.3,stcol='#6a6762',stscale=1.2); new=lambda b:blend('asphalt_02','asphalt_04',.75,.8,.9,.4,.7,ta='#c8ccd4',tb='#c8ccd4',ba=b*.62,bb=b*.55)
    def f():
        # a long utility trench, then square repairs of different ages, one repair cut into an older one
        cutpatch(-1.75,.2,.95,7.2,new(.98),1,0,.03); cutpatch(1.9,2.3,1.9,1.35,old(.66),2,0,.04); cutpatch(2.25,1.95,.8,.75,new(.72),3,0,.03); cutpatch(1.55,-2.35,1.5,2.3,new(1.12),4,0,.028,wear=.6); cutpatch(-3.1,-2.7,.75,.8,old(.72),5,0,.03); cutpatch(.05,-.2,.7,.62,new(.80),6,0,.03)
        for i,(x,y,a,l) in enumerate(((.55,3.4,-1.45,3.3),(-.9,2.9,-1.7,2.4),(2.7,-.2,2.9,2.3),(3.2,.9,-1.6,1.9),(-3.0,1.6,-1.3,2.9),(-.6,-1.6,-1.2,1.7),(.35,-1.35,.25,.75),(-3.5,-1.4,.12,1.2),(2.9,-3.3,1.5,1.5))): tarsnake(x,y,a,l,i+3,.017+.007*(i%3))
        cracks(9,7,1.6,.006,seed=11)
    (per(f,P) if per else f())
@T_('t08','Patched road','Repairs of different ages, with sealed cracks',9)
def f():
    patched(); wheelpaths(); [mark(s,0,.10,30,'#b99a4c',.85,z=.0075) for s in(-.09,.09)]; [mark(s,0,.12,30,'#c5c2b6',.8,z=.0075) for s in(-3.6,3.6)]
@T_('t09','Highway','',14)
def f():
    fill(tex('asphalt_04',1.4,bright=.6)); [mark(0+x,y,.13,3) for x in(-1.85,1.85) for y in(-10.5,-1.5,7.5)] ; mark(-5.5,0,.15,30,'#c99a1c'); mark(5.5,0,.15,30); box(-6.6,0,0,.18,30,.5,tex('Concrete034',1),.03)
@T_('t10','Crosswalk','',9)
def f(): fill(tex('asphalt_02',1.4,bright=.85)); [mark(-3.6+i*.9,.6,.45,3.0,wear=.5) for i in range(9)]; mark(0,-2.2,9,.4,wear=.5)
@T_('t11','Parking lot','',10)
def f(): fill(tex('asphalt_02',1.4,bright=1.05)); [mark(-5.2+i*2.6,1,.11,5.2,wear=.6) for i in range(5)]; [spot(-3.9+i*2.6+R.uniform(-.2,.2),1.8+R.uniform(-.6,.6),R.uniform(.35,.7),'#0c0a09',.8,rough=.25) for i in range(4)]; [box(-3.9+i*2.6,3.4,0,1.7,.16,.12,mat('#b5b2a8',.8,noise=.2),.03) for i in range(4)]
@T_('t12','Dirt road','With tire tracks',8)
def f():
    m=tex('dirt_floor',1.5,bright=.72,sat=.85); grid(-5,5,-5,5,500,500,lambda X,Y:sum(-.10*np.exp(-((X-c-.12*np.sin(Y*.7))/.17)**2)*(1+.25*np.sin(Y*2*np.pi/.11+np.abs(X-c)*30)) for c in(-1.5,-.1,.35,1.7))+.03*fbm(X,Y,1.2,4),m)
    blades(8,26000,.09,'#6d7030','#b8a868',.007,mask=lambda p:(np.abs(p[:,0])>2.9+.5*np.sin(p[:,1]*1.7))&(R.random(len(p))<np.clip((np.abs(p[:,0])-2.6),0,1)))
def simp(id,t,m,s=4,sub='',f2=None):
    @T_(id,t,sub,s)
    def f(): 
        fill(m()); 
        if f2: f2()
simp('t13','Gravel',lambda:blend('Gravel022','gravel_floor',1,1,.6,.5,.8),3)
simp('t14','Dirt',lambda:blend('dirt','dirt_floor',1,1.3,.5,.45,.7,bb=.8),4)
simp('t15','Mud',lambda:tex('brown_mud_03',1.2,rough=.28,bright=.75),3)
simp('t16','Cracked dry ground',lambda:tex('mud_cracked_dry_03',1.2,bright=.85),4)
simp('t17','Beach sand',lambda:blend('Ground080','Ground054',1.2,1.2,.5),4)
simp('t18','Wet sand',lambda:tex('damp_beach_sand',1.2,rough=.18,bright=.85,tint='#e0c8a0'),4)
simp('t19','Forest floor',lambda:blend('forest_leaves_02','forest_floor',1,1,.5),4)
simp('t20','Farm field',lambda:tex('farm_furrows',1,rot=90),5)
simp('t21','Rock',lambda:tex('rock_boulder_dry',1.6),5)
simp('t22','Sidewalk',lambda:tex('concrete_pavement',1.4,bright=1.2),4)
simp('t23','Brick paving',lambda:tex('herringbone_pavement',1.0,tint='#e0a890',bright=1.6),3)
simp('t24','Cobblestone',lambda:tex('cobblestone_floor_04',1),3)
simp('t25','Patio tiles',lambda:tex('patio_tiles',1.2),4)
simp('t26','Stone slabs',lambda:tex('large_grey_tiles',1.2),4)
simp('t27','Boardwalk',lambda:tex('Planks037A',1.3,bright=1.6),4)
simp('t28','Red clay track',lambda:tex('red_laterite_soil_stones',1.3,bright=1.3),4)
simp('t29','Wood chips',lambda:tex('wood_chips',1,bright=1.4),3)
for i,(t,m,s) in enumerate((('Oak floor',lambda:tex('WoodFloor051',1.2),4),('Dark wood floor',lambda:tex('Planks012',1.2),4),('Herringbone parquet',lambda:tex('herringbone_parquet',1),4),('Marble floor',lambda:tex('marble_01',1.4,bright=1.15,sat=.4),4),('Checkered tile',lambda:tex('Tiles074',1.2,rough=.15),3),('Mosaic tile',lambda:tex('square_tiles_02',.8),2),('Beige carpet',lambda:tex('dirty_carpet',1,sat=0,bright=1) if 0 else mat('#a89a84',.95,noise=.18,nscale=60,bump=.9,bscale=170),2),('Red carpet',lambda:tex('Carpet015',.8,tint='#d87878'),2),('Workshop floor',lambda:tex('concrete_floor_painted',1.4,bright=1.2),4),('Terracotta floor',lambda:tex('interior_tiles',1.1),3))): simp(f't{30+i}',t,m,s,'Indoors')
W_=lambda id,t,sub,s,**k:reg(id,t,'water',s,s,None,sub=sub,px=900,**k)
def coast(x0,foam=True):
    # sand slopes into water; foam lines
    pass
def seamat(deep='#0b4a58',shal='#4fb0a8',sand='#c9b184',edge=0,wid=5,rot=0):
    key=('sea',deep,shal,edge,wid)
    if key in lib._m: return lib._m[key]
    m,nt,b=lib._new(key); N=nt.nodes; L=nt.links; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0])
    def math_(op,a,b_,c=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b_,c)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L.new(v,n.inputs[i])
        return n.outputs[0]
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.35; n1.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],n1.inputs['Vector'])
    y=math_('ADD',s.outputs[1],math_('MULTIPLY',math_('SUBTRACT',n1.outputs['Fac'],.5),3.2)); t=math_('DIVIDE',math_('SUBTRACT',edge,y),wid)  # 0 at shore, 1 deep
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*hexc('#5a4628'),1); e[1].position=1; e[1].color=(*hexc(deep),1)
    for p,c in((.004,'#6b5638'),(.03,'#a89468'),(.10,'#8f9d78'),(.32,shal),(.65,'#1f7f86')): q=e.new(p); q.color=(*hexc(c),1)
    L.new(t,r.inputs[0])
    v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=2.6; dn=N.new('ShaderNodeTexNoise'); dn.inputs['Scale'].default_value=1.7; dn.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],dn.inputs['Vector']); mv=N.new('ShaderNodeVectorMath'); mv.operation='MULTIPLY_ADD'; mv.inputs[1].default_value=(.9,.9,.9); L.new(dn.outputs['Color'],mv.inputs[0]); L.new(g.outputs['Position'],mv.inputs[2]); L.new(mv.outputs[0],v.inputs['Vector'])
    lace=math_('SUBTRACT',1,math_('SMOOTH_MIN',math_('MULTIPLY',v.outputs['Distance'],7),1,.1))
    def band(c,w): return math_('MAXIMUM',math_('SUBTRACT',1,math_('DIVIDE',math_('ABSOLUTE',math_('SUBTRACT',t,c),0),w)),0)
    f=math_('ADD',math_('MULTIPLY',band(.0,.045),1.6),math_('MULTIPLY',lace,math_('ADD',math_('MULTIPLY',band(.12,.14),1.3),band(.52,.11)))); f=math_('MINIMUM',f,1)
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0]); L.new(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.85,.9,.9,1); L.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.07
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.6; n2.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],n2.inputs['Vector']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.3; u.inputs['Distance'].default_value=.3; L.new(n2.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(math_('MAXIMUM',math_('GREATER_THAN',t,-.015),math_('MULTIPLY',math_('MINIMUM',math_('MAXIMUM',math_('MULTIPLY',math_('ADD',t,.2),12),0),1),.55)),mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0]); return m
@W_('w01','Beach shoreline','Waves with foam on wet sand',16)
def f(): fill(tex('Ground080',1.6),60); fill(mat('#7a6442',.15,alpha=.0),1,-.1); fill(seamat(edge=2.0,wid=9),60,.02)
@W_('w02','Deep ocean','',14)
def f(): fill(water('#06303c','#0a4a58',.6,.04,.5),200)
@W_('w03','Shallow sea','You can see the sand below',10)
def f(): fill(water('#3fa8a0','#79c8b4',.9,.03,.22),200)
@W_('w04','River','',12)
def f():
    fill(blend('Ground003','rocks_ground_02',1.2,1.4,.5),60); a=np.linspace(-9,9,60); path(np.c_[.9*np.sin(a*.45),a],6.4,tex('rocks_ground_02',1.2,rough=.2,bright=.6),.01); path(np.c_[.9*np.sin(a*.45),a],5.2,water('#2a4a3c','#3f6a58',1.6,.03,.3),.03); [rock(.9*math.sin(y*.45)+s*R.uniform(2.3,3.1),y,R.uniform(.25,.6)) for s in(-1,1) for y in np.arange(-6,6.1,.8)]; blades(13,30000,.25,'#3f5a1c','#8a9a48',.009,mask=lambda p:np.abs(p[:,0]-.9*np.sin(p[:,1]*.45))>3.3)
@W_('w05','Swimming pool','',9)
def f(): fill(tex('patio_tiles',1.2)); pool(0,0,6.6,4); [tube([[s,2.3,.9],[s,2.05,.95],[s,1.8,.2]],.025,chrome()) for s in(-.25,.25)]; lounger(-2,-3.3,180); lounger(-.9,-3.3,180); ring(1.6,.4,.16,.42,.14,mat('#e8a020',.35))
@W_('w06','Storm sea','',14)
def f(): fill(water('#1c2c30','#3a4c4c',.45,.1,.95),200)
@W_('w07','Wooden dock','',9)
def f(): fill(water(),200); planks(0,0,2.4,14,1.0,s=1.2,rot=90); planks(2.7,1.5,3.2,1.4,1.0,s=1.2); [cyl(x,y,0,.15,1.5,tex('bark_brown_02',.4)) for x in(-1.25,1.25) for y in(-3.6,-.2,3.4)]; [ring(1.25,y,1.2,.2,.03,mat('#c8b890',.9)) for y in(-3.6,3.4)]; cleat(4,2,1.0); ring(-.5,2.6,1.05,.26,.04,mat('#c8b890',.9)); ring(-.5,2.6,1.08,.17,.04,mat('#c8b890',.9))
@W_('w08','Buoy','',3)
def f(): fill(water(),200); lathe([(0,1.5),(.1,1.45),(.16,.7),(.6,.45),(.75,.2),(.7,-.1)],0,0,0,mat('#c8281c',.4)); lathe([(.36,.62),(.60,.46)],0,0,.005,mat('#e8e6e0',.4)); cyl(0,0,1.5,.07,.12,lamp('#ffe080',.6))
def rock(x,y,r,z=0,m=None,h=.6): 
    o=soft(x,y,z-r*.25,r*2,r*1.6,r*2*h,m or tex('rock_boulder_dry',1.2,bright=.8),.85,rot=R.uniform(0,180),nz=.07,n=36,nf=3); return o
# ---- plants
def P_(id,t,sub,s,g='lawn',**k): return reg(id,t,'plants',s,s,g,sub=sub,px=900,**k)
def tree(r,h,c1,c2,n=46000,k=70,ls=.17,flat=.55,x=0,y=0,shape=None,seed=1,br=True,trans=.35,gap=.0):
    q=np.random.default_rng(seed); a=np.arange(k)*2.39996+q.normal(size=k)*.25; rr=r*.86*np.sqrt((np.arange(k)+.5)/k)*(1+q.normal(size=k)*.07); C=np.c_[x+rr*np.cos(a),y+rr*np.sin(a),h+r*flat*np.sqrt(np.clip(1-(rr/r)**2,0,1))+q.normal(size=k)*.18]
    cr=r*q.uniform(.17,.30,k)*(1.1 if r>2 else 1); i=q.choice(k,n,p=cr**2/np.sum(cr**2)); d=q.normal(size=(n,3)); d[:,2]=np.abs(d[:,2])*.9; d/=np.linalg.norm(d,axis=1)[:,None]; P=C[i]+d*(cr[i]*q.uniform(.55,1.05,n))[:,None]*[1,1,.75]
    e=d*.7+q.normal(size=(n,3))*.6; e[:,2]-=.15; c=vary(c1,c2,n,j=.2); lum=.55+.45*((P[:,2]-C[i][:,2])/(cr[i]+1e-6)).clip(0,1); c=c*(1.35*lum*q.uniform(.75,1.15,k)[i])[:,None]
    leaves(P,e,ls*q.uniform(.6,1.2,n),ls*.6,leafmat(.4,trans),cols=c,shape=shape or ((0,.15),(.4,1),(1,.05)))
    bk=tex('bark_brown_02',.6,bright=.8); lathe([(r*.09,0),(r*.055,h*.4),(r*.04,h)],x,y,0,bk,16)
    if br: [tube([[x,y,h*.7],[x+(C[j,0]-x)*.5,y+(C[j,1]-y)*.5,h*.95],C[j]-[0,0,cr[j]*.3]],[r*.03,r*.018,r*.006],bk,7) for j in range(0,k,2)]
def palm(x,y,L=2.7,n=20,h=7,c=('#2c4f16','#86a03c'),dead=2,seed=3):
    q=np.random.default_rng(seed); st=mat('#8a8a48',.6); PP=[];DD=[];LL=[];CC=[]
    for i in range(n):
        a=i*2.39996; el=1.0-1.25*(i/n); l=L*q.uniform(.85,1.1); t=np.linspace(0,1,64); rad=l*(t*math.cos(el*.8)); z=h+l*(t*math.sin(el)-.75*t**2.2); bend=.12*q.normal()*t**2*l; X=x+rad*math.cos(a)-bend*math.sin(a); Y=y+rad*math.sin(a)+bend*math.cos(a); Q=np.c_[X,Y,z]; tube(Q[::4],np.linspace(.035,.006,16),st,6)
        T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; S_=np.cross(T,[0,0,1.]); S_/=np.linalg.norm(S_,axis=1)[:,None]
        for s in(-1,1): PP.append(Q[5:]); DD.append(S_[5:]*s*.9+T[5:]*.65+[0,0,-.12]+q.normal(size=(59,3))*.06); LL.append(L*.26*np.sin(np.pi*np.clip(t[5:]*.9+.08,0,1))**.6); CC.append(vary(*c,59) if i<n-dead else vary('#8a6a34','#b89a58',59))
    leaves(np.vstack(PP),np.vstack(DD),np.concatenate(LL),.045,leafmat(.35,.25),shape=((0,.6),(.3,1),(.75,.7),(1,.05)),droop=.35,cols=np.vstack(CC)); lathe([(.24,0),(.17,.4),(.14,h*.98)],x,y,0,tex('palm_tree_bark',.5),16); [soft(x+.22*math.cos(b),y+.22*math.sin(b),h-.25,.2,.2,.2,mat('#6a4a20',.5),.9) for b in(.5,2.4,4.2)]
@P_('g01','Palm tree','',7.5,'sand')
def f(): palm(0,0)
@P_('g02','Fan palm','',5,'lawn')
def f():
    P=[];D=[];Cc=[]
    for i in range(26):
        a=i*2.4; l=.75+.85*(i/26); c=np.array([l*math.cos(a),l*math.sin(a),3.4-1.0*(i/26)**2]); tube([[0,0,3.0],c],.018,mat('#7a8a3a',.6),6); b=np.linspace(-1.35,1.35,26)+a; P.append(np.tile(c,(26,1))); D.append(np.c_[np.cos(b),np.sin(b),0*b-.05-.25*(i/26)]); Cc.append(vary('#2f5520','#7f9a48',26))
    leaves(np.vstack(P),np.vstack(D),.72,.07,leafmat(.4,.25),shape=((0,.4),(.5,1),(1,.03)),droop=.25,cols=np.vstack(Cc)); cyl(0,0,0,.2,3,tex('palm_tree_bark',.5))
tr=lambda id,t,sub,s,g='lawn',**k:P_(id,t,sub,s,g)(lambda:tree(**k))
tr('g03','Oak tree','',11,r=4.4,h=4,c1='#1d3310',c2='#5a7a2a')
tr('g04','Maple tree','',9.5,r=3.7,h=4,c1='#2a4a14',c2='#7a9a34',ls=.2,seed=4)
tr('g05','Autumn tree','',9,r=3.5,h=4,c1='#8a2c0c',c2='#e09a20',ls=.19,seed=5)
tr('g06','Olive tree','',6.5,'dirt',r=2.3,h=2,c1='#4a5a3a',c2='#98a582',ls=.10,n=40000,seed=6)
tr('g07','Purple flowering tree','',8,r=3.0,h=3.5,c1='#5a3a9a',c2='#a88ad8',ls=.12,seed=7,n=50000)
@P_('g08','Pine tree','',8,'grass')
def f():
    P=[];D=[];C=[];bk=tex('bark_brown_02',.6)
    for lv in range(11):
        z=1.2+lv*.75; r=3.1*(1-lv/11.5); m=11-lv//2
        for i in range(m):
            a=2*np.pi*i/m+lv*1.1+R.normal()*.08; l=r*R.uniform(.85,1.08); t=np.linspace(.08,1,int(26*l/3)+6); Q=np.c_[l*t*math.cos(a),l*t*math.sin(a),z-.28*l*t+.1*t**2]; tube(Q[::3],np.linspace(.035,.006,len(Q[::3])),bk,5)
            for sgn in(-1,1):
                for k,p in enumerate(Q[2:]):
                    sl=l*.30*(1-t[k+2]*.75); b=a+sgn*.95; u=np.linspace(.05,1,9); q=p+np.c_[u*sl*math.cos(b),u*sl*math.sin(b),-.1*u]
                    for s2 in(-1,1): e=b+s2*R.uniform(.5,1.0,9); P.append(q); D.append(np.c_[np.cos(e),np.sin(e),R.uniform(-.1,.5,9)]); C.append(vary('#12301a','#4a6a38',9)*(.6+.6*t[k+2]))
    leaves(np.vstack(P),np.vstack(D),.13,.03,leafmat(.5,.1),shape=((0,.8),(.6,1),(1,.1)),cols=np.vstack(C)); lathe([(.2,0),(.03,9.4)],0,0,0,bk,12)
@P_('g09','Cypress','',3)
def f(): bush(0,0,.95,('#142c14','#3f5c2c'),n=26000,h=4.6)
@P_('g10','Round bush','',2.6)
def f(): bush(0,0,.9,n=16000)
@P_('g11','Hedge','',4)
def f(): hedge(0,0,3.4,.8,1.0)
@P_('g12','Pink flower bush','',2.6)
def f(): bush(0,0,.85,n=15000,flowers='#d0306a')
@P_('g13','White flower bush','',2.6)
def f(): bush(0,0,.85,('#2a4a1a','#5f8a38'),n=15000,flowers='#eeeae0')
@P_('g14','Spiky agave','The plant from your page 1',2.4,'dirt')
def f(): agave(0,0)
def agave(x,y,r=.8,c=('#2f5a34','#7fa06a'),n=46):
    i=np.arange(n); a=i*2.39996; el=np.linspace(1.35,.12,n); d=np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]; leaves(np.c_[x+.05*np.cos(a),y+.05*np.sin(a),np.full(n,.06)],d,r*np.linspace(.6,1.05,n),r*.15,leafmat(.4,.12),shape=((0,.8),(.35,1),(.7,.62),(.93,.18),(1,.02)),droop=.18,cols=vary(*c,n),fold=.28)
@P_('g15','Yucca','',2.6,'sand')
def f(): 
    n=230;i=np.arange(n);a=i*2.39996;el=np.linspace(1.4,-.1,n); leaves(np.c_[0*a,0*a,0*a+.4],np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)],R.uniform(.75,1.0,n),.035,leafmat(.45,.2),cols=vary('#3f5a2c','#a0a860',n),droop=.15,shape=((0,1),(.6,.8),(1,.02)))
@P_('g16','Tall cactus','',2.4,'dirt')
def f(): cactus(0,0,.24,3); cactus(.62,.12,.17,1.9); cactus(-.55,-.2,.15,1.5); tube([[0,0,1.0],[.4,.08,1.0],[.62,.12,1.2]],.15,mat('#4a6b3c',.6),20)
def cactus(x,y,r,h):
    t=np.linspace(0,2*np.pi,161)[:-1]; pr=[(z,q) for z,q in((0,1),(h*.9,1),(h*.96,.85),(h*.99,.55),(h,.12),(h*.985,.005))]; V=np.vstack([np.c_[x+r*q*(1+.10*np.cos(16*t))*np.cos(t),y+r*q*(1+.10*np.cos(16*t))*np.sin(t),0*t+z] for z,q in pr]); n=160; F=np.concatenate([np.stack([k*n+np.arange(n),k*n+(np.arange(n)+1)%n,(k+1)*n+(np.arange(n)+1)%n,(k+1)*n+np.arange(n)],-1) for k in range(len(pr)-1)]); mk(V,F,mat('#4a6b3c',.6),smooth=True)
    P=[];D=[]
    for k in range(16):
        a=k*2*np.pi/16
        for z,q in((h*.6,1),(h*.9,1),(h*.96,.85),(h*.99,.55),(h*.997,.3)):
            for _ in range(9): P.append([x+r*q*1.1*math.cos(a),y+r*q*1.1*math.sin(a),z]); D.append([math.cos(a)+R.normal()*.7,math.sin(a)+R.normal()*.7,.6+R.normal()*.4])
    leaves(P,D,.06,.004,leafmat(),cols=vary('#d8cca0','#f0e8c8',len(P)),shape=((0,1),(1,.2)),droop=0)
@P_('g17','Barrel cactus','',1.4,'gravel')
def f(): cactus(0,0,.36,.55); [cactus(.42*math.cos(a),.42*math.sin(a),.12,.2) for a in(.4,3.6)]
@P_('g18','Fern','',2.2,'forest')
def f():
    P=[];D=[];Lx=[];C=[]
    for i in range(20):
        a=i*2.4; l=R.uniform(.6,.95); t=np.linspace(.08,1,34); Q=np.c_[l*t*math.cos(a),l*t*math.sin(a),.1+.55*np.sin(t*2.3)*l*(1-i/40)]
        for s in(-1,1): P.append(Q); b=a+s*1.25; D.append(np.tile([math.cos(b),math.sin(b),-.1],(34,1))); Lx.append(.2*np.sin(np.pi*np.clip(t,.12,.97))**.7*(1-t*.45)); C.append(vary('#23481a','#7aa440',34))
    leaves(np.vstack(P),np.vstack(D),np.concatenate(Lx),.028,leafmat(.4,.4),cols=np.vstack(C),shape=((0,1),(.5,.8),(1,.05)))
@P_('g19','Ornamental grass','',2.4)
def f(): n=2600; a=R.random(n)*6.283; el=R.uniform(.25,1.4,n); leaves(np.c_[.12*np.cos(a),.12*np.sin(a),0*a],np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)],R.uniform(.7,1.15,n),.012,leafmat(),cols=vary('#5a7030','#d0c080',n),droop=.6,shape=((0,1),(.5,.9),(.85,.5),(1,.05)))
@P_('g20','Reeds','',3,'watert')
def f(): n=900; p=R.normal(size=(n,2))*[.6,.4]; a=R.random(n)*6.28; leaves(np.c_[p,0*a],np.c_[np.cos(a)*.35,np.sin(a)*.35,1+0*a],R.uniform(1,1.8,n),.028,leafmat(),cols=vary('#4a6a2a','#a8a860',n),droop=.3); [tube([[*p[i],1.2],[p[i][0]+.08,p[i][1]+.05,1.5]],.028,mat('#5a3818',.9),8) for i in range(28)]
@P_('g21','Flower bed','',3)
def f():
    slab(0,0,2.6,1.5,mat('#3a2618',.95,bump=.8,bscale=40,noise=.3),.06); [box(0,s*.78,0,2.75,.1,.14,tex('red_brick_03',.4),.02) for s in(-1,1)]; [box(s*1.33,0,0,.1,1.6,.14,tex('red_brick_03',.4),.02) for s in(-1,1)]
    for j,c in enumerate(('#e0b020','#c8283a','#e8e4dc','#8a4ab8')):
        for i in range(9): bloom(-1.12+i*.28+R.normal()*.03,-.5+j*.34+R.normal()*.03,.15,c)
def bloom(x,y,r,c,z=.2):
    n=40; a=R.random(n)*6.28; leaves(np.c_[np.full(n,x),np.full(n,y),np.full(n,.06)],np.c_[np.cos(a),np.sin(a),.5+0*a],r*1.3,.04,leafmat(),cols=vary('#254a18','#5a8a34',n)); 
    for _ in range(3):
        q=[x+R.normal()*r*.35,y+R.normal()*r*.35,z+R.random()*.05]; k=9; b=np.arange(k)*2*np.pi/k; leaves(np.tile(q,(k,1)),np.c_[np.cos(b),np.sin(b),.35+0*b],r*.42,r*.26,leafmat(.5,.3),cols=vary(c,c,k,j=.25),shape=((0,.4),(.6,1),(1,.5))); soft(*q,.03,.03,.03,mat('#d8a820',.8),.9,n=8)
@P_('g22','Lavender','',3)
def f():
    for i in range(5):
        x=-.9+i*.45; n=700; a=R.random(n)*6.28; el=R.uniform(.3,1.4,n); b=np.c_[x+.05*np.cos(a),R.uniform(-1,1,n),0*a]; d=np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el)*.5,np.sin(el)]; l=R.uniform(.25,.38,n); leaves(b,d,l,.012,leafmat(),cols=vary('#5a7048','#90a078',n)); leaves(b+d*l[:,None]*.8,d,.1,.026,leafmat(),cols=vary('#5a3a9a','#9a80d0',n),shape=((0,.7),(.5,1),(1,.3)))
@P_('g23','Corn','',4,'field')
def f():
    P=[];D=[]
    for i in range(6):
        for j in range(14):
            x=-1.8+i*.72; y=-1.9+j*.29; k=9; a=np.arange(k)*2.7+R.random()*6; P.append(np.c_[np.full(k,x),np.full(k,y),np.linspace(.6,1.9,k)]); D.append(np.c_[np.cos(a),np.sin(a),.7+0*a])
    P=np.vstack(P); leaves(P,np.vstack(D),R.uniform(.5,.75,len(P)),.075,leafmat(.4,.35),cols=vary('#33601c','#86aa44',len(P)),droop=.75,shape=((0,.8),(.4,1),(1,.05)))
@P_('g24','Tree stump','',1.6,'grass')
def f():
    a=np.linspace(0,2*np.pi,60,endpoint=False); r=.42*(1+.06*np.sin(3*a)+.04*np.sin(7*a+1)); prism(np.c_[r*np.cos(a),r*np.sin(a)],0,.38,tex('bark_brown_02',.5),.015); prism(np.c_[r*.93*np.cos(a),r*.93*np.sin(a)],.3,.386,mat('#b08a5a',.8,noise=.15,nscale=30),0); [tube(np.c_[r*k*np.cos(a),r*k*np.sin(a),0*a+.383],.004,mat('#6a4a2a',.9),6,True) for k in np.linspace(.1,.86,11)]; [soft(.5*math.cos(b),.5*math.sin(b),-.05,.5,.2,.22,tex('bark_brown_02',.5),.8,rot=math.degrees(b)) for b in(.3,1.9,3.4,5)]
@P_('g25','Fallen log','',3.2,'forest')
def f(): b=tex('bark_brown_02',.6); a=np.linspace(-1.3,1.3,20); tube(np.c_[a,.08*np.sin(a*2),0*a+.2],.2+.015*np.sin(a*9),b,24); [tube([[x,0,.25],[x+.15,s*.5,.4]],[.06,.02],b,8) for x,s in((-.5,1),(.6,-1))]; bush(-.9,.12,.2,('#3f6a1c','#8ab040'),500,.4,.3)
@P_('g26','Dead tree','',5,'drygrass')
def f():
    b=mat('#8a7d6c',.9,noise=.25,nscale=9)
    def br(p,d,l,r,k): 
        q=p+d*l; tube([p,(p+q)/2+R.normal(size=3)*l*.05,q],[r,r*.8,r*.55],b,7)
        if k: [br(q,(lambda v:v/np.linalg.norm(v))(d+R.normal(size=3)*[.75,.75,.3]),l*R.uniform(.6,.8),r*.55,k-1) for _ in range(3)]
    for i in range(7): a=i*.9; br(np.array([0,0,1.6]),np.array([math.cos(a)*.8,math.sin(a)*.8,.5]),.85,.07,3)
    lathe([(.2,0),(.13,1.8)],0,0,0,b,14)
@P_('g27','Lily pads','',2.4,'watert')
def f():
    for i in range(16):
        x,y=R.uniform(-1,1,2); r=R.uniform(.12,.24); a=np.linspace(.18,2*np.pi-.18,26)+R.random()*6; prism(np.vstack([[x,y],np.c_[x+r*np.cos(a),y+r*np.sin(a)]]),.0,.03+i*.002,mat('#4a7a30' if i%3 else '#6a8a38',.35,noise=.2,nscale=12),0)
    bloom2=[leaves(np.tile([x,y,.05],(18,1)),np.c_[np.cos(np.arange(18)*.7),np.sin(np.arange(18)*.7),np.linspace(.2,1.4,18)],.11,.045,leafmat(),cols=vary('#e8a0b8','#f4dce4',18)) for x,y in((.3,.2),(-.5,-.4))]
@P_('g28','Banana plant','',4)
def f():
    n=11; a=np.arange(n)*2.4; el=np.linspace(1.1,.25,n); d=np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]; leaves(np.c_[0*a,0*a,0*a+1.4],d,np.linspace(1.2,1.8,n),.48,leafmat(.3,.4),cols=vary('#3a6a1c','#86ac40',n),droop=.35,shape=((0,.1),(.12,.6),(.35,1),(.7,.9),(.92,.5),(1,.05)),fold=.12); cyl(0,0,0,.12,1.5,mat('#7a8a48',.6))
    for i in range(n): t=np.linspace(0,1,12); L_=np.linspace(1.2,1.8,n)[i]; tube(np.array([0,0,1.42])+d[i]*(L_*t)[:,None]-np.c_[0*t,0*t,.35*L_*t*t],.012,mat('#a8b868',.5),6)
G['forest']=lambda:blend('forest_leaves_02','forest_floor',1,1,.5); G['field']=lambda:tex('farm_furrows',1,rot=90); G['watert']=lambda:water('#1c3a34','#2f5a4c',2,.04,.2)
if __name__=='__main__': main()
