from veh2 import *
from boats import shell,inset,teak,gel,outline
from contextlib import contextmanager
from mathutils import Matrix
@contextmanager
def at(x=0,y=0,rot=0,z=0,s=1):
    a=set(bpy.data.objects); yield
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Scale(s,4)
    for o in bpy.data.objects:
        if o not in a: bpy.context.view_layer.update() if 0 else None; o.matrix_world=M@o.matrix_basis
def slope(P,m,u,th=.12):
    "roof face polygon (3d pts); u = horizontal 2D direction for texture rows"
    P=np.array(P,float); n=np.cross(P[1]-P[0],P[2]-P[0]); 
    if n[2]<0: P=P[::-1]; n=-n
    n/=np.linalg.norm(n); U=np.array([u[0],u[1],0.]); U/=np.linalg.norm(U); Vv=np.cross(n,U); uv=np.c_[P@U,P@Vv]
    k=len(P); mk(np.vstack([P,P-[0,0,th]]),[list(range(k)),list(range(k,2*k))[::-1]]+[[i,k+i,k+(i+1)%k,(i+1)%k] for i in range(k)],m,uv=np.vstack([uv,uv]))
def cap(a,b,m,r=.09): tube([a,b],r,m,10)
def gutter(a,b): tube([a,b],.06,mat('#d8d8d4',.4),8)
SH1=lambda:tex('grey_roof_01',1); 
def gable(x,y,LX,WY,z,rise,m,ov=.45,walls=None,capm=None,rot=0,gut=True,g2=(1,1)):
    with at(x,y,rot):
        a=LX/2+ov; b=WY/2+ov; k=rise/(WY/2); ze=z-ov*k; zr=z+rise
        slope([[-a,-b,ze],[a,-b,ze],[a,0,zr],[-a,0,zr]],m,(1,0)); slope([[a,b,ze],[-a,b,ze],[-a,0,zr],[a,0,zr]],m,(-1,0)); cap([-a,0,zr+.02],[a,0,zr+.02],capm or mat('#4a4744',.8))
        if gut: gutter([-a,-b-.05,ze],[a,-b-.05,ze]); gutter([-a,b+.05,ze],[a,b+.05,ze])
        for sx in(-1,1):
            for sy in(-1,1): 
                w=mat('#e4e1d8',.6); tube([[sx*a,sy*b,ze-.02],[sx*a,0,zr-.02]],.05,w,6)
        w=walls or tex('white_stucco',1); prism([[-LX/2,-WY/2],[LX/2,-WY/2],[LX/2,WY/2],[-LX/2,WY/2]],0,z-.05,w)
def hip(x,y,LX,WY,z,rise,m,ov=.5,walls=None,capm=None,rot=0,gut=True):
    if WY>LX: return hip(x,y,WY,LX,z,rise,m,ov,walls,capm,rot+90,gut)
    with at(x,y,rot):
        a=LX/2+ov;b=WY/2+ov;r=max(a-b,0); ze=z-ov*rise/(WY/2); zr=z+rise; c=capm or mat('#4a4744',.8)
        slope([[-a,-b,ze],[a,-b,ze],[r,0,zr],[-r,0,zr]] if r>.01 else [[-a,-b,ze],[a,-b,ze],[0,0,zr]],m,(1,0)); slope([[a,b,ze],[-a,b,ze],[-r,0,zr],[r,0,zr]] if r>.01 else [[a,b,ze],[-a,b,ze],[0,0,zr]],m,(-1,0))
        slope([[a,-b,ze],[a,b,ze],[r,0,zr]],m,(0,1)); slope([[-a,b,ze],[-a,-b,ze],[-r,0,zr]],m,(0,-1))
        if r>.01: cap([-r,0,zr],[r,0,zr],c)
        for sx in(-1,1):
            for sy in(-1,1): cap([sx*a,sy*b,ze],[sx*r,0,zr],c,.075)
        if gut:
            for s in(-1,1): gutter([-a,s*(b+.05),ze],[a,s*(b+.05),ze]); gutter([s*(a+.05),-b,ze],[s*(a+.05),b,ze])
        prism([[-LX/2,-WY/2],[LX/2,-WY/2],[LX/2,WY/2],[-LX/2,WY/2]],0,z-.05,walls or tex('white_stucco',1))
def flat(x,y,W,D,h,m=None,wall=None,par=.4,cop='#b9b7b0',pw=.28):
    m=m or tex('bitumen',2); w=wall or tex('white_stucco',1); box(x,y,0,W,D,h-.05,w,0); plane(x,y,h,W-.1,D-.1,m); c=mat(cop,.55,noise=.12,nscale=1.5)
    for s in(-1,1): box(x+s*(W/2-pw/2),y,h-.1,pw,D,par+.1,c,.02); box(x,y+s*(D/2-pw/2),h-.1,W-2*pw,pw,par+.1,c,.02)
