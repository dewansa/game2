from home import *
def merge(objs,m,vox=.009,sm=6,noise=0,ns=9,keep=False):
    "fuse simple shapes into one smooth body part"
    V=[];F=[];o0=0
    for o in objs:
        me=o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)
        L_=Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4()@Matrix.Diagonal((*o.scale,1)); M=np.array(L_); v=v@M[:3,:3].T+M[:3,3]
        V.append(v); F+=[[i+o0 for i in p.vertices] for p in me.polygons]; o0+=n; bpy.data.objects.remove(o,do_unlink=True)
    o=mk(np.vstack(V),F,m,smooth=True); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.iterations=sm; s.factor=.5
    if noise:
        t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=1/ns; t.noise_depth=2; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=noise; d.texture_coords='LOCAL'
    return o
def cloth(c,fine=900,wr=.6,rough=.85,ws=11,stripe=None,check=None):
    key=('cl',str(c),fine,wr,str(stripe),str(check))
    if key in lib._m: return lib._m[key]
    m,nt,b=lib._new(key); N=nt.nodes;L=nt.links; g=N.new('ShaderNodeNewGeometry'); a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=ws; a.inputs['Detail'].default_value=3; a.inputs['Distortion'].default_value=1.6; L.new(g.outputs['Position'],a.inputs['Vector']); f=N.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=fine; L.new(g.outputs['Position'],f.inputs['Vector'])
    u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=wr; u.inputs['Distance'].default_value=.03; L.new(a.outputs[0],u.inputs['Height']); w=N.new('ShaderNodeBump'); w.inputs['Strength'].default_value=.25; w.inputs['Distance'].default_value=.002; L.new(f.outputs[0],w.inputs['Height']); L.new(u.outputs[0],w.inputs['Normal']); L.new(w.outputs[0],b.inputs['Normal'])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=.72;r.inputs[4].default_value=1.12; L.new(f.outputs[0],r.inputs[0]); x=N.new('ShaderNodeVectorMath'); x.operation='SCALE'; L.new(r.outputs[0],x.inputs['Scale']); x.inputs[0].default_value=hexc(c)
    if stripe or check:
        s=N.new('ShaderNodeTexWave' ); s.inputs['Scale'].default_value=(stripe or check)[1]; s.bands_direction='Y' if stripe else 'X'; L.new(g.outputs['Position'],s.inputs['Vector']); cr=N.new('ShaderNodeMath'); cr.operation='GREATER_THAN'; cr.inputs[1].default_value=.5; L.new(s.outputs['Fac'],cr.inputs[0]); fac=cr.outputs[0]
        if check:
            s2=N.new('ShaderNodeTexWave'); s2.inputs['Scale'].default_value=check[1]; s2.bands_direction='Y'; L.new(g.outputs['Position'],s2.inputs['Vector']); c2=N.new('ShaderNodeMath'); c2.operation='GREATER_THAN'; c2.inputs[1].default_value=.5; L.new(s2.outputs['Fac'],c2.inputs[0]); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.5; L.new(fac,ad.inputs[0]); h=N.new('ShaderNodeMath'); h.operation='MULTIPLY'; h.inputs[1].default_value=.5; L.new(c2.outputs[0],h.inputs[0]); L.new(h.outputs[0],ad.inputs[2]); fac=ad.outputs[0]
        q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(fac,q.inputs[0]); q.inputs[6].default_value=(*hexc(c),1); q.inputs[7].default_value=(*hexc((stripe or check)[0]),1); L.new(q.outputs[2],x.inputs[0])
    L.new(x.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Sheen Weight'].default_value=.25; return m
def skinm(c): return mat(c,.5,sss=.25,bump=.06,bscale=500,noise=.07,nscale=30)
def strands(P,w,cols,taper=True):
    "P: N x K x 3 polylines -> camera-facing ribbons"
    N_,K,_=P.shape; T=np.gradient(P,axis=1); S_=np.cross(T,[0,0,1.]); S_/=np.linalg.norm(S_,axis=2)[...,None]+1e-9; ww=w*(np.linspace(1,.25,K) if taper else np.ones(K))[None,:,None]/2; V=np.stack([P-S_*ww,P+S_*ww],2).reshape(-1,3)
    b=(np.arange(N_)[:,None]*K+np.arange(K-1)[None]).reshape(-1)*2; F=np.stack([b,b+1,b+3,b+2],-1); o=mk(V,F,leafmat(.52,.12),uv=np.zeros((len(V),2)),smooth=True); a=o.data.color_attributes.new('col','FLOAT_COLOR','POINT'); c=np.repeat(cols,K*2,0); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel()); return o
