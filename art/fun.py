"pictures for the game's fun features: stunt vehicles, birds, a puppy, children, toys and surprises"
from ppl import *
from ppl import N_,D_
from veh2 import car,CAB,bigreg,V,V20,OH,MH,dual
from veh import reg as vreg
import lib
PLY=False
V_=lambda id,t,sub,w,h,cat='cars',g='asphalt':reg(id,t,cat,w,h,g,sub=sub,px=900)
P_=lambda id,t,sub,w,h=None,g='pave',px=820:reg(id,t,'street',w,h or w,g,sub=sub,px=px)
# ---------------------------------------------------------------- feathers
def feathers(L,m,ease=.45):
    "L: x,y,z,direction in degrees (0 = toward the tail, + = outward right),length,width,tilt up at the root"
    V=[];F=[];n=7; t=np.linspace(0,1,n); wd=np.array([.45,.85,1,1,.95,.75,.18])
    for x,y,z,a,l,w,h in L:
        a=math.radians(a); d=np.array([math.sin(a),-math.cos(a)]); s=np.array([-d[1],d[0]]); b=len(V)
        for i in range(n):
            c=np.array([x,y])+d*l*t[i]; zc=z+h*(1-t[i])-.10*l*t[i]**2
            V+= [[*(c-s*w/2*wd[i]),zc-.06*w],[*c,zc+.05*w],[*(c+s*w/2*wd[i]),zc-.06*w]]
        for i in range(n-1):
            for j in(0,1): F.append([b+i*3+j,b+i*3+j+1,b+i*3+j+4,b+i*3+j+3])
    return mk(np.array(V),np.array(F),m,smooth=True)
def openwing(s,x0,y0,z,span,chord,cols,flap=0,tip=None):
    "wing seen from above: s side, shoulder at x0,y0; cols: flight feathers, middle cover, small cover"
    lead=lambda t:y0+chord*(.42*np.sin(np.pi*min(t/.62,1)*.5)-.62*max(0,t-.42)**1.5*1.6); zz=lambda t:z+flap*span*t
    for k,(f0,ln,cnt,dz) in enumerate(((.0,1.0,20,0),(.0,.60,19,.010),(.0,.36,18,.018),(.0,.20,17,.024))):
        L=[];T=[]
        for i in range(cnt):
            t=(i+.3)/cnt; a=s*(4+78*max(0,(t-.35)/.65)**1.35); l=chord*ln*(.80+.28*np.sin(np.pi*t**.9))*(1+.10*(t>.55)); w=span/cnt*(2.3 if k==0 else 2.6)
            row=(x0+s*span*(t*.80),lead(t)-.02*chord,zz(t)+dz-.002*i*(1 if k else 1)*.4,a,l,w,.02*chord)
            (T if tip and k==0 and t>.60 else L).append(row)
        feathers(L,cols[min(k,2)]); 
        if T: feathers(T,tip)
    a=np.linspace(0,1,14); tube(np.stack([x0+s*span*a*.82,np.array([lead(t) for t in a])-.03*chord,z+flap*span*a+.012],-1),np.interp(a,[0,.5,1],[.10*chord,.075*chord,.02*chord]),cols[2],12)