WH=lambda:smat('#c9c8c3','#8a857b',.75,.35,.75,lo=.45,hi=.72)
GR=lambda:tex('gravel_stones',1.3,sat=.4,bright=.95)
BT=lambda:tex('bitumen',2.2,stain=.45,stcol='#8a857c',stscale=.25)
def fan(x,y,z,r):
    cyl(x,y,z-.05,r,.06,black(.7)); [box(x,y,z,2*r*.92,r*.24,.015,mat('#55585a',.5,.5),.0,rot=a) for a in(10,70,130)]; cyl(x,y,z+.01,r*.2,.03,mat('#6a6d70',.5,.5)); [ring(x,y,z+.05,r*q,.008,steel()) for q in(.35,.6,.82,1.0)]
def ac(x,y,z,w=1.6,d=2.4,n=2,rot=0):
    with at(x,y,rot,z):
        m=smat('#c2c4c1','#8f8a80',.5,1.2,.5,.2); box(0,0,.12,w,d,.95,m,.03); 
        for sx in(-1,1): box(sx*w*.38,0,0,.1,d,.13,black(.7),.0)
        for i in range(n): fan(0,(i-(n-1)/2)*d/(n+.15),1.10,min(w,d/n)*.38)
        [box(-w*.44,-d*.4+i*.1,.9,.03,.05,.18,black(.7),0) for i in range(int(d*8))]
def vent(x,y,z,r=.12): cyl(x,y,z,r,.35,steel()); lathe([(0,.2),(r*1.5,.08),(r*1.6,0)],x,y,z+.4,steel(),24)
def turb(x,y,z): 
    lathe([(.0,.45),(.15,.42),(.24,.25),(.18,.08),(.16,0)],x,y,z,steel(),24); [box(x,y,z+.25,.47,.02,.1,black(.5),0,rot=a) for a in range(0,180,20)]
def skyl(x,y,z,w=1.2,d=1.2): box(x,y,z,w+.14,d+.14,.2,mat('#d5d5d2',.5),.03); box(x,y,z+.2,w,d,.05,mat('#9fb4bd',.06,0,1),.04)
def duct(x0,y0,x1,y1,z,w=.45): box((x0+x1)/2,(y0+y1)/2,z+.15,abs(x1-x0)+w,abs(y1-y0)+w,.4,mat('#b8bcbe',.35,.8,noise=.1),.02)
def hatch(x,y,z): box(x,y,z,.95,.95,.35,mat('#b2b4b2',.5,.4),.03); box(x,y-.45,z+.2,.2,.05,.1,black(),0)
def solar(x,y,z,nx,ny,tilt=0,w=1.0,d=1.65,rot=0):
    with at(x,y,rot,z):
        for i in range(nx):
            for j in range(ny):
                X=(i-(nx-1)/2)*(w+.03);Y_=(j-(ny-1)/2)*(d+.03); zz=math.tan(math.radians(tilt))*Y_+.1; o=[]
                a=set(bpy.data.objects); box(0,0,0,w,d,.04,mat('#b8bcc0',.35,.9),.004); box(0,0,.035,w-.05,d-.05,.01,mat('#0a1228',.09,.1,1),0)
                [box((k-2.5)*w/6.3,0,.046,.006,d-.06,.001,mat('#7d8696',.4),0) for k in range(6)]; [box(0,(k-4.5)*d/10.3,.046,w-.06,.004,.001,mat('#5d6676',.4),0) for k in range(10)]
                for q in bpy.data.objects:
                    if q not in a: q.matrix_world=Matrix.Translation((X,Y_,zz))@Matrix.Rotation(math.radians(tilt),4,'X')@q.matrix_basis
def chimney(x,y,z,h=1.2,w=.75,d=.75):
    box(x,y,z-1.5,w,d,1.5+h,tex('red_brick_03',.6),.01); box(x,y,z+h,w+.14,d+.14,.1,tex('brushed_concrete',.5),.02); cyl(x,y,z+h+.1,.17,.22,mat('#8a4a30',.8)); cyl(x,y,z+h+.31,.13,.02,black(.95))
def dish(x,y,z,r=.4,rot=30): 
    with at(x,y,rot,z): lathe([(0,.0),(r*.5,.04),(r,.16),(r+.01,.16),(r,.13),(0,-.03)],0,0,.3,mat('#c9c9c6',.45),32); tube([[0,-r*.9,.3],[0,-r*.2,.75]],.012,steel()); cyl(0,-r*.2,.72,.04,.08,black())