def hair(style,c1,c2,h,n=15000):
    if style=='bald': return
    A=np.array([.079,.099,.112])*1.03; q=np.random.default_rng(4); cr=np.array([0,-.35])
    n=int(n*1.6); lg=style in('long','bob','pony','bun'); A=A*(1.045 if lg else 1)
    if style in('curly','afro'):
        R0=.028 if style=='curly' else .062; d=q.normal(size=(n,3)); d[:,2]=np.abs(d[:,2]); d/=np.linalg.norm(d,axis=1)[:,None]; keep=~((d[:,1]>.62)&(d[:,2]<.42)); d=d[keep]; m=len(d); t=np.linspace(0,1,14); f=q.uniform(18,30,m)[:,None]; p0=q.random(m)[:,None]*6.28; e1=np.cross(d,[0,0,1.]); e1/=np.linalg.norm(e1,axis=1)[:,None]+1e-9; e2=np.cross(d,e1); ln=R0*q.uniform(.6,1.05,m)[:,None]
        P=h+d[:,None]*(A*1.0)[None,None]+d[:,None]*(ln*t)[...,None]+(e1[:,None]*np.cos(f*t+p0)[...,None]+e2[:,None]*np.sin(f*t+p0)[...,None])*(.0075 if style=='curly' else .006); strands(P,.0016,vary(c1,c2,m)); soft(*(h-[0,0,A[2]*.98+R0*.5]),2*A[0]+R0*.9,2*A[1]+R0*.9,2*A[2]+R0*.8,mat(c1,.9),1); return
    N_=int(n*1.1); d=q.normal(size=(N_*3,3)); d/=np.linalg.norm(d,axis=1)[:,None]
    lo=np.where(d[:,1]>.30,(.24+.10*np.clip((d[:,1]-.3)/.6,0,1)) if style in('long','bob','pony','bun') else .40+.40*(d[:,1]-.3),np.where(d[:,1]>-.15,.02,-.42)) # hairline: low and round for the long styles, so no bare triangle shows from above
    d=d[d[:,2]>lo+q.normal(size=len(d))*.03][:N_]; N_=len(d); L_={'buzz':.10,'short':.55,'mess':.6,'side':.85,'long':3.3,'pony':1.9,'bun':1.9,'bob':2.3}[style]
    G=2500 if style=='buzz' else 420 if style in('short','mess','side') else 620; gi=q.choice(N_,G,replace=False); from scipy.spatial import cKDTree; ci=cKDTree(d[gi]).query(d)[1]
    jit=q.normal(size=(G,3))*{'mess':1.1,'short':.42,'side':.28,'buzz':.3}.get(style,.10); gl=q.random(G); gc=q.uniform(.55,1.35,G); crown=np.array([.12,-.5,.86]); crown/=np.linalg.norm(crown); K=12
    sgn=np.where(d[:,0]>(-.38 if style=='side' else -.34 if style in('long','bob') else .0)+.03*np.sin(d[:,1]*9),1.,-1.)[:,None]; ln=L_*q.uniform(.8,1.08,N_)[:,None]
    def flow(x):
        if style in('short','mess','buzz'): r=x-crown; f=r/(np.linalg.norm(r,axis=1)[:,None]+.12)+np.cross(crown,x)*.7
        elif style=='side': f=np.concatenate([sgn,np.full_like(sgn,.35),0*sgn],1)
        elif style in('pony','bun'): f=np.array([0,-1.,.18])-x
        else: r=x-crown; f=r/(np.linalg.norm(r,axis=1)[:,None]+.10)+np.cross(crown,x)*.30 # falls from the crown all round, with a fringe
        f=f+jit[ci]; f=f-x*(f*x).sum(1)[:,None]; return f/(np.linalg.norm(f,axis=1)[:,None]+1e-6)
    P=np.zeros((N_,K,3)); x=d.copy(); drop=np.zeros((N_,1)); base={'buzz':.006,'pony':.02,'bun':.02}.get(style,.05); amp={'buzz':.01,'mess':.17,'short':.11,'side':.10,'pony':.025,'bun':.025}.get(style,.06)
    for k in range(K):
        tt=k/(K-1); prof=math.sin(min(tt*2.2,1.57)); lf=1+(base+amp*gl[ci][:,None])*prof+q.uniform(0,.012,(N_,1)); p=x*A*lf; p[:,2]-=drop[:,0]; p[:,:2]*=1+drop*.35; P[:,k]=p
        st=ln/(K-1); free=((x[:,2:3]<.02)|((x[:,1:2]>.35)&(x[:,2:3]<.30)))&np.full((N_,1),style in('long','bob')); x2=x+flow(x)*np.where(free,0,st); x=x2/np.linalg.norm(x2,axis=1)[:,None]; drop=drop+np.where(free&(x[:,1:2]<.35),st*.10,0)
    tt=np.linspace(0,1,K)[None,:,None]; P=P*(1-.6*tt**1.3)+P[gi][ci]*.6*tt**1.3; P+=h+[0,.001 if lg else -.006,0]
    if style in('long','bob'): P[:,:,1]-=np.linspace(0,.02,K)[None]
    strands(P,.0016,vary(c1,c2,N_,j=.3)*gc[ci][:,None]); a=soft(*(h-[0,.008,A[2]*.985]),2*A[0]*.985,2*A[1]*.96,2*A[2]*.985,mat(c1,.95),1)
    if style=='pony': m=1600; s=np.linspace(0,1,12)[None]; j=q.normal(size=(m,2))*.012; P=np.stack([j[:,:1]*(1+1.6*np.sin(s*2.6)),-.105-.09*np.sin(s*1.7)+j[:,1:]*.8+0*s,.03-.26*s**1.4+0*j[:,:1]],-1)+h; strands(P,.002,vary(c1,c2,m,j=.35)); ring(*(h+[0,-.108,.028]),.016,.005,mat('#8a2030',.7))
    if style=='bun': m=1500; a=q.random(m)*6.28; s=np.linspace(0,1.8,12)[None]; P=np.stack([.030*np.cos(a[:,None]+s)*q.uniform(.5,1,m)[:,None],-.115+.028*np.sin(a[:,None]+s)*q.uniform(.5,1,m)[:,None],.055+.012*np.cos(s)+0*a[:,None]],-1)+h; strands(P,.002,vary(c1,c2,m,j=.35)); soft(*(h+[0,-.115,.02]),.058,.056,.045,mat(c1,.8),1)
SK=['#f0c8a8','#dca47c','#c08a60','#96643e','#6e4428','#4a2c1c']
HC={'black':('#0c0a09','#2c221c'),'brown':('#2a170c','#6a4426'),'blond':('#8a6a34','#d8bc80'),'red':('#5a200c','#a84c20'),'grey':('#6a6866','#c4c0ba')}
def limb(a,b,c,r): return tube(np.vstack([np.linspace(a,b,6),np.linspace(b,c,7)[1:]]),np.interp(np.linspace(0,1,12),[0,.5,1],r),None,16)
def hand(w,dr,m,side,curl=0,s=1):
    w=np.array(w,float); d=np.array(dr,float); d/=np.linalg.norm(d); up=np.array([0,0,1.]) if abs(d[2])<.8 else np.array([0,1.,0]); sd=np.cross(d,up); sd/=np.linalg.norm(sd); O=[tube([w-d*.02,w+d*.035,w+d*.075],[.024*s,.034*s,.034*s],None,12)]
    for i in range(4): a=w+d*.07+sd*(i-1.5)*.017; ln=.07-.008*abs(i-1.3); O.append(tube([a,a+d*ln*.5-up*.006*curl,a+d*ln-up*.028*curl],[.0095,.009,.0075],None,8))
    a=w+d*.03-sd*side*.028; O.append(tube([a,a+d*.03-sd*side*.024,a+d*.055-sd*side*.028],[.011,.010,.008],None,8)); return merge(O,m,.0045,4)