def bird(L,W,cols,beak,neck=.3,head=.1,tailw=.12,open=None,span=.7,ph=None,legs=None,tip=None,taill=.18,wingtip=None,eye='#101010',bars=None,beakk=1,bz=None):
    "L length without beak, W body width. cols: flight, cover, body"
    sw=0 if ph is None else math.sin(2*math.pi*ph); ob0=set(bpy.data.objects); bz=bz or W*1.0
    bl=L*(1-neck); yb=-L/2+taill*L*.6+bl*.5-taill*L*.25; B=[soft(0,yb,bz*.55,W,bl*.92,W*.80,None,1)]
    hy=L/2-head*.75; B+=[tube([[0,yb+bl*.28,bz*1.05],[0,yb+bl*.46,bz*1.25],[0,(yb+bl*.46+hy)/2,bz*1.55],[0,hy,bz*1.8]],[W*.30,W*.20,head*.42,head*.42],None,14),soft(0,hy-head*.05,bz*1.8-head*.42,head*.95,head*1.35,head*.9,None,1)]
    merge(B,cols[3] if len(cols)>3 else cols[2],max(.004,W*.02),5); r=lib.R
    # tail
    feathers([(i*tailw*.10,yb-bl*.34,bz*1.0-.002*abs(i),i*5.5,taill*L*1.25,tailw*.32,.01) for i in(-4,4,-3,3,-2,2,-1,1,0)],cols[1] if not tip else cols[2])
    soft(0,yb-bl*.02,bz*.53,W*1.03,bl*.93,W*.86,cols[2],1)
    if open is None:
        for s in(-1,1): # folded wings: a smooth shoulder, then rows of feathers that cross over the tail
            soft(s*W*.275,yb+bl*.13,bz*.62,W*.50,bl*.62,W*.72,cols[2],1,rot=s*5)
            top=lambda t:bz*.62+W*.72*(.93-.42*t)
            for k,(n,ln,ys,m) in enumerate(((6,.60,-.10,wingtip or cols[0]),(8,.36,.00,cols[0]),(8,.24,.05,cols[1] if not bars else bars),(9,.22,.11,cols[2]),(9,.17,.17,cols[1] if not bars else bars),(9,.17,.22,cols[2]))):
                feathers([(s*W*(.44-.36*q),yb+bl*(ys+.05*math.sin(q*3.1)),top(.45-ys)+.006*k*W/.2+W*.10*math.sin(q*3.1),s*(-13+9*q) if k<2 else s*(4-6*q),bl*ln*(1-.12*q),W*.105*(1.5 if k<2 else 1),W*.05) for q in[(e+.5)/n for e in range(n)]],m)
    else:
        for s in(-1,1): openwing(s,s*W*.30,yb+bl*.16,bz*1.12,span/2-W*.30,bl*.50,cols,.10+(.0 if ph is None else .10*sw),wingtip)
    b=mat(beak,.35,0,.3); tube([[0,hy+head*.40,bz*1.8-head*.02],[0,L/2+head*.02,bz*1.8-head*.05],[0,L/2+head*.58*beakk,bz*1.8-head*.16]],[head*.27*beakk**.5,head*.21*beakk,head*.05],b,14); 
    for s in(-1,1): soft(s*head*.40,hy+head*.18,bz*1.8+head*.06,head*.13,head*.15,head*.13,mat(eye,.05,0,1),1)
    if legs and open is None:
        for i,s in enumerate((-1,1)):
            t=((ph or 0)+.5*i)%1; st=0 if ph is None else L*.13*(1-4*t if t<.5 else -math.cos(2*math.pi*(t-.5))); up=0 if ph is None or t<.5 else L*.05*math.sin(2*math.pi*(t-.5)); y=yb+bl*.05+st; lm=mat(legs,.5); tube([[s*W*.22,yb,bz*.7],[s*W*.26,y,.02+up]],L*.012,lm,8); [tube([[s*W*.26,y,.012+up],[s*W*.26+q*L*.03,y+L*.085,.008+up]],L*.011,lm,6) for q in(-1,0,1)]; prism([[s*W*.26,y],[s*W*.26-L*.032,y+L*.08],[s*W*.26+L*.032,y+L*.08]],.004+up,.008+up,lm)
    if ph is not None and open is None: # waddle
        M=Matrix.Rotation(math.radians(5*sw),4,'Z')@Matrix.Translation((W*.05*sw,0,0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o not in ob0 and o.type=='MESH': o.matrix_world=M@o.matrix_basis
WH_=lambda c='#e9e7e1':mat(c,.7,noise=.06,nscale=12)
GOOSE=lambda **k:bird(1.0,.34,[WH_('#dedcd6'),WH_('#e6e4de'),WH_('#eeece7')],'#e07a14',neck=.36,head=.105,tailw=.20,taill=.14,legs='#d8741a',beakk=1.15,**k)
PIG=lambda **k:bird(.33,.125,[mat('#5e646c',.7,noise=.1),mat('#8b929a',.7,noise=.1),mat('#a2a8ae',.7,noise=.1),mat('#3f5a58',.35,.35,.3)],'#2a2a2c',neck=.24,head=.045,tailw=.085,taill=.24,legs='#b0483c',eye='#c8501c',beakk=.72,bars=mat('#3f454d',.7),**k)
GULL=lambda **k:bird(.50,.155,[mat('#8d949b',.7,noise=.05),mat('#a5acb2',.7,noise=.05),mat('#b2b8bd',.7,noise=.05),WH_('#ecebe7')],'#e0a81a',neck=.27,head=.062,tailw=.10,taill=.20,legs='#d89a8c',beakk=.95,**k)
A_=lambda id,t,sub,w,h=None,g='lawn':reg(id,t,'pets',w,h or w,g,sub=sub,px=820)
STEP={} # animals that have a walk: id -> f(ph)
def _a(id,t,sub,w,h,g,fn,step=False):
    A_(id,t,sub,w,h,g)(lambda:fn())
    if step: STEP[id]=fn
_a('k12','White goose','',1.0,1.3,'lawn',GOOSE,True); _a('k13','White goose flying','Wings open',1.9,1.4,'lawn',lambda **k:GOOSE(open=1,span=1.7,wingtip=mat('#2a2826',.6),**k))
_a('k14','Pigeon','',.4,.45,'pave',PIG,True); _a('k15','Pigeon flying','Wings open',.75,.5,'pave',lambda **k:PIG(open=1,span=.64,wingtip=mat('#3e434a',.6),**k))
_a('k16','Seagull','',.5,.65,'sand',lambda **k:GULL(wingtip=mat('#1c1c1e',.6),**k),True); _a('k17','Seagull flying','Wings open',1.4,.8,'sand',lambda **k:GULL(open=1,span=1.2,wingtip=mat('#232426',.6),**k))
D_('k18','Golden puppy','Dog','lawn',.95,kind='dog',coat=solid('#b8803a','#e8c48a'),ear='flop',tail='up',fur=.017,L=.36,leg=.15,fat=.98,headr=.066,snout=.052,collar_='#2f6ad0',n=100000)
@A_('k19','Dolphin','',1.9,2.9,'water')
def f():
    g=mat('#3f525f',.33,0,.35,noise=.22,nscale=1.6); t=np.linspace(0,1,40); y=1.12-2.12*t; r=np.interp(t,[0,.03,.10,.14,.24,.45,.7,.9,1],[.03,.05,.065,.14,.215,.25,.17,.065,.05]); x=.05*np.sin(t*4.5)
    O=[tube(np.stack([x,y,0*t+.30],-1),r,None,30)]
    O.append(prism([[x[-1]-.02,-.93],[x[-1]-.30,-1.10],[x[-1]-.36,-1.24],[x[-1]-.20,-1.17],[x[-1],-1.10],[x[-1]+.20,-1.17],[x[-1]+.36,-1.24],[x[-1]+.30,-1.10],[x[-1]+.02,-.93]],.28,.32,None,0))
    for s in(-1,1): O.append(prism([[.03+s*.14,.52],[.03+s*.40,.30],[.03+s*.50,.12],[.03+s*.36,.17],[.03+s*.15,.34]],.22,.27,None,0))
    q=np.linspace(0,1,12); O.append(tube(np.stack([0*q+.05,.12-.36*q,.50+.24*np.sin(q*2.4)],-1),.032*(1-q*.75),None,10)); merge(O,g,.013,9)
    soft(.012,.69,.455,.05,.03,.012,black(.3),1)
# ---------------------------------------------------------------- children are in ppl.NPF
# ---------------------------------------------------------------- vehicles
@V_('v61','Monster truck','Stunt show',4.2,6.4,'cars','dirt')
def f():
    k=dict(V['v01'][2]); up=.95; k.update(L=5.1,W=2.0,H=k['H']+up,color='#1f9a3c',prof=[(a,b+up) for a,b in k['prof']],wheels=(.93,4.23),era=2015,rough=.15,rust=0,dirt=0,extra=None,mirrors=None,bump=('black','black'),bumpd=(.18,.14),stripes=('#f0b41a',.20,.44)); k['bed']=(3.02,4.86,.80,.45) if k.get('bed') else None
    car(**k); b=black(.45); rb=rubber(); hub=mat('#c9ccd0',.2,1)
    for sy in(1.62,-1.68):
        tube([[-1.5,sy,.84],[1.5,sy,.84]],.10,mat('#3a3d40',.5,.6))
        for s in(-1,1):
            X=np.linspace(-.44,.44,15); tube(np.stack([s*1.16+X,0*X+sy,0*X+.84],-1),.80-.11*np.abs(X/.44)**5,rb,72); tube([[s*1.595,sy,.84],[s*1.63,sy,.84]],[.34,.30],hub,32)
            for i in range(26):
                a=i*2*np.pi/26
                for q in(-1,1): 
                    o=box(0,0,-.03,.40,.085,.07,rb,.012); o.rotation_mode='XYZ'; M=Matrix.Translation((s*1.16+q*.20,sy,.84))@Matrix.Rotation(a+q*.10,4,'X')@Matrix.Translation((0,0,.80))@Matrix.Rotation(math.radians(q*24),4,'Z'); o.matrix_world=M
            tube([[s*.72,sy+(-.35 if sy>0 else .35),1.55],[s*.86,sy,.95]],.055,mat('#e8c21a',.35),12)
    for x in(-.72,.72): tube([[x,-1.0,1.95],[x,-.72,2.62]],.045,chrome(),14)
    tube([[-.72,-.72,2.62],[.72,-.72,2.62]],.045,chrome(),14); [soft(x,-.68,2.63,.20,.16,.16,b,.8) or cyl(x,-.66,2.75,.075,.02,lamp('#fff0c0',.3)) for x in(-.5,-.17,.17,.5)]
    box(0,1.95,2.08,.62,.62,.16,mat('#2a2c2e',.4,.5),.04); [cyl(x,y,2.24,.085,.13,chrome(),28) for x in(-.15,.15) for y in(1.80,2.10)]; [cyl(x,y,2.365,.06,.006,b,24) for x in(-.15,.15) for y in(1.80,2.10)]
@V_('v62','Go-kart','',1.6,2.2,'cars','newroad')
def f():
    P='#c8202b'; p=mat(P,.15,0,1); b=black(.4); st=mat('#2b2d30',.35,.7); al=mat('#b9bdc2',.3,1)
    box(0,.08,.07,.62,1.05,.02,mat('#8c9094',.35,.9),.02); [tube([[s*.33,-.62,.09],[s*.33,.35,.09],[s*.22,.72,.09]],.018,st) for s in(-1,1)]; tube([[-.33,-.62,.09],[.33,-.62,.09]],.018,st); tube([[-.62,-.55,.14],[.62,-.55,.14]],.018,al,14); tube([[-.52,.56,.13],[.52,.56,.13]],.014,al,12)
    for s in(-1,1):
        soft(s*.49,.03,.06,.23,.74,.20,p,.35); soft(s*.49,.10,.245,.12,.34,.012,mat('#eceae4',.3,0,.8),.5)
        for y,w,r in((-.55,.21,.14),(.56,.13,.13)): tube([[s*(.55 if y>0 else .56)-w/2,y,r],[s*(.55 if y>0 else .56)-w/2+.02,y,r],[s*(.55 if y>0 else .56)+w/2-.02,y,r],[s*(.55 if y>0 else .56)+w/2,y,r]],[r*.86,r,r,r*.86],rubber(),40)
    soft(0,.84,.05,.98,.20,.17,p,.45); soft(0,.60,.12,.32,.50,.22,p,.55,tilt=(-10,0)); text('7',.20,0,.62,.40,mat('#f2f0ea',.4),.004); soft(0,-.86,.07,1.02,.13,.13,p,.45)
    S_=mat('#1a1b1d',.55,bump=.1); soft(0,-.20,.10,.40,.42,.14,S_,.35); soft(0,-.40,.14,.42,.13,.46,S_,.4,tilt=(-16,0)); [soft(s*.20,-.24,.13,.07,.36,.24,S_,.5) for s in(-1,1)]
    tube([[0,.42,.2],[0,.20,.50]],.014,st); ring(0,.17,.52,.135,.015,b); [tube([[0,.17,.515],[.13*math.cos(a),.17+.13*math.sin(a),.52]],.009,al,8) for a in(1.57,3.5,5.9)]; cyl(0,.17,.51,.035,.02,mat('#d0a020',.3))
    box(.27,-.42,.10,.17,.24,.20,mat('#8f9498',.4,.8),.02); [box(.27,-.51+i*.03,.30,.15,.012,.05,mat('#a8acb0',.35,.9),.002) for i in range(7)]; tube([[.35,-.45,.22],[.42,-.62,.22],[.40,-.80,.22]],.028,chrome(),14); soft(-.24,-.44,.10,.13,.20,.18,mat('#e8e4d8',.35),.6)
    for s in(-1,1): box(s*.13,.60,.10,.05,.10,.02,al,.005)
@V_('v63','Ice cream truck','Plays a melody',3.7,6.6,'trucks')
def f():
    L=5.8; cr=mat('#f4efe2',.3,0,.8); pk=mat('#ef9fb6',.3,0,.8); mt=mat('#9fdcc8',.3,0,.8)
    car(**{**CAB,**dict(L=2.3,W=1.98,H=2.05,color='#f4efe2',cowl=.95,wt=1.5,rt=2.2,rb=2.28,prof=[(0,.85),(.14,1.05),(.95,1.2),(2.3,1.25)],bow=(.14,0),cr=(.22,.05),doors=(1.1,2.1),hoodcut=(.2,.85,.8),lights=OH,bump=('chrome','body'),wheels=(.95,),oy=1.75,stripes=('#ef9fb6',.55,.80))})
    box(0,-.98,.6,2.1,3.75,2.0,cr,.10,seg=5); dual(-1.75,2.1,r=.38,w=.2); T=2.6
    for s in(-1,1): box(s*.90,-.98,T-.002,.10,3.55,.012,pk,.004); box(s*.74,-.98,T-.002,.07,3.45,.012,mt,.004)
    # striped awning over the window on the right side
    for i in range(9): slope_=[[1.04,-1.95+i*.25,2.45],[1.62,-1.95+i*.25,2.18],[1.62,-1.70+i*.25,2.18],[1.04,-1.70+i*.25,2.45]]; mk(slope_,[[0,1,2,3]],pk if i%2==0 else cr); soft(1.62,-1.825+i*.25,2.12,.10,.25,.08,pk if i%2==0 else cr,.9)
    # big cone lying on the roof
    wf=mat('#c98a3e',.7,bump=.5,bscale=26); y0=-2.35; t=np.linspace(0,1,12); tube(np.stack([0*t,y0+1.35*t,T+.08+.30*t],-1),.05+.31*t,wf,40)
    for a in range(9): q=np.linspace(0,1,24); [tube(np.stack([(.055+.312*q)*np.cos(a*.698+s*q*1.9),y0+1.35*q,T+.08+.30*q+(.055+.312*q)*np.sin(a*.698+s*q*1.9)],-1),.009,mat('#a4662a',.7),6) for s in(-1,1)]
    y=y0+1.42; soft(0,y+.10,T+.02,.86,.62,.72,mat('#f6e9c8',.55,noise=.05,bump=.25,bscale=9),.95,nz=.03); soft(-.02,y+.52,T+.06,.74,.60,.64,mat('#e98aa6',.55,noise=.05,bump=.25,bscale=9),.95,nz=.03); soft(.02,y+.90,T+.08,.60,.52,.52,mat('#6a3f28',.5,noise=.05,bump=.25,bscale=9),.95,nz=.03); soft(.02,y+1.18,T+.24,.20,.20,.20,mat('#c0121c',.12,0,1),1); tube([[.02,y+1.24,T+.40],[.10,y+1.36,T+.46]],.010,mat('#4a6a24',.6),6)
    r=lib.R
    for i in range(46): 
        a=r.uniform(-1,1);b_=r.uniform(-1,1)
        if a*a+b_*b_<.8: o=box(-.02+a*.32,y+.52+b_*.24,T+.40+.30*math.sqrt(1-a*a-b_*b_)-.012,.05,.013,.013,mat(('#e8c21a','#2f86d8','#3aa655','#f4f2ea')[i%4],.4),.005,rot=r.uniform(0,180))
    box(0,.72,T,.5,.32,.09,mat('#d8d8d4',.4),.03); [soft(s*.55,.72,T,.16,.26,.16,mat('#c8ccd0',.25,.9),.8) for s in(-1,1)]
    for s in(-1,1): box(s*.95,-2.86,1.5,.10,.05,.25,lamp('#a00a0c',.2),.01)
# ---------------------------------------------------------------- toys and surprises
@P_('p107','Rubber duck','',.5,.5,'water')
def f():
    y=mat('#f2c40f',.22,0,.7); merge([soft(0,-.035,0,.215,.245,.13,None,.95),soft(0,.075,.10,.135,.135,.13,None,1),tube([[0,-.13,.075],[0,-.175,.125]],[.045,.008],None,12),soft(0,.04,.06,.13,.14,.10,None,1)],y,.0045,7)
    for s in(-1,1): soft(s*.092,-.045,.055,.045,.145,.07,y,.8,rot=s*8); soft(s*.040,.120,.168,.020,.016,.020,black(.05),1); soft(s*.041,.126,.178,.006,.006,.006,mat('#ffffff',.1),1)
    o=mat('#e5711a',.25,0,.6); soft(0,.150,.140,.070,.060,.018,o,.9); soft(0,.146,.130,.060,.046,.016,o,.9)
@P_('p108','Wooden stunt ramp','Goes up toward the top',3.8,4.9,'dirt')
def f():
    r=np.random.default_rng(3); n=23; W=3.2;L=4.2;h=1.15; w=[tex('plywood',1.6,off=(i*.41,i*.37),bright=b_,rot=90 if PLY else 0) for i,b_ in enumerate((.95,1.05,.85,1.0))]; zz=lambda t:h*t**1.35
    for i in range(n):
        t=(i+.5)/n; o=box(r.normal()*.012,-L/2+t*L,zz(t)+.02,W+r.normal()*.03,L/n-.014,.045,w[i%4],.006); o.rotation_euler[0]=math.atan(h*1.35*t**.35/L); [cyl(s*1.25+r.normal()*.01,-L/2+t*L+q*.045,zz(t)+.062+q*.013,.010,.006,mat('#4a4642',.4,.7),10) for s in(-1,0,1) for q in(-1,1)]
    for s in(-1,0,1):
        for t in(.35,.65,.96): box(s*1.45,-L/2+t*L,0,.10,.10,zz(t),wood(.5),.006)
    y=mat('#e8b81a',.65,noise=.25,nscale=9); q=lambda x,t,d=.075:[x,-L/2+t*L,zz(t)+d]
    for t0 in(.16,.42,.68):
        for s in(-1,1): 
            u=np.linspace(0,1,9); V=[q(s*.75*(1-k),t0+.14*k) for k in u]+[q(s*.75*(1-k),t0+.14*k+.07) for k in u]; mk(V,[[k,k+1,10+k,9+k] for k in range(8)],y)
    for s in(-1,1): u=np.linspace(0,1,30); tube([q(s*1.60,k,.07) for k in u],.035,mat('#c8321e',.5,noise=.2),10)
@P_('p109','Hot-air balloon','',14.5,14.5,'lawn')
def f():
    R_=6.5; n=24; cs=['#d8201f','#f0a81a','#f3efe4','#1f6fc4','#f3efe4','#f0a81a']; pr=[(.0,17.0),(.9,16.95),(2.2,16.6),(3.6,15.8),(4.9,14.6),(5.9,13.0),(6.42,11.2),(6.5,10.0),(6.3,8.6),(5.3,6.4),(3.6,4.2),(2.2,2.9)]
    p=np.array(pr); s=np.linspace(0,1,60); from scipy.interpolate import PchipInterpolator; c=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; c/=c[-1]; rr_=PchipInterpolator(c,p[:,0])(s); zz=PchipInterpolator(c,p[:,1])(s); k=13
    for g in range(n):
        a0=g*2*np.pi/n; v=np.linspace(0,1,k); bul=1+.030*np.sin(np.pi*v); ang=a0+v*2*np.pi/n; V=np.stack([np.outer(rr_,np.cos(ang)*bul),np.outer(rr_,np.sin(ang)*bul),np.repeat(zz[:,None],k,1)],-1).reshape(-1,3); i=np.arange(60*k).reshape(60,k); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); mk(V,F,mat(cs[g%6],.55,noise=.04,nscale=1,sheen=.3,bump=.12,bscale=2.5),smooth=True)
        tube(np.stack([rr_*np.cos(a0),rr_*np.sin(a0),zz+.0],-1)[2:],.022,mat('#2a2622',.6),6)
    for r in(1.35,3.4,5.4): z=float(np.interp(r,rr_[:30],zz[:30])); ring(0,0,z+.03,r,.018,mat('#2a2622',.6),96)
    cyl(0,0,16.96,1.02,.06,mat('#d8201f',.55),64); ring(0,0,17.03,.16,.03,steel()); [tube([[.16*math.cos(a),.16*math.sin(a),17.04],[1.05*math.cos(a),1.05*math.sin(a),17.0]],.012,mat('#2a2622',.6),6) for a in np.arange(12)*np.pi/6]
def coins(cx,cy,z,w,d,n,seed=2):
    r=np.random.default_rng(seed); g=mat('#e2ac2c',.2,1,.3)
    for i in range(n):
        a,b=r.uniform(-1,1,2); hh=.10*(1-.6*(a*a+b*b)/2); o=cyl(cx+a*w/2,cy+b*d/2,z+hh*r.uniform(.5,1),.022,.005,g,20,.001); o.rotation_euler=(r.normal()*.5,r.normal()*.5,0)
def chest(opened):
    w=tex('Planks012',.6,rot=90,bright=1.25); br=mat('#c89a3a',.28,1); dk=wal(.6)
    if not opened:
        box(0,0,0,.86,.54,.32,w,.012); a=np.linspace(0,np.pi,25); 
        V=[[x,.275*math.cos(q),.32+.20*math.sin(q)] for x in(-.435,.435) for q in a]; mk(V,[[i,i+1,26+i,25+i] for i in range(24)]+[list(range(25)),list(range(25,50))[::-1]],w)
        for x in(-.40,-.14,.14,.40): tube([[x,.285*math.cos(q),.32+.21*math.sin(q)] for q in a],.016,br,8); [soft(x,.27*math.cos(q),.32+.215*math.sin(q),.022,.022,.018,br,1) for q in(.6,1.1,1.57,2.0,2.5)]
        box(0,-.285,.24,.12,.03,.14,br,.012); cyl(0,-.30,.30,.014,.02,black())
    else:
        for s in(-1,1): box(s*.42,0,0,.03,.54,.34,w,.006); box(0,s*.255,0,.86,.03,.34,w,.006)
        box(0,0,0,.84,.5,.185,mat('#8a5e14',.4,1),.0); coins(0,0,.19,.76,.44,620); [tube([[s*.435,-.27,.345],[s*.435,.27,.345]],.012,br,8) for s in(-1,1)]; [tube([[-.435,s*.27,.345],[.435,s*.27,.345]],.012,br,8) for s in(-1,1)]
        r=np.random.default_rng(5)
        for i,c in enumerate(('#c0121c','#1a8a4a','#1f4fc0','#c0121c','#8a2ac0','#1a8a4a')): lathe([(0,.034),(.016,.034),(.028,.022),(0,-.01)],r.uniform(-.32,.32),r.uniform(-.17,.17),.30,mat(c,.05,0,1),8,smooth=False)
        a=np.linspace(0,np.pi,25); V=[[x,.30+.20*math.sin(q),.36+.275-.275*math.cos(q)] for x in(-.435,.435) for q in a]; mk(V,[[i,i+1,26+i,25+i] for i in range(24)],w)
        for x in(-.40,-.14,.14,.40): tube([[x,.30+.21*math.sin(q),.36+.275-.285*math.cos(q)] for q in a],.016,br,8)
        for s in(-1,1): mk([[s*.42,.30+.20*math.sin(q),.36+.275-.275*math.cos(q)] for q in a],[list(range(25))],w)
        mk([[-.435,.295,.36],[.435,.295,.36],[.435,.295,.91],[-.435,.295,.91]],[[0,1,2,3]],dk)
        t=np.linspace(0,1,40); [soft(-.30+.42*k+.0,-.16+.05*math.sin(k*7),.315,.022,.022,.02,mat('#ece6d8',.15,0,1),1) for k in t]
P_('p110','Treasure chest','Closed',1.3,1.0,'sand')(lambda:chest(False))
P_('p111','Open treasure chest','Gold and gems',1.3,1.3,'sand')(lambda:chest(True))
@P_('p112','Skateboard','',.6,1.0,'pave')
def f():
    a=np.linspace(0,2*np.pi,120); P=np.c_[.105*np.sign(np.cos(a))*np.abs(np.cos(a))**.55,.40*np.sign(np.sin(a))*np.abs(np.sin(a))**.75*1]; prism(P,.10,.112,mat('#c08a4a',.5),.003); prism(P*[.985,.996],.1121,.1135,mat('#1a1b1c',.95,noise=.25,nscale=300),0)
    for y in(.245,-.245):
        [cyl(sx*.026,y+sy*.030,.1135,.006,.0015,steel(),14) for sx in(-1,1) for sy in(-1,1)]; tube([[-.10,y,.03],[.10,y,.03]],.008,steel()); [tube([[s*.095,y,.028],[s*.128,y,.028]],.027,mat('#2fb0c8',.4),28) for s in(-1,1)]
    b=mat('#e2521a',.8); mk([[-.10,.05,.1138],[.10,.09,.1138],[.10,.05,.1138],[-.10,.01,.1138]],[[0,1,2,3]],b); mk([[-.10,-.02,.1138],[.10,.02,.1138],[.10,-.0,.1138],[-.10,-.04,.1138]],[[0,1,2,3]],mat('#f0c020',.8))
@P_('p113','Red frisbee','',.4,.4,'lawn')
def f(): m=mat('#d4161c',.3,0,.4); lathe([(0,.030),(.055,.030),(.057,.0285),(.060,.030),(.075,.0295),(.077,.028),(.080,.0292),(.095,.028),(.097,.0265),(.100,.0275),(.118,.024),(.130,.014),(.134,.004),(.130,.0)],0,0,0,m,96); cyl(0,0,.0302,.034,.0006,mat('#f2f0ea',.4),48,.0001); cyl(0,0,.0305,.022,.0006,mat('#d4161c',.3,0,.4),48,.0001); ring(0,0,.0290,.085,.0016,mat('#f2f0ea',.4),96)
@P_('p114','Bucket drums','Four upside-down buckets',1.7,1.3,'pave')
def f():
    for x,y,r,h,c in((-.50,.10,.17,.38,'#e8e6de'),(-.17,-.07,.155,.36,'#e0641a'),(.20,-.07,.155,.36,'#1f62b0'),(.53,.12,.18,.40,'#e8e6de')):
        m=mat(c,.4,0,.2,noise=.06,nscale=9); lathe([(r*1.16,0),(r*1.18,.02),(r*1.15,.05),(r*1.09,.055),(r*1.02,h-.02),(r*.985,h-.003),(r*.95,h),(r*.93,h-.008),(0,h-.008)],x,y,0,m,64); ring(x,y,h-.008,r*.62,.0025,m); spot(x+.02,y-.02,r*.6,'#3a3630',.22,.6,z=h-.007,ns=5,sharp=.5); a=np.linspace(.3,2.8,24); tube([[x+r*1.22*math.cos(q),y+r*1.22*math.sin(q),.10+.05*math.sin(q*3)] for q in a],.003,steel(),6)
    s=mat('#d8b07a',.6); [tube([[x0,y0,z0],[x1,y1,z1]],[.0085,.006],s,10) or soft(x1,y1,z1-.009,.019,.024,.019,s,1) for x0,y0,z0,x1,y1,z1 in((-.38,-.42,.40,-.20,-.02,.37),(.42,-.40,.40,.22,-.0,.37))]
    soft(.02,-.44,.0,.34,.34,.30,mat('#3a3d42',.7),.3)
@P_('p115','Friendly UFO','A small surprise',10,10,'lawn')
def f():
    m=mat('#b9c2c8',.16,.95,.5); d=mat('#7d878e',.22,.95,.4); z=2.0
    lathe([(0,1.05),(1.6,1.02),(1.75,.95),(2.6,.86),(3.4,.66),(4.1,.40),(4.42,.18),(4.5,.02),(4.42,-.14),(3.6,-.45),(0,-.7)],0,0,z,m,144)
    for r,h in((2.6,.865),(3.42,.66),(4.1,.405)): ring(0,0,z+h,r,.022,d,144)
    for i in range(24): a=i*np.pi/12+.13; tube([[1.8*math.cos(a),1.8*math.sin(a),z+.955],[3.38*math.cos(a),3.38*math.sin(a),z+.672]],.010,d,6)
    cs=['#ff4a3c','#ffc21f','#46d86a','#35b8ff','#c66bff']
    for i in range(20): a=i*np.pi/10; x,y=3.78*math.cos(a),3.78*math.sin(a); cyl(x,y,z+.50,.24,.07,d,36); soft(x,y,z+.50,.36,.36,.24,mat(cs[i%5],.12,0,1,.55),1)
    ring(0,0,z+1.03,1.62,.09,mat('#5a646b',.25,.9),96); cyl(0,0,z+1.0,1.56,.03,mat('#5a7684',.5),64)
    g=mat('#7fd05a',.45,sss=.2); soft(0,.10,z+1.05,1.25,1.05,.75,g,.95); soft(0,-.62,z+1.0,.55,.42,.35,g,.9)
    for s in(-1,1): soft(s*.27,.42,z+1.42,.34,.38,.30,mat('#f6f6f0',.1,0,1),1); soft(s*.27,.50,z+1.60,.17,.18,.13,black(.05),1); soft(s*.24,.53,z+1.715,.04,.04,.03,mat('#ffffff',.1,0,0,.5),1); tube([[s*.30,-.05,z+1.72],[s*.42,-.22,z+1.98]],.03,g,8); soft(s*.42,-.22,z+1.95,.14,.14,.14,mat('#ffd23a',.2,0,1,.4),1)
    a=np.linspace(-.9,.9,20); tube(np.stack([.22*np.sin(a),.70-.05*np.cos(a)*1.0+.0*a,z+1.50-.0*a],-1),.018,mat('#1f4a1a',.5),8)
    o=lathe([(1.55*math.cos(q),1.45*math.sin(q)*.98) for q in np.linspace(0,np.pi/2,24)],0,0,z+1.04,glass('#d8f6fa',.05),96)