def bush(x,y,r=.6,c=('#1f3a12','#4f7a2a'),n=None,h=.8,z=0,flowers=None):
    n=n or int(2600*r*r+300); d=R.normal(size=(n,3)); d[:,2]=np.abs(d[:,2]); d/=np.linalg.norm(d,axis=1)[:,None]; rr=r*(.72+.28*R.random(n)**.5)*(1+.05*np.sin(4*np.arctan2(d[:,1],d[:,0])+x*7)+.05*np.sin(7*np.arctan2(d[:,1],d[:,0])+y*5+1)); P=d*rr[:,None]*[1,1,h]+[x,y,z+.1]
    e=d+R.normal(size=(n,3))*.7; c_=vary(*c,n); c_*=(.35+.65*(P[:,2:3]-z)/(r*h+.1)); leaves(P,e,R.uniform(.05,.10,n)*(1+r*.35),R.uniform(.03,.05,n)*(1+r*.35),leafmat(),cols=c_)
    if flowers:
        k=n//14; q=R.choice(n,k); lathe; leaves(np.repeat(P[q]*1.0+d[q]*.05,5,0),np.c_[np.cos(np.tile(np.arange(5)*1.257,k)),np.sin(np.tile(np.arange(5)*1.257,k)),np.full(5*k,.25)],.05,.045,leafmat(),cols=vary(flowers,flowers,5*k),shape=((0,.3),(.5,1),(1,.5)))
def hedge(x,y,w,d,h=1.0,c=('#1a3510','#47702a')):
    n=int(w*d*1500+ (w+d)*600); u=R.random((n,3)); P=np.c_[(u[:,0]-.5)*w,(u[:,1]-.5)*d,h*(.9+.13*u[:,2])]; k=R.random(n)<.35; P[k,2]=h*R.random(k.sum()); s=R.integers(0,4,n)
    P[k&(s==0),0]=w/2; P[k&(s==1),0]=-w/2; P[k&(s==2),1]=d/2; P[k&(s==3),1]=-d/2
    leaves(P+[x,y,0],R.normal(size=(n,3))+[0,0,.6],R.uniform(.05,.09,n),R.uniform(.03,.05,n),leafmat(),cols=vary(*c,n)); box(x,y,0,w*.96,d*.96,h*.9,mat('#0d1a08',.95),.05)
def path(pts,w,m,z=.02):
    P=np.array(pts,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; V=np.vstack([P+N*w/2,P-N*w/2]); n=len(P); mk(np.c_[V,np.full(2*n,z)],[[i,n+i,n+i+1,i+1] for i in range(n-1)],m)
def slab(x,y,w,d,m,h=.06,b=.01): box(x,y,-.02,w,d,h+.02,m,b)
def pool(x,y,w,d,rim=None,pts=None):
    rim=rim or tex('patio_tiles',1); P=np.array(pts if pts is not None else [[-w/2,-d/2],[w/2,-d/2],[w/2,d/2],[-w/2,d/2]],float)+[x,y]
    if np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])<0: P=P[::-1]
    prism(inset(P,-.32),0,.1,mat('#cfc9bc',.7,noise=.1),.02); prism(P,.05,.115,poolwater(),0)