POSE=dict(stand=dict(e=((-.235,-.035,1.14),(.235,-.035,1.14)),w=((-.245,.05,.90),(.245,.05,.90)),k=((-.10,.03,.5),(.10,.03,.5)),a=((-.11,-.01,.09),(.11,-.01,.09)),fr=(8,-8)),
 walk=dict(e=((-.26,.10,1.16),(.27,-.17,1.17)),w=((-.23,.29,1.03),(.26,-.27,.93)),k=((-.10,-.03,.5),(.10,.20,.53)),a=((-.10,-.33,.17),(.10,.27,.10)),fr=(4,-4)),
 run=dict(e=((-.27,.16,1.20),(.29,-.24,1.24)),w=((-.17,.36,1.24),(.24,-.13,1.02)),k=((-.10,-.10,.52),(.10,.36,.72)),a=((-.10,-.52,.40),(.10,.33,.30)),fr=(2,-2),lean=.09),
 reach=dict(e=((-.27,.18,1.12),(.27,.18,1.12)),w=((-.20,.44,.98),(.20,.44,.98)),k=((-.11,.08,.5),(.11,-.02,.5)),a=((-.12,.10,.09),(.12,-.18,.09)),fr=(6,-6),lean=.10),
 carry=dict(e=((-.27,.03,1.12),(.27,.03,1.12)),w=((-.20,.28,1.02),(.20,.28,1.02)),k=((-.11,.08,.5),(.11,-.02,.5)),a=((-.12,.12,.09),(.12,-.14,.09)),fr=(6,-6)),
 phone=dict(e=((-.245,.0,1.10),(.245,-.0,1.10)),w=((-.115,.205,1.125),(.085,.195,1.13)),k=((-.10,.03,.5),(.10,.03,.5)),a=((-.11,-.01,.09),(.11,-.01,.09)),fr=(8,-8)),
 swim=dict(e=((-.31,-.10,1.14),(.29,-.10,1.66)),w=((-.29,-.02,.88),(.17,.02,1.90)),k=((-.10,-.06,.5),(.10,.05,.5)),a=((-.11,-.10,.12),(.11,.02,.10)),fr=(8,-8)),
 sit=dict(e=((-.27,.12,1.12),(.27,.12,1.12)),w=((-.16,.36,1.12),(.16,.36,1.12)),k=((-.11,.46,.55),(.11,.46,.55)),a=((-.12,.50,.09),(.12,.50,.09)),fr=(4,-4)))
def gait(ph,kind='walk'):
    "one moment of a stride; ph runs from 0 to 1. Feet stand still on the ground while the body passes over them"
    A,lift,lean,arm=(.30,.10,0,.27) if kind=='walk' else (.44,.34,.09,.34) if kind=='run' else (.24,.07,0,0)
    a=[];k=[];e=[];w=[]
    for i,s in enumerate((-1,1)):
        t=(ph+.5*i)%1; st=.5 if kind!='run' else .4
        if t<st: y=A*(1-2*t/st); z=.09; b=0
        else: u=(t-st)/(1-st); y=-A*math.cos(math.pi*u); b=math.sin(math.pi*u); z=.09+lift*b*(1.25-.5*u)
        a.append((s*.105,y-.03,z)); k.append((s*.10,y*.42+.05+(.16 if kind!='run' else .30)*b,.50+.10*b)); c=math.cos(2*math.pi*t)
        if kind=='carry': e.append((s*.27,.03,1.12)); w.append((s*.20,.28,1.02))
        elif kind=='run': e.append((s*.275,-.05-.19*c,1.20+.03*c)); w.append((s*(.215-.03*c),.10-arm*c,1.12-.12*c))
        else: e.append((s*.262,-.035-.13*c,1.155)); w.append((s*(.245-.015*max(-c,0)),.02-arm*c,.96+.05*abs(c)))
    return dict(e=e,w=w,k=k,a=a,fr=(5,-5),lean=lean)
def held_phone(sk):
    "phone resting in the right palm in front of the chest, screen tilted up to the face, thumb over the edge"
    M=Matrix.Translation((.018,.292,1.205))@Matrix.Rotation(math.radians(8),4,'Z')@Matrix.Rotation(math.radians(24),4,'X'); a=set(bpy.data.objects); itm_phone(0,0)
    for o in bpy.data.objects:
        if o not in a: o.matrix_world=M@o.matrix_basis
    merge([tube([[.075,.235,1.185],[.062,.268,1.222],[.030,.292,1.232]],[.012,.0105,.0085],None,10)],sk,.0045,3)
def person(pose='stand',skin=1,hr=('short','black'),top='#5a3a8a',sleeve='long',pants='#26344c',shoe='#e4e2de',build=1.0,wide=1.0,hat=None,bag=None,short=False,vest=None,glasses=False,topm=None,collar=None,twist=0,skirt=None,hood=False,chest=True,belt=None,pm=None,shirtless=False,headturn=0):
    if hat and hr[0] in('short','mess','side','curly','afro'): hr=('buzz',hr[1])
    p=POSE[pose]; sk=skinm(SK[skin] if isinstance(skin,int) else skin); tm=topm or cloth(top); pm=pm or cloth(pants,700,.5); ln=p.get('lean',0); sw=.180*wide*build; S=[np.array([s*sw,ln-(.02*s*twist),1.405]) for s in(-1,1)]; O=[]
    if shirtless: tm=sk
    O+=[soft(0,ln*.7,1.02,.36*wide*build,.225*build,.46,None,.75),soft(0,ln*.3,.86,.32*wide*build,.215*build,.34,None,.8),tube([S[0]*[1,1,1],[0,ln-.02,1.425],S[1]],[.058*build,.075*build,.058*build],None,16),tube([[0,ln-.01,1.36],[0,ln+.005,1.47]],[.09,.055],None,16)]
    for i,s in enumerate((-1,1)):
        E=np.array(p['e'][i],float)*[wide*build,1,1]+[0,ln,0]; W=np.array(p['w'][i],float)*[1,1,1]+[0,ln*.8,0]
        if sleeve=='long': O.append(limb(S[i],E,W,[.062*build,.052*build,.038*build]))
        elif shirtless: O.append(limb(S[i],E,W,[.056*build,.043*build,.028*build]))
        elif sleeve=='short': m_=S[i]*.45+E*.55; O.append(tube(np.linspace(S[i],m_,5),[.064*build,.063*build,.062*build,.062*build,.063*build],None,16)); merge([limb(S[i]*.6+E*.4,E,W,[.045*build,.042*build,.028*build])],sk,.007,4)
        else: merge([limb(S[i],E,W,[.055*build,.043*build,.028*build])],sk,.007,4)
        hand(W,(W-E) if pose!='phone' else ([-.42,.80,.35] if s>0 else [.80,.55,.45]),sk,s,curl=1.0 if pose in('walk','run','carry','sit','gait') else -.6 if pose=='phone' and s>0 else .8 if pose=='phone' else .3)
        if pose=='phone' and s>0: held_phone(sk)
    merge(O,tm,.009,5,noise=.010 if not shirtless else 0)
    if collar: ring(0,ln+.004,1.468,.060,.013,cloth(collar),sy=1.1)
    if hood: soft(0,ln-.115,1.36,.25,.15,.13,tm,.8,nz=.03); ring(0,ln-.03,1.46,.075,.024,tm,sy=1.1); [tube([[s*.03,ln+.055,1.455],[s*.035,ln+.10,1.40],[s*.033,ln+.118,1.3]],.0035,mat('#e8e6e0',.8),6) for s in(-1,1)]
    O=[soft(0,0,.80,.33*build*wide,.22*build,.22,None,.8)]
    for i,s in enumerate((-1,1)):
        K_=np.array(p['k'][i],float); A_=np.array(p['a'][i],float); H=np.array([s*.09*build,0,.90]); 
        if short: O.append(tube(np.linspace(H,H*.25+K_*.75,5),[.088*build,.088,.086,.086,.088],None,16)); merge([limb(H*.5+K_*.5,K_,A_,[.06,.052,.036])],sk,.008,4)
        else: O.append(limb(H,K_,A_,[.088*build,.066*build,.052]))
        f=math.radians(p['fr'][i]); dy=np.array([math.sin(-f)*-1*0+math.sin(-f),math.cos(f)]); c=A_[:2]+dy*.055; z=max(A_[2]-.085,0); shm=mat(shoe,.5,bump=.1,bscale=200); soft(c[0],c[1],z,.098,.285,.10,shm,.62,rot=math.degrees(f)*1,ez=.7); soft(c[0],c[1],z,.104,.292,.035,mat('#e8e8e4' if shoe!='#e4e2de' else '#b8b8b4',.6),.62,rot=math.degrees(f),ez=.4); [tube([[c[0]-.022,c[1]+.02+j*.022,z+.098-j*.006],[c[0]+.022,c[1]+.02+j*.022,z+.098-j*.006]],.003,mat('#f0f0ee',.8),5) for j in range(4)]
    if skirt: 
        a=np.linspace(0,2*np.pi,97)[:-1]; pr=[(.15,.98),(.19,.85),(.25,.66),(.29,.52)]; V=np.vstack([np.c_[r*build*(1+.022*k*np.sin(11*a+.6*np.sin(3*a)))*np.cos(a),r*.82*build*(1+.022*k*np.sin(11*a+.6*np.sin(3*a)))*np.sin(a),0*a+z] for k,(r,z) in enumerate(pr)]); mk(V,np.concatenate([np.stack([k*96+np.arange(96),k*96+(np.arange(96)+1)%96,(k+1)*96+(np.arange(96)+1)%96,(k+1)*96+np.arange(96)],-1) for k in range(3)]),skirt if not isinstance(skirt,str) else cloth(skirt),smooth=True)
    merge(O,pm,.011,5,noise=.010)
    if belt: ring(0,0,.95,.155*build*wide,.018,mat(belt,.5),sy=.66)
    # head
    h=np.array([0,ln*1.35+.022,1.615]); a=set(bpy.data.objects)
    H=[soft(h[0],h[1],h[2]-.115,.158,.198,.232,None,1),soft(0,h[1]+.055,h[2]-.115,.10,.09,.09,None,.9),tube([[0,h[1]+.085,h[2]+.015],[0,h[1]+.108,h[2]-.028]],[.010,.0135],None,10),tube([[0,ln,1.42],[0,h[1]-.01,1.55]],[.056,.055],None,16)]+[soft(s*.082,h[1]-.004,h[2]-.045,.022,.042,.062,None,.9,rot=s*-18) for s in(-1,1)]; merge(H,sk,.0055,4)
    if hat!='full': hair(hr[0],*HC[hr[1]],h)
    if glasses: [tube(np.c_[rr(.052,.012,.005)+[s*.032,h[1]+.103],np.full(32,h[2]+.012)],.0025,black(.2),6,True) for s in(-1,1)]; [tube([[s*.058,h[1]+.10,h[2]+.012],[s*.084,h[1]+.05,h[2]+.012],[s*.084,h[1]-.02,h[2]+.01]],.0025,black(.2),6) for s in(-1,1)]
    if hat and hat!='full':
        k,c=hat
        if k=='cap': cap_(0,0,0,c) ; 
        if k=='police': m=mat(c,.6); lathe([(0,.125),(.09,.124),(.122,.112),(.132,.095),(.128,.08),(.10,.05),(.097,0)],0,0,0,m,48); a_=np.linspace(.45,np.pi-.45,20); prism(np.vstack([np.c_[.092*np.cos(a_),.092*np.sin(a_)],np.c_[.10*np.cos(a_[::-1]),.055+.10*np.sin(a_[::-1])]]),.0,.007,black(.15),.002); soft(0,.108,.06,.03,.012,.03,mat('#d8b850',.25,1),.7)
        if k=='hard': m=mat(c,.3,0,.5); lathe([(0,.12),(.05,.115),(.09,.085),(.108,.03),(.112,.0),(.14,-.004),(.14,-.008),(.11,-.01)],0,0,0,m,48).scale[1]=1.18; [box(x,0,.075,.014,.2,.045-abs(x)*.25,m,.006) for x in(-.03,0,.03)]
        if k=='fire': m=mat(c,.35,0,.4); lathe([(0,.13),(.05,.12),(.09,.08),(.105,.02),(.16,-.01),(.16,-.018),(.10,.0)],0,0,0,m,48).scale[1]=1.25; [tube([[.0,0,.135],[.105*math.cos(b),.12*math.sin(b),.02]],.007,m,8) for b in np.arange(8)*.785]
        if k=='straw': m=mat(c,.9,noise=.25,nscale=60,bump=.6,bscale=160); lathe([(0,.10),(.07,.095),(.09,.04),(.095,.0),(.19,-.012),(.20,-.006),(.19,-.018)],0,0,0,m,56); ring(0,0,.012,.095,.009,mat('#5a2a1c',.7))
        if k=='chef': m=mat('#ecebe6',.8,bump=.15,bscale=30); soft(0,0,.05,.26,.27,.13,m,.95,nz=.05); cyl(0,0,-.02,.093,.1,m)
        if k=='beanie': m=cloth(c,260,.3); lathe([(0,.128),(.04,.12),(.08,.085),(.098,.03),(.102,-.01),(.098,-.02)],0,0,0,m,48).scale[1]=1.16; soft(0,0,.12,.05,.05,.045,m,1,nz=.06)
        new=[o for o in bpy.data.objects if o not in a and False]
        hz=h[2]+.018; off=[o for o in bpy.data.objects][-1:]
        for o in _hatobjs(a): 
            o.location=(o.location.x+h[0],o.location.y+h[1]-.0,o.location.z+hz) 
            if k=='cap': o.scale=(1,1.16,1); o.rotation_euler[2]=math.pi
    if vest: 
        m=vest if not isinstance(vest,str) else cloth(vest,500,.35); merge([soft(0,ln*.7,1.0,.385*wide*build,.262*build,.44,None,.7),tube([S[0]*[.72,1,1.012],[0,ln-.02,1.437],S[1]*[.72,1,1.012]],[.062*build,.078*build,.062*build],None,16)],m,.009,4)
    if bag: m=cloth(bag,400,.4); soft(0,ln-.215,1.0,.29,.19,.42,m,.35,nz=.006); soft(0,ln-.30,1.03,.22,.07,.2,m,.4); [tube([[s*.10,ln-.13,1.42],[s*.11,ln-.03,1.475],[s*.115,ln+.09,1.40],[s*.125,ln+.11,1.2]],.016,m,8) for s in(-1,1)]