def poolwater():
    key=('pool',)
    if key in lib._m: return lib._m[key]
    m,nt,b=lib._new(key);N=nt.nodes;L=nt.links; g=N.new('ShaderNodeNewGeometry')
    d=N.new('ShaderNodeTexNoise'); d.inputs['Scale'].default_value=1.2; L.new(g.outputs['Position'],d.inputs['Vector']); mx=N.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=(.6,.6,.6); L.new(d.outputs['Color'],mx.inputs[0]); L.new(g.outputs['Position'],mx.inputs[2])
    v=N.new('ShaderNodeTexVoronoi'); v.feature='SMOOTH_F1'; v.inputs['Scale'].default_value=2.1; v.inputs['Smoothness'].default_value=.35; L.new(mx.outputs[0],v.inputs['Vector'])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.8; L.new(v.outputs['Distance'],r.inputs[0]); p=N.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.2; L.new(r.outputs[0],p.inputs[0])
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*hexc('#2b9fb8'),1); x.inputs[7].default_value=(*hexc('#c8f4f4'),1); L.new(p.outputs[0],x.inputs[0]); L.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.04
    u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.08; L.new(d.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal']); return m
def lounger(x,y,rot=0,c='#e9e6dc'):
    with at(x,y,rot): box(0,0,.18,.65,1.9,.06,tex('oak_veneer_01',.5),.02); soft(0,-.2,.24,.6,1.35,.1,mat(c,.8,bump=.1),.2); soft(0,.68,.3,.6,.55,.12,mat(c,.8,bump=.1),.2,tilt=(18,0))
def parasol(x,y,r=1.4,c='#c9512f',c2='#ece6d8',z=2.3):
    n=8
    for i in range(n):
        a0=2*math.pi*i/n;a1=2*math.pi*(i+1)/n; quad([[x,y,z+.45],[x+r*math.cos(a0),y+r*math.sin(a0),z],[x+r*math.cos(a1),y+r*math.sin(a1),z]],mat(c if i%2 else c2,.85)); tube([[x,y,z+.46],[x+r*math.cos(a0),y+r*math.sin(a0),z+.01]],.012,steel(),6)
    cyl(x,y,0,.03,z+.55,steel())
def car_at(id,x,y,rot=0,col=None):
    t,s,k=V[id]; k=dict(k); k.pop('rack',None); k['g']=.012
    if col: k['color']=col
    with at(x,y,rot): car(**k); roofkit(id)
def lines(x,y,n,w=2.6,d=5.2,rot=0,c='#d8d8d2'):
    m=smat(c,'#77756f',.8,3,.7,lo=.45,hi=.62)
    with at(x,y,rot): [plane((i-n/2)*w,0,.012,.11,d,m) for i in range(n+1)]
def stones(pts,m=None):
    m=m or tex('rock_face',.7,bright=1.3,sat=.5)
    for x,y in pts:
        k=7; a=np.sort(R.random(k)*.5+np.arange(k))*2*np.pi/k; r=R.uniform(.17,.27,k); prism(np.c_[x+r*np.cos(a)*1.25,y+r*np.sin(a)],-.02,.045,m,.012)
def planks(x,y,w,d,z=.35,rot=0,s=1,m=None): box(x,y,0,w,d,z,m or tex('Planks012',s,rot=rot,bright=1.5,sat=.7),.01)
# ---- homes
def H_(id,t,sub,w,h,g='lawn',**k): return reg(id,t,k.pop('cat','homes'),w,h,g,sub=sub,px=1100,**k)
def trailer_home(lamps=True,W=4.0,L=13):
    m=smat('#c9c2b2','#7c5a40',.85,.55,.55,lo=.47,hi=.70); box(0,0,.5,W,L,2.6,m,.28,seg=5); wd=smat('#bdb5a2','#8a6a4c',.7,.8,.5)
    for i in range(1,14): box(0,-L/2+i*L/14,3.08,W-.1,.045,.045,wd,.015)
    for sx in(-1,1): box(sx*(W/2-.07),0,2.98,.1,L-.7,.1,mat('#8d8778',.5,.4),.02)
    box(.6,-2.6,3.1,.8,.55,.2,mat('#3a3b3c',.6,.4),.03); [box(.6-.28+i*.08,-2.6,3.3,.03,.45,.02,mat('#6d6f70',.5,.6),0) for i in range(8)]
    vent(-.8,3.6,3.05,.09); vent(-.9,1.2,3.05,.06); dish(1.1,4.6,3.05,.36,40); box(-.5,.2,3.1,.9,1.1,.32,smat('#cfcdc4','#8b8070',.6,2),.05); fan(-.5,.2,3.43,.32)
    prism([[-1.3,-5.2],[.2,-5.5],[.5,-4.0],[-1.1,-3.8]],3.125,3.14,smat('#8f9290','#7a5a42',.6,2.5,.75,.3)); [soft(x,y,3.12,.3,.22,.12,tex('rock_face',.4),.7) for x,y in((-1.1,-5.0),(.3,-4.1))]
@H_('h01','Old trailer','Where you start',9.6,16,'dirt')
def f():
    with at(-1.2,0): trailer_home()
    d=mat('#8b8d84',.5); box(1.25,1.9,.55,.95,.06,1.9,d,.01,rot=-28); box(1.35,1.1,0,.9,1.0,.42,tex('weathered_planks',.7),.01); box(1.95,1.1,0,.4,1.0,.22,tex('weathered_planks',.7),.01)
    stones([(2.5,1.3),(3.0,.8),(3.6,1.25),(4.15,.8)]); 
    n=2600; p=R.normal(size=(n,2))*[.7,3.2]+[1.55,-2.4]; tuft(p,.16,('#5a6a2a','#a89a58'))
    cyl(1.6,-4.6,0,.4,.05,black()); [cyl(1.45,-4.6+i*.55,0,.2,1.15,smat('#d5d5d0','#8d5b3c',.6,3)) for i in(0,1)]
def tuft(p,L,c,w=.010,z=0):
    n=len(p); a=R.random(n)*2*np.pi; leaves(np.c_[p,np.full(n,z)],np.c_[np.cos(a)*.6,np.sin(a)*.6,R.uniform(.5,1.4,n)],R.uniform(.5,1.2,n)*L,w,leafmat(.6),shape=((0,1),(.5,.8),(1,.05)),droop=.5,cols=vary(*c,n))
@H_('h02','Double-wide home','Buyable',14,20,'lawn')
def f():
    gable(-.8,0,17,8.2,2.9,1.0,tex('grey_roof_01',1,tint='#b8a898'),rot=90,ov=.3); vent(-2.6,4,3.3); vent(-2.9,-3,3.3); turb(.6,1,3.55); planks(4.4,1.5,2.4,4.2,.6,s=.8); [tube([[3.3,y,.6],[3.3,y,1.5]],.03,mat('#dcd8cc')) for y in(0,)]
    for a,b in(((3.4,3.55),(5.55,3.55)),((5.55,3.55),(5.55,-.5))): tube([[*a,1.5],[*b,1.5]],.04,mat('#dcd8cc',.6))
    box(5.0,-1.0,0,1.2,.35,.4,tex('Planks012',.8,bright=1.5,sat=.7),.01); box(5.0,-1.35,0,1.2,.35,.2,tex('Planks012',.8,bright=1.5,sat=.7),.01); slab(5.0,-5.8,1.2,8.4,tex('concrete_pavement',1)); [bush(4.0,y,.5) for y in(-2.2,-3.5,-4.8,5,6.2)]; ac(-6,-4,0,.9,.9,1)
@H_('h03','Beach cottage','Buyable',13,13,'sand')
def f():
    gable(0,.8,8.5,6.6,2.8,1.9,tex('box_profile_metal_sheet',1.2,tint='#9fc3cc',bright=1.6,sat=.2,rot=0),ov=.5,capm=mat('#9db8be',.4,.4)); planks(0,-4.0,8.5,2.8,.4,rot=90,s=.8); 
    slope([[-4.4,-4.6,2.45],[4.4,-4.6,2.45],[4.4,-2.6,2.75],[-4.4,-2.6,2.75]],tex('box_profile_metal_sheet',1.2,tint='#9fc3cc',bright=1.6,sat=.2),(1,0)); chimney(2.6,1.5,4.3,.8); planks(0,-6.0,1.3,1.4,.15,rot=90,s=.8); skyl(-2.2,2.5,3.9,.8,1.1); lounger(-5.4,-4.2,20); lounger(-5.5,-2,8); parasol(-5.6,-.2,1.2,'#2f7f9f')
    tuft(R.normal(size=(1500,2))*[.5,.5]+[5.4,2],.5,('#8a8a48','#c4b878')); tuft(R.normal(size=(1200,2))*[.4,.6]+[-5.6,4.6],.5,('#8a8a48','#c4b878')); tuft(R.normal(size=(1200,2))*[.4,.6]+[5.2,-4.6],.45,('#8a8a48','#c4b878'))
def front(x,y0,y1,w=1.2): slab(x,(y0+y1)/2,w,abs(y1-y0),tex('concrete_pavement',1))
@H_('h04','Bungalow','Buyable',16,17,'lawn')
def f():
    m=tex('roof_slates_02',1.1,tint='#c0a890',bright=1.5); hip(0,1.5,12,9,3,2.3,m); gable(-2.6,-3.6,4.2,5,2.9,1.2,m,rot=90,ov=.4); chimney(3.4,3.0,4.0,1.0); vent(-3,3.6,3.9); vent(1.5,4.2,3.6)
    front(-2.6,-8.5,-6.3); slab(4.4,-5.9,3.4,5.4,tex('Concrete034',1.5,bright=.8)); [bush(x,-3.9,.5,flowers='#c03a5a' if i%2 else None) for i,x in enumerate((.2,1.2,2.2))]; [bush(-5.6,y,.55) for y in(-3.8,-5)]; ac(6.9,3,0,.9,.9,1)
@H_('h05','Ranch house','Buyable',23,17,'lawn')
def f():
    m=tex('grey_roof_01',1.1,tint='#c8a07c',bright=1.35); hip(-1.5,1.8,16,8,2.9,1.8,m); hip(5.6,-2.2,7.4,9.5,2.9,1.7,m); chimney(-4,2.8,4.1,.9,1.2,.7); vent(1,4.4,3.6); vent(-7,3.4,3.6); solar(-1.0,-.1,3.35,5,1,tilt=24)
    slab(5.6,-7.8,5.4,1.6,tex('concrete_pavement',1.2)); path([[-1,-2.6],[-1,-4.4],[0,-5.4],[1.6,-6],[2.9,-6.4]],1.1,tex('patio_tiles',1),.03); [bush(x,-3.2,.55,flowers='#e8e0d0' if x%2>1 else None) for x in(-8.5,-7.3,-6.1,-4.9,-3.5)]; slab(-5,7.0,6,2.2,tex('herringbone_pavement',1,tint='#d8a08a',bright=1.6)); ac(9.9,3.2,0,.9,.9,1)
@H_('h06','Two-story family house','Buyable',18,19,'lawn')
def f():
    m=tex('roof_slates_02',1.1,bright=1.1); gable(-1,2.2,11,9,5.8,3.0,m); gable(-3.6,-2.2,4.4,6,5.6,2.1,m,rot=90,ov=.4); gable(5.4,-2.4,6.2,7,3.0,2.0,m,rot=90,ov=.4)
    for x in(.2,2.8): 
        gable(x,-.6,1.5,2.4,6.4,.7,m,ov=.2,rot=90,gut=False)
    chimney(-5.6,3.6,7.0,1.8,.8,1.1); vent(2.5,4.6,7.4); slab(5.4,-7.7,5,3.6,tex('Concrete034',1.5,bright=.8)); path([[.2,-2.5],[.2,-4],[.8,-5.6],[2.8,-6.8]],1.1,tex('herringbone_pavement',1,tint='#d8a08a',bright=1.6),.03); planks(-2,8,6,2.6,.4,s=.8); cyl(-3,8,.4,.55,.7,tex('oak_veneer_01',.6)); parasol(-.6,8.1,1.1,'#2f5f8f'); [bush(x,-5.9,.5) for x in(-5.4,-4.4,-3.2,-2.2)]; [bush(1.6+i,-3.4,.42,flowers='#b03a7a') for i in range(1)]
@H_('h07','Farmhouse','Buyable',19,18,'lawn')
def f():
    m=tex('box_profile_metal_sheet',1.4,tint='#8a9094',bright=1.5,sat=.1); r=lambda *a,**k:gable(*a,capm=mat('#7d8488',.4,.5),**k); 
    pm=tex('box_profile_metal_sheet',1.4,tint='#a5abad',bright=1.6,sat=.1); hip(0,.5,16,12,2.9,.9,pm,ov=.2,walls=tex('Planks012',1),capm=mat('#7d8488',.4,.5)); r(0,1,12.4,7.6,6,2.6,m); r(-2.4,-1.6,5,6.6,5.8,2.2,m,rot=90,ov=.35); chimney(4.2,2.4,7.4,1.6); chimney(-5,2.4,7.4,1.6)
    front(0,-9,-5.9,1.4); [bush(x,-6.4,.55,flowers='#e6e0ea') for x in(-6,-4.4,-2.8,2.6,4.2,5.8)]
@H_('h08','Victorian house','Buyable',17,18,'lawn')
def f():
    m=tex('roof_slates_02',1.1,tint='#b8705c',bright=1.35); hip(.5,1.5,10,9,6.5,3.6,m,ov=.4); gable(3,-2.6,4,5.6,6.3,2.4,m,rot=90,ov=.35); gable(-1,5.6,4,4.4,6,2.2,m,rot=90,ov=.3)
    n=12; a=np.arange(n)*2*np.pi/n
    for i in range(n): slope([[-4.6+2.2*math.cos(a[i]),-2.8+2.2*math.sin(a[i]),7.2],[-4.6+2.2*math.cos(a[i]+2*np.pi/n),-2.8+2.2*math.sin(a[i]+2*np.pi/n),7.2],[-4.6,-2.8,11.2]],m,(-math.sin(a[i]+.26),math.cos(a[i]+.26)))
    cyl(-4.6,-2.8,0,1.9,7.1,tex('white_stucco',1)); lathe([(0,.9),(.05,.5),(.12,.3),(.05,.15),(.15,0)],-4.6,-2.8,11.1,mat('#b08d3a',.3,1)); chimney(4,3,8.5,2.2)
    slope([[-2.8,-5.6,2.6],[1.4,-5.6,2.6],[1.4,-3,3.1],[-2.8,-3,3.1]],m,(1,0)); planks(-.7,-5.0,4.4,1.8,.5,s=.8); front(-.7,-9,-6,1.3); hedge(-5.5,-7.6,7.4,.7,.9); hedge(4.6,-7.6,8.0,.7,.9); [bush(x,-5.9,.5,flowers='#d07090') for x in(2.6,3.8,5)]
CLAY=lambda:tex('clay_roof_tiles_02',1.2,bright=1.0)
@H_('h09','Spanish villa','Buyable',23,21,'lawn')
def f():
    m=CLAY(); c=mat('#9a5636',.85); w=tex('yellow_plaster_02',1) if 0 else tex('white_stucco',1,tint='#e8d2ac'); k=dict(walls=w,capm=c,ov=.45)
    slab(0,0,21,18,tex('patio_tiles',1.3,tint='#e0c8a8'),.05); hip(0,6,18,6,3.4,1.5,m,**k); hip(-6.4,-1.8,5.4,13,3.4,1.4,m,**k); hip(6.6,.6,5,8,3.2,1.3,m,**k); hip(-6.4,5.6,5.6,5.6,6.4,1.6,m,**k)
    pool(1.6,-3.6,6.4,3.4); [lounger(-1.4+i*1.1,-7.0,180) for i in range(3)]; parasol(2.4,-7.2,1.2,'#b8462a'); chimney(4,7,4.4,1.0); fountain(.4,1.2,1.0); [bush(x,y,.5,flowers='#c02a6a') for x,y in((-3.0,2.1),(3.2,2.2),(-3.1,-6.5),(7.8,-5))]
def fountain(x,y,r=1.4):
    s=tex('brushed_concrete',.8,tint='#e0d8c8',bright=1.2); lathe([(0,0),(r,0),(r,.5),(r*.96,.55),(r*.86,.55),(r*.84,.3),(0,.3)],x,y,0,s); cyl(x,y,.3,r*.84,.14,water('#2d7f8a','#58b0b4',5,.03,.3)); lathe([(0,.0),(.12,0),(.1,.7),(r*.42,.95),(r*.44,1.0),(r*.38,.98),(0,.9)],x,y,.3,s); cyl(x,y,1.2,r*.37,.05,water('#2d7f8a','#58b0b4',9,.03,.5)); soft(x,y,1.2,.25,.25,.4,mat('#e8f2f4',.2,alpha=.8),.8,nz=.1)
@H_('h10','Modern house','Buyable',21,20,'lawn')
def f():
    slab(1,-3,18,12,tex('large_grey_tiles',1.2,bright=1.1),.05); wd=tex('Planks012',1,bright=1.5,sat=.7); flat(-3.5,3.5,11,8,3.4,GR(),par=.25,cop='#3a3c3e'); flat(4.2,4.5,7.5,10,6.4,WH(),par=.25,cop='#dcdcd8'); flat(-6,-2.6,5,5,3.0,BT(),par=.2,cop='#dcdcd8')
    solar(-4,3.6,3.4,7,2,tilt=8); [skyl(4.2,y,6.4,1.6,1.0) for y in(2.6,6.4)]; ac(6.3,8,6.4,1,1,1); pool(3.4,-5,7,3,); planks(3.4,-2.2,9,1.7,.12,rot=0,s=1); [lounger(1+i*1.2,-8,180) for i in range(4)]; [box(8.6,-7+i*1.2,0,.6,1.0,.5,tex('brushed_concrete',.7),.02) for i in range(4)]; [bush(8.6,-7+i*1.2,.42,z=.4) for i in range(4)]
@H_('h11','Townhouses','',22,15,'lawn')
def f():
    cs=[tex('roof_slates_02',1.1),tex('grey_roof_01',1,tint='#c0a890',bright=1.3),tex('roof_slates_02',1.1,tint='#a8a0a0',bright=1.2),tex('grey_roof_01',1)]
    for i,m in enumerate(cs):
        x=-7.5+i*5; gable(x,1,4.75,10,8+(i%2)*.5,2.4,m,ov=.08); box(x+2.5,1,0,.3,10.6,10.6,tex('red_brick_03',1),.01); chimney(x+1.7,2.2,9.6,1.6,.9,.6); skyl(x-1,-1.6,9.1+(i%2)*.5,.8,1.1); front(x+.8,-7,-4.6,1.1); hedge(x-1.4,-6.4,2.2,.5,.8); bush(x-1.2,-5.2,.45); planks(x,7,4,1.6,.2,s=.8)
    box(-10,1,0,.3,10.6,10.6,tex('red_brick_03',1),.01)
@H_('h12','Glass beach house','Buyable',20,20,'sand')
def f():
    planks(0,0,17,17,.5,s=1); flat(-1,3,12,8,4,WH(),par=.15,cop='#e2e2de'); flat(3.5,2,6,11,7,tex('Planks012',1,bright=1.5,sat=.6),par=.12,cop='#d8d8d4'); 
    for i in range(5): box(3.5,-1.6+i*1.4+1.0,7.3,5.2,.12,.18,tex('oak_veneer_01',.6),.01)
    pool(-3.4,-4.6,6.5,3.2); 
    with at(0,0,0,.45): [lounger(1.8+i*1.2,-6.6,180) for i in range(4)]; parasol(6.9,-5.2,1.2,'#e2ddd0','#e2ddd0')
    solar(-4,4.6,4,5,2,tilt=5); [tube([[-8.4,y,.5],[-8.4,y,1.5]],.02,steel()) for y in range(-8,9,2)]; tube([[-8.4,-8.4,1.5],[-8.4,8.4,1.5]],.025,steel()); planks(0,-9.4,2,2,.25,s=1)
    [tuft(R.normal(size=(1200,2))*[.3,.5]+[x,y],.5,('#7a8a48','#c4b878')) for x,y in((-9.3,5),(9.3,-3),(9.4,7),(-9.3,-6))]
@H_('h13','Classic mansion','Top Homes',40,36,'lawn')
def f():
    m=tex('roof_slates_02',1.3,bright=1.05,tint='#c8c8d0'); st=tex('white_stucco',1,tint='#e8dcc4'); k=dict(walls=st,ov=.6,capm=mat('#7a7d80',.5,.6)); hip(0,8,26,10,8,3.6,m,**k); hip(-12.4,1,8,16,7.4,3.2,m,**k); hip(12.4,1,8,16,7.4,3.2,m,**k); gable(0,3.6,7,6,7.8,2.4,m,rot=90,walls=st,ov=.5)
    [chimney(x,y,10.2,2.2,1.4,.8) for x,y in((-8,9),(8,9),(-13.6,3),(13.6,3))]; [gable(x,4.5,1.6,2.4,8.9,.8,m,ov=.2,rot=90,gut=False) for x in(-7,7)]
    a=np.linspace(0,2*np.pi,61); path(np.c_[6*np.cos(a),-7.6+6*np.sin(a)],3.4,tex('gravel_floor',1),.02); slab(0,-15.6,4,5,tex('gravel_floor',1),.03,0); fountain(0,-7.6,2.2); [hedge(x,-13.6,13,.9,1.0) for x in(-10,10)]; [hedge(s*17.6,-2,.9,22,1.2) for s in(-1,1)]; [bush(2.9*math.cos(q),-7.6+2.9*math.sin(q),.45,flowers='#c8384a') for q in np.arange(12)*np.pi/6]; slab(0,.4,9,1.4,tex('marble_01',1),.3)
@H_('h14','Modern mansion','Top Homes',42,34,'lawn')
def f():
    slab(0,-6,36,16,tex('large_grey_tiles',1.4,bright=1.15,tint='#efe8dc'),.05); flat(-8,6,20,10,4,GR(),par=.3,cop='#dcdcd8'); flat(6,8,18,9,8,WH(),par=.3,cop='#2e3032'); flat(14,-1,8,14,4.2,G['lawn'](),par=.3,cop='#dcdcd8'); flat(-15,-2,7,8,3.6,WH(),par=.25,cop='#2e3032')
    pool(-1,-6.6,17,5); pool(10.9,-12,3,3); solar(-9,7,4,10,3,tilt=6); [skyl(2+i*3.4,8,8,2.2,1.2) for i in range(4)]; ac(13,10.6,8,1.6,2.4,2,90); planks(-1,-2.4,17,2.6,.15,s=1.2); [lounger(-7+i*1.3,-11,180) for i in range(8)]; [parasol(-6.4+i*3.6,-12.2,1.4,'#dcd6c8','#dcd6c8') for i in range(3)]
    circle=[bush(14+x,y,.7,z=4.2) for x,y in((-2,2),(1.6,-3),(0,4.4))]; cyl(6.8,-13,0,1.1,.4,tex('brushed_concrete',1)); cyl(6.8,-13,.38,.7,.05,mat('#1c1512',.9)); car_at('v06',-15,-10.6,0); car_at('v21',-18.3,-10.6,0)
@H_('h15','Apartment building','',34,24,'pave')
def f():
    m=WH(); flat(0,1,28,14,14,m,wall=tex('red_brick_03',1),par=.7,cop='#a39a8c'); box(-6,3,14,4,3.4,2.8,tex('red_brick_03',1),.02); plane(-6,3,16.81,3.9,3.3,BT()); box(8,3,14,3,3,2.6,tex('red_brick_03',1),.02); plane(8,3,16.61,2.9,2.9,BT())
    [ac(x,-3,14,1.4,2.0,2) for x in(-11,-8.6,3,5.4)]; [vent(x,y,14,.16) for x,y in((-1,5),(1.2,-1),(11.5,-2),(-12,5))]; duct(-3,-3,0,-3,14); [skyl(x,5.6,14,1.4,1.4) for x in(-2,2)]; hatch(12,5,14); dish(11.6,1,14,.5); dish(12.6,2,14,.45,60)
    [box(-12+i*4,-6.6,9,2.6,1.2,.15,tex('brushed_concrete',1),.02) for i in range(7)]; [bush(-12+i*4+.7,-6.7,.3,z=9.1) for i in range(0,7,2)]; hedge(-8,-9.6,12,.8,.8); hedge(8,-9.6,12,.8,.8); slab(0,-9,2.6,4,tex('herringbone_pavement',1,tint='#d8a08a',bright=1.6))
@H_('h16','Penthouse','Top Homes, top-level apartment',28,26,'asphalt')
def f():
    pv=tex('large_grey_tiles',1.2,bright=1.2,tint='#efe6d8'); flat(0,0,24,22,30,pv,wall=mat('#28323a',.1,.2,1),par=.9,cop='#c9c8c4'); 
    with at(0,0,0,30): 
        flat(-2.5,5,16,9,3.6,GR(),par=.25,cop='#e0e0dc'); 
    ac(-7,7,33.6,1.4,2,2); solar(0,5.6,33.6,6,2,tilt=8); skyl(-3.4,3,33.6,2,1.4)
    with at(0,0,0,30):
        pool(-3.6,-6.4,10,3.6); planks(-3.6,-2.6,12,3.2,.15,s=1); [lounger(-7+i*1.3,-3,0) for i in range(4)]; parasol(-1.2,-2.8,1.3,'#dcd6c8','#dcd6c8'); box(6.4,-8.7,0,8,1.0,.5,tex('brushed_concrete',.7),.02); hedge(6.4,-8.7,7.6,.7,1.3); box(10.2,0,0,1,14,.5,tex('brushed_concrete',.7),.02); hedge(10.2,0,.7,13.6,1.4)
        soft(5.6,-3.4,.0,2.6,.9,.45,mat('#5d6266',.8),.15); soft(7.6,-4.4,.0,.9,2.6,.45,mat('#5d6266',.8),.15); box(5.6,-5.0,0,1.2,1.0,.4,tex('oak_veneer_01',.6),.02); bush(8.7,3,.8,z=.3); bush(8.6,8.6,.9,z=.3); plane(8,5.8,.03,3.6,4,G['lawn']())
if __name__=='__main__': main()