_person0=person
def person(pose='stand',kid=None,**k):
    a=set(bpy.data.objects); _person0(pose,**k)
    if kid: # a child: smaller, with a head that is a little large for the body
        bpy.context.view_layer.update(); M=Matrix.Scale(kid,4)
        for o in bpy.data.objects:
            if o not in a: o.matrix_world=M@o.matrix_basis
_mark=[None]
def _hatobjs(a): return [o for o in bpy.data.objects if o not in a and o.location.length<.2 and not o.modifiers.get('r') and not any(x.name.startswith('leaf') or x.name.startswith("('leaf") for x in o.data.materials) and o.matrix_basis.translation.z<.2 and _low(o)]
def _low(o): 
    n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3)[:,2].max()<.5
def N_(id,t,sub,w=1.25,h=None,g='pave',cat='people',**k): return reg(id,t,cat,w,h or w,g,sub=sub,px=k.pop('px',820),**k)
PL=dict(skin=1,hr=('short','black'),top='#56256e',hood=True,pants='#22304a')
N_('n01','Player','Purple top and black hair, from your page 1')(lambda:person('stand',**PL))
N_('n02','Player walking','')(lambda:person('walk',**PL))
N_('n03','Player sprinting','',1.45)(lambda:person('run',**PL))
@N_('n04','Player moving the crate','From your page 1',1.9,None,'dirt')
def f():
    with at(0,-.45): person('reach',**PL)
    with at(0,.48): crate(0,0,.8)
@N_('n05','Player carrying a box','')
def f():
    person('carry',**PL)
    with at(0,.36,0,.98): box(0,0,0,.42,.32,.26,mat('#a87c4c',.85,noise=.1,nscale=14),.006); box(0,0,.26,.425,.045,.001,mat('#e06a18',.35),0)
@N_('n06','Player on the phone','')
def f(): person('phone',**PL)
@N_('n07','Player driving','Seen without the car roof',1.5)
def f():
    person('sit',**PL); sm=mat('#4a4643',.6,bump=.1); soft(0,.05,.45,.55,.58,.2,sm,.3); soft(0,-.2,.55,.55,.2,.75,sm,.35); wheel(0,.42,1.1,.19)
@N_('n08','Player swimming','',2.3,None,'water',cy=.02)
def f():
    a=set(bpy.data.objects); person('swim',**{**PL,'hood':False,'shirtless':True,'sleeve':'none','short':True,'pants':'#c83a2a','shoe':SK[1]})
    M=Matrix.Translation((0,-1.05,-.05))@Matrix.Rotation(math.radians(-85.5),4,'X')
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o not in a: o.matrix_world=M@o.matrix_basis
    [spot(x,y,r,'#e8f6f8',a_,z=.03+.004*x,rough=.3,ns=5,sx=u,sharp=.6) for x,y,r,a_,u in((-.12,-.98,.34,.75,1),(.14,-1.02,.36,.75,1),(-.36,.1,.22,.35,.6),(.36,.15,.24,.35,.6),(.2,.92,.2,.6,1),(-.3,-.25,.2,.4,.7))]
def grid_people(L_,cols,dx=.68,dy=.66):
    rows=-(-len(L_)//cols)
    for i,k in enumerate(L_):
        with at((i%cols-(cols-1)/2)*dx,((rows-1)/2-i//cols)*dy): person('stand',**k)
@N_('n10','Skin colors','Customize Character',2.25,1.4,'plain',el=70,px=1100)
def f(): grid_people([dict(skin=i,hr=(('short','side','mess')[i%3],'black' if i>1 else 'brown'),top='#c8c6c0',sleeve='short',pants='#26344c') for i in range(6)],3)
@N_('n11','Hair styles','Customize Character',3.6,1.4,'plain',el=70,px=1300)
def f(): grid_people([dict(skin=i%6 if i!=4 else 5,hr=h,top='#3a4048',sleeve='short',wide=.92 if h[0] in('long','pony','bun','bob') else 1) for i,h in enumerate((('buzz','black'),('short','brown'),('mess','red'),('side','blond'),('afro','black'),('curly','brown'),('long','brown'),('bob','black'),('pony','blond'),('bun','red')))],5)
@N_('n12','Clothes','Customize Character',2.95,1.4,'plain',el=70,px=1200)
def f(): grid_people([dict(top='#e4e2dc',sleeve='short',pants='#2a3a58'),dict(topm=cloth('#8a1c1c',check=('#16181c',9)),pants='#3a3228',shoe='#5a3a20',hr=('side','brown')),dict(top='#2a2c30',hood=True,pants='#5a5c5a',hr=('mess','brown'),skin=2),dict(top='#1c2230',pants='#1c2230',shoe='#1a1210',collar='#e8e6e0',hr=('side','black')),dict(topm=cloth('#e8e4d8',stripe=('#1f3f6a',12)),pants='#d8ccb0',hr=('pony','brown'),wide=.92,skin=3),dict(top='#c8506a',sleeve='none',skirt='#c8506a',hr=('long','blond'),wide=.9,skin=0,short=True),dict(top='#4a5a3a',vest='#6a4a2a',pants='#2a2a2c',hr=('short','red'),skin=0),dict(top='#e0a020',sleeve='short',short=True,pants='#3a5a7a',hr=('curly','black'),skin=4)],4)
@N_('n13','Accessories','Customize Character',2.95,1.4,'plain',el=70,px=1200)
def f(): b=dict(top='#5a6068'); grid_people([dict(b,hat=('cap','#a81c1c')),dict(b,hat=('beanie','#c89a2a'),skin=2),dict(b,hat=('straw','#d8bc80'),hr=('long','brown'),wide=.92),dict(b,glasses=True,hr=('buzz','black'),skin=4),dict(b,bag='#1f4a6a',skin=3),dict(b,hat=('cap','#1a1c20'),bag='#5a5c40',skin=5),dict(b,hr=('bald','black'),glasses=True,skin=1),dict(b,hat=('beanie','#2a2c30'),glasses=True,skin=0)],4)
NPF=lambda:[('Police officer','Also a job for you',dict(top='#16203a',pants='#141a2c',shoe='#101012',hat=('police','#121a30'),belt='#0c0c0d',vest='#10141f',skin=3)),
('Paramedic','911',dict(top='#1c3a5a',pants='#1a2438',shoe='#141416',vest=cloth('#c8d820',stripe=('#d8dcd8',3.2)),hr=('pony','brown'),wide=.93,bag='#b01818')),
('Firefighter','',dict(top='#b89a5a',pants='#b89a5a',shoe='#1a1a1a',hat=('fire','#a81818'),build=1.12,vest=cloth('#a88a4a',stripe=('#d8e020',3.0)))),
('Doctor','',dict(top='#e4e6e6',pants='#4a7a8a',shoe='#e4e2de',hr=('bun','black'),wide=.93,skin=2,collar='#4a7a8a')),
('RideLift driver','',dict(top='#1c1e22',sleeve='short',pants='#33485e',hr=('curly','black'),skin=4,glasses=True)),
('EZmove mover','',dict(top='#e06a18',sleeve='short',pants='#3a3d42',hat=('cap','#e06a18'),build=1.1,skin=2,pose='carry')),
('Mechanic','',dict(top='#2a4468',pants='#2a4468',shoe='#2a1c14',hr=('buzz','brown'),build=1.05,skin=1)),
('Pizza chef','',dict(top='#e8e6e0',pants='#2a2c30',hat=('chef','#fff'),vest='#a81c1c',skin=0)),
('Businessman','',dict(top='#1c222e',pants='#1c222e',shoe='#1c120c',collar='#e8e6e0',hr=('side','grey'),pose='phone',skin=0)),
('Businesswoman','',dict(top='#6a2434',pants='#1c1c20',shoe='#1c1c1e',collar='#e8e6e0',hr=('bob','brown'),wide=.9,pose='walk',skin=1)),
('Construction worker','',dict(top='#4a5058',pants='#6a5a3a',shoe='#8a6030',hat=('hard','#e0b010'),vest=cloth('#e0601a',stripe=('#d8dcd8',3.2)),build=1.08,skin=3)),
('Beachgoer','',dict(shirtless=True,sleeve='none',short=True,pants='#1f8a9a',shoe='#d8b070',hr=('mess','blond'),skin=1,pose='walk')),
('Jogger','',dict(top='#d83a6a',sleeve='none',short=True,pants='#1c1e24',shoe='#d8e020',hr=('pony','black'),wide=.9,pose='run',skin=4)),
('Older neighbor','',dict(topm=cloth('#8a7a5a',check=('#5a6a4a',7)),pants='#5a5244',shoe='#3a2a1c',hr=('short','grey'),glasses=True,skin=0)),
('Student','',dict(top='#2f6a4a',hood=True,pants='#2a3a58',bag='#c89a2a',hr=('afro','black'),skin=5,pose='walk',wide=.95)),
('Farmer','',dict(topm=cloth('#3a5a8a',check=('#d8dce0',8)),pants='#33485e',shoe='#5a3a20',hat=('straw','#d0b070'),build=1.06,skin=2)),
('Shop cashier','ValueMart',dict(top='#e4e2dc',vest='#1d5aa6',pants='#22242a',hr=('long','red'),wide=.92,skin=0)),
('Girl, about 11','',dict(top='#e8b020',sleeve='short',pants='#3f5f8c',shoe='#d8465a',hr=('pony','brown'),bag='#7a3fa8',wide=.88,skin=2,kid=.84)),
('Boy, about 11','',dict(topm=cloth('#2f7ac0',stripe=('#eceae4',9)),sleeve='short',short=True,pants='#5a5f52',shoe='#2f9a5a',hat=('cap','#d8301f'),hr=('short','black'),wide=.92,skin=4,kid=.86))]
for i,(t,s,k) in enumerate(NPF()):
    k=dict(k); ps=k.pop('pose','stand')
    def f(i=i,ps=ps,t=t):
        k=dict(NPF()[i][2]); k.pop('pose',0); person(ps,**k)
        if 'mover' in t:
            with at(0,.36,0,.98): box(0,0,0,.42,.32,.26,mat('#a87c4c',.85,noise=.1,nscale=14),.006); box(0,0,.26,.425,.045,.001,mat('#e06a18',.35),0)
        pass
    N_(f'n{20+i}',t,s,1.45 if ps=='run' else 1.25,None,{'Beachgoer':'sand','Farmer':'field2','Mechanic':'garage','Jogger':'pave'}.get(t,'pave'))(f)
G['field2']=lambda:tex('dirt',1.2)
# ---- pets
def pet(kind,coat,c=1.0,ear='up',tail='up',fur=.013,n=120000,snout=.10,fat=1.0,leg=.3,L=.62,headr=.075,curly=False,seed=3,collar_='#b81c1c',eye='#1a1008',ph=None):
    z=leg; B=[]; m=mat('#2a2018',.9); w=.105*fat
    B+=[tube(np.c_[np.array([0,.0,.0,.0,.0,0]),np.linspace(-L/2,L/2,6),z+np.array([.03,.04,.03,.04,.06,.08])],np.array([.055,.098,.086,.094,.112,.080])*fat*(L/.62)**.6,None,20),tube([[0,L/2-.03,z+.08],[0,L/2+.09,z+.19]],[.078*fat**.5*(L/.62)**.5,.058*(L/.62)**.5],None,16)]
    hc=np.array([0,L/2+.14*(L/.62)**.6,z+.24*(L/.62)**.4]); hr_=headr; B+=[soft(hc[0],hc[1]-.01,hc[2]-hr_,2*hr_,2.1*hr_,1.8*hr_,None,.95),tube([[0,hc[1]+hr_*.6,hc[2]-.018],[0,hc[1]+hr_*.7+snout,hc[2]-.034]],[hr_*.62,hr_*.40],None,14)]
    for s in(-1,1):
        for y in(-L*.38,L*.34):
            f=u=0
            if ph is not None: # diagonal legs move together
                t=(ph+(.5 if (s>0)==(y>0) else 0))%1; f=L*.19*(1-4*t) if t<.5 else -L*.19*math.cos(2*math.pi*(t-.5)); u=.22*leg*max(0,math.sin(2*math.pi*(t-.5))) if t>=.5 else 0
            B.append(tube([[s*w*.72,y,z],[s*w*.8,y+.02+f*.45,z*.5+u*.6],[s*w*.8,y+.01+f,.03+u],[s*w*.8,y+.05+f,.02+u]],[.05*fat,.032,.026,.026],None,10))
        if ear=='up': B.append(tube([[s*hr_*.62,hc[1]-.022,hc[2]+hr_*.45],[s*hr_*.86,hc[1]-.035,hc[2]+hr_*1.35]],[hr_*.36,.008],None,8))
        if ear=='flop': B.append(soft(s*hr_*1.12,hc[1]-.03,hc[2]-hr_*.85,hr_*.55,hr_*1.05,hr_*1.5,None,.9,rot=s*14))
    t=np.linspace(0,1,14); tl=.34*(L/.62)
    T_=dict(up=np.c_[.05*np.sin(t*3),-L/2-.03-tl*.75*np.sin(t*1.6),z+.06+tl*.55*t**1.5],curl=np.c_[.05*np.sin(t*5),-L/2-.02-.10*np.sin(t*4),z+.08+.14*np.sin(t*2.4)],long=np.c_[.13*np.sin(t*4.2)*t,-L/2-.02-tl*t,z+.05-.10*np.sin(t*2)],stub=np.c_[0*t,-L/2-.02-.05*t,z+.08+.02*t])[tail]
    if ph is not None: T_[:,0]+=.055*np.sin(2*math.pi*ph-1.2*t)*t
    B.append(tube(T_,np.interp(t,[0,.5,1],[.026,.03 if tail!='long' or kind=='dog' else .021,.012])*(1.5 if fur>.022 else 1),None,10)); o=merge(B,m,.009,5)
    dg=bpy.context.evaluated_depsgraph_get(); ev=o.evaluated_get(dg).to_mesh(); V=np.empty(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',V); V=V.reshape(-1,3); Nn=np.empty(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('normal',Nn); Nn=Nn.reshape(-1,3); up_=np.where(Nn[:,2]>-.3)[0]
    q=np.random.default_rng(seed); i=q.choice(up_,n); P0=V[i]+q.normal(size=(n,3))*.004; N1=Nn[i]; onhead=P0[:,1]>hc[1]-.08; back=np.tile([0,-1.,-.12],(n,1)); back[onhead]=np.c_[(P0[onhead,0])*4,-.8+0*P0[onhead,0],0*P0[onhead,0]]; tan=back-N1*np.sum(back*N1,1)[:,None]; tan/=np.linalg.norm(tan,axis=1)[:,None]+1e-6; ln=fur*q.uniform(.6,1.2,n)*np.where(P0[:,1]>hc[1]+hr_*.5,.35,1); t=np.linspace(0,1,5)
    d1=tan+N1*(.55 if not curly else 1.0)+q.normal(size=(n,3))*(.16 if not curly else .7); P=P0[:,None]+d1[:,None]*(ln[:,None]*t)[...,None]-np.array([0,0,1])*(ln[:,None]*.25*t**2)[...,None]
    col=coat(P0,hc,hr_,q)*q.uniform(.72,1.2,(n,1))*c; strands(P,.0015,np.clip(col,0,1)); _b=lib.mat(tuple(float(v) for v in col[P0[:,1]<hc[1]-.1].mean(0)*.55),.95); o.data.materials[0]=_b; ev=None; 
    soft(0,hc[1]+hr_*.7+snout-.002,hc[2]-.034+hr_*.12,.034 if kind=='dog' else .016,.024 if kind=='dog' else .012,.022,mat('#0e0a0a' if kind=='dog' else '#c08078',.25,0,.4),.9)
    for s in(-1,1): soft(s*hr_*.52,hc[1]+hr_*.72,hc[2]+hr_*.22,.017,.015,.014,mat(eye,.05,0,1),1)
    if collar_: y=L/2+.045; tube([[.085*(L/.62)**.5*fat**.4*math.cos(a),y-.03*math.sin(a),z+.13+.085*(L/.62)**.5*math.sin(a)] for a in np.linspace(0,6.28,40)[:-1]],.012,mat(collar_,.5),8,True)
def solid(a,b=None): return lambda P,hc,hr,q:vary(a,b or a,len(P))
def bands(base,dark,k=34,belly=None):
    def f(P,hc,hr,q): s=np.sin(P[:,1]*k*2+2.2*np.abs(P[:,0])*18+np.sin(P[:,0]*40)*.6)>.25; c=vary(base,base,len(P),j=.2); c[s]=vary(dark,dark,s.sum(),j=.2); return c
    return f
def saddle(tan,blk,wid=.085):
    def f(P,hc,hr,q): m=(np.abs(P[:,0])+q.normal(size=len(P))*.012<wid)&(P[:,1]<hc[1]-.1)|((P[:,1]>hc[1]+hr*.55)); c=vary(tan,tan,len(P),j=.25); c[m]=vary(blk,blk,m.sum(),j=.25); return c
    return f
def husky(P,hc,hr,q): m=(np.abs(P[:,0])+q.normal(size=len(P))*.012<.095)&(P[:,1]<hc[1]+hr*.25); c=vary('#dedcd8','#eceae6',len(P)); c[m]=vary('#2c3036','#6a7078',m.sum()); k=m&(np.abs(P[:,0])<.012)&(P[:,1]>hc[1]); c[k]=vary('#e8e6e2','#e8e6e2',k.sum()); return c
def corgi(P,hc,hr,q): w=(np.abs(P[:,0])<.018)&(P[:,1]>hc[1]-.02)|((P[:,1]>hc[1]-.19)&(P[:,1]<hc[1]-.10)); c=vary('#a8642a','#d8944a',len(P)); c[w]=vary('#e8e6e0','#e8e6e0',w.sum()); return c
def spots(P,hc,hr,q): c=vary('#e4e2dc','#efeee8',len(P)); s=q.uniform([-.12,-.4,0],[.12,.45,0],(46,3)); r=q.uniform(.010,.024,46); d=np.min(np.hypot(P[:,None,0]-s[None,:,0],P[:,None,1]-s[None,:,1])-r[None],1); m=d<0; c[m]=vary('#141210','#241e1a',m.sum()); return c
def siam(P,hc,hr,q): f=np.clip(np.maximum((P[:,1]-hc[1])/.05+.2,np.maximum((-.24-P[:,1])/.06,(P[:,2]-hc[2]-hr*.6)/.02)),0,1)[:,None]; return vary('#d8c8b0','#e8dcc8',len(P))*(1-f)+vary('#2a1c16','#3a2820',len(P))*f
def calico(P,hc,hr,q): n=fbm(P[:,0]*1+3,P[:,1]*1+3,9,4,3); c=vary('#e8e4da','#efece4',len(P)); m=n>.55; c[m]=vary('#c06a24','#d88a3c',m.sum()); m=n<.43; c[m]=vary('#18140f','#2a2219',m.sum()); return c
D_=lambda id,t,sub,g='lawn',s=1.5,**k:N_(id,t,sub,s*.75,s,g,cat='pets')(lambda:pet(**k))
D_('k01','Labrador','Dog, PetGo',kind='dog',coat=solid('#b88a4a','#e0c084'),ear='flop',tail='up',fat=1.1)
D_('k02','German shepherd','Dog, PetGo',kind='dog',coat=saddle('#9a6a34','#17120e'),ear='up',tail='long',fur=.019,L=.68)
D_('k03','Husky','Dog, PetGo',kind='dog',coat=husky,ear='up',tail='curl',fur=.024,fat=1.12)
D_('k04','Corgi','Dog, PetGo','lawn',1.15,kind='dog',coat=corgi,ear='up',tail='stub',fur=.017,L=.5,leg=.16,fat=1.1,headr=.07,snout=.075)
D_('k05','Poodle','Dog, PetGo','lawn',1.25,kind='dog',coat=solid('#d8d0c4','#f0ece4'),ear='flop',tail='stub',fur=.026,curly=True,L=.48,headr=.07,snout=.07,fat=1.05,collar_='#3a6ab0')
D_('k06','Dalmatian','Dog, PetGo',kind='dog',coat=spots,ear='flop',tail='up',fur=.007)
CT=dict(kind='cat',L=.36,leg=.17,headr=.055,snout=.022,fat=.95,ear='up',tail='long',n=95000)
C2=lambda id,t,**k:D_(id,t,'Cat, PetGo','oak',.95,**{**CT,**k})
C2('k07','Orange tabby',coat=bands('#d08a3c','#a05a1c'),eye='#6a8a2a')
C2('k08','Black cat',coat=solid('#0e0d0f','#26242a'),eye='#c8b020',collar_='#d8a020')
C2('k09','Grey tabby',coat=bands('#9a968e','#4a4742'),eye='#7a9a3a',collar_='#2a6ab0')
C2('k10','Siamese',coat=siam,eye='#3a7ac8',collar_=None)
C2('k11','Calico',coat=calico,eye='#9a9a2a',fur=.018,collar_='#c03a7a')
if __name__=='__main__': main()
