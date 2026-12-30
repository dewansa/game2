from veh import *
from veh import _Y
from cars import ERA
Y0=None
def bigreg(id,t,sub,L,W,gnd='asphalt',**k):
    def deco(fn):
        def g(): ERA[0]=_Y.get(id,2000); fn()
        return R_(g)
    R_=reg(id,t,k.pop('cat','trucks'),W+k.pop('mw',2.2),L+k.pop('mh',1.4),gnd,land=k.pop('land',L/W>3.3),sub=sub,cx=.25,cy=-.15,**k)
    return deco
def dual(y,W,m=None,r=.5,w=.27,axles=1):
    for sx in(-1,1):
        for k in(0,1):
            x=sx*(W/2-w*.55-k*(w+.05)); tube([[x-w/2,y,r],[x-w/2+.04,y,r],[x+w/2-.04,y,r],[x+w/2,y,r]],[r*.93,r,r,r*.93],rubber(),36); 
        n=12
def frame(y0,y1,z=.85,w=.86):
    m=mat('#1a1a1b',.6,.2)
    for sx in(-1,1): box(sx*w/2,(y0+y1)/2,z,.09,y1-y0,.25,m,.01)
    for i in range(int((y1-y0)/.8)+1): box(0,y0+i*.8+.1,z+.02,w,.1,.16,m,.01)
def wfl(y,W,z=1.04): 
    for sx in(-1,1): box(sx*(W/2-.32),y,z,.62,1.15,.02,black(.7),.01)
CAB=dict(gb=.95,gr=.86,shoulder=.10,crown=.03,trunkcut=None,rearglass=False,sideglass=False,mirrors='black',rows=1,seatrows=[],interior=True)
from math import tan
def solar(x,y,z,nx,ny,tilt=0,w=1.0,d=1.65,rot=0): box(x,y,z,w,d,.04,mat('#b8bcc0',.35,.9),.004); box(x,y,z+.035,w-.05,d-.05,.01,mat('#0a1228',.09,.1,1),0); [box(x+(k-2.5)*w/6.3,y,z+.046,.006,d-.06,.001,mat('#7d8696',.4),0) for k in range(6)]
def boxbody(y,L,W,z,H,col='#eceae4',rb=8,m=None,seams=True,edge='#b8babd'):
    m=m or mat(col,.45,noise=.10,nscale=1.2); box(0,y,z,W,L,H-z,m,.03); e=mat(edge,.35,.9)
    for sx in(-1,1): box(sx*(W/2-.03),y,H-.02,.07,L+.02,.05,e,.012)
    for sy in(-1,1): box(0,y+sy*(L/2-.03),H-.02,W+.02,.07,.05,e,.012)
    if seams:
        for i in range(1,rb): box(0,y-L/2+i*L/rb,H-.012,W-.14,.035,.018,m,.006)
def cabover(id): pass
def truck(id,t,L,col,W,Hbox,cabk,rust=0,logo=None,bc='#eceae4'):
    @bigreg(id,t,'Business',L,W,mw=1.7,mh=1)
    def f():
        k={**CAB,**dict(L=2.7,W=min(W*.88,2.06),H=2.25,color=col,cowl=1.2,wt=1.8,rt=2.5,rb=2.62,prof=[(0,.85),(.14,1.1),(1.2,1.35),(2.7,1.38)],bow=(.12,.0),cr=(.22,.06),doors=(1.35,2.45),hoodcut=(.22,1.1,.82),lights=MH,wheels=(.95,),oy=(L-2.7)/2,wr=.42)}; k.update(cabk); car(**k)
        frame(-L/2+.1,L/2-2.6); boxbody(-(2.75)/2-.03,L-2.8,W,1.05,Hbox,bc,m=smat(bc,'#7d5a40' if rust else '#a39f94',.75 if rust else .5,.9)); dual(-L/2+1.5,W-.06)
        box(0,L/2-2.55,2.2,W*.7,.35,.3,mat(col,.3,0,1),.08) 
        box(0,-L/2+.02,.55,W,.16,.14,steel(),.02)
        for sx in(-1,1): box(sx*(W/2-.12),-L/2-.0,.9,.16,.06,.2,lamp('#a00a0c',.1),.01)
truck('v42','90s box truck',6.9,'#e9e6dc',2.3,3.05,dict(lights=OH,bump=('chrome','body'),bow=(.05,0),cr=(.12,.05),mirrors='chrome'),rust=1,bc='#dcd8cc')
truck('v43','10s box truck',7.6,'#f2f2f0',2.4,3.3,dict(lights=SH,bump=('black','body')),bc='#f3f3f1')
# ---- RVs
@bigreg('v44','20s A-class RV','Can be lived in',10.6,2.55,land=True)
def f():
    car(**{**CAB,**dict(L=10.6,W=2.55,H=3.5,color='#e9e5da',cowl=.12,wt=.75,rt=10.5,rb=10.58,gb=.99,gr=.95,prof=[(0,1.2),(.1,1.4),(10.6,1.4)],bow=(.28,.02),cr=(.3,.1),hoodcut=None,doors=(),bump=('body','body'),wheels=(1.6,7.6),stripes=None,g=.012,wscurve=.22,wr=.48,vents=[])})
    w=mat('#d8d5cc',.55)
    for sx,c in((-1,'#4d3a30'),(1,'#4d3a30')): box(sx*1.08,0,3.47,.06,9.8,.03,mat('#a89f8d',.4),.01)
    for y in(2.6,-2.4): box(0,y,3.47,.75,1.05,.26,mat('#efeee9',.4),.1); [box(-.2+i*.08,y-.1,3.725,.03,.6,.01,black(),0) for i in range(6)]
    for y in(4.0,.3,-4.2): box(.35,y,3.47,.42,.42,.1,mat('#cfd3d4',.25,0,.5),.04)
    for x in(-.55,.0): 
        for y in(1.2,): box(x-.1,y-.0,3.5,.5,1.05,.03,mat('#0c1530',.12,.2,1),.005)
    lathe([(0,.28),(.2,.24),(.3,.12),(.32,0)],-.55,-.7,3.47,mat('#f4f4f2',.35)); box(-1.24,-.6,3.2,.16,5.2,.16,mat('#3c3f46',.5),.06)
    tube([[.95,-4.9,3.5],[.95,-3.2,3.5]],.02,steel()); text('NORTHSTAR',.30,.0,4.72,3.505,mat('#5c6068',.3,.7),.004)
@bigreg('v45','90s C-class RV','Can be lived in',7.6,2.35,mw=2,mh=1)
def f():
    car(**{**CAB,**dict(L=2.4,W=2.0,H=2.0,color='#e6e1d2',cowl=1.05,wt=1.6,rt=2.3,rb=2.38,prof=[(0,.85),(.14,1.05),(1.05,1.22),(2.4,1.25)],bow=(.08,0),cr=(.16,.05),doors=(1.2,2.2),hoodcut=(.2,.95,.8),lights=OH,bump=('chrome','body'),wheels=(1.0,),oy=2.6,mirrors='chrome')})
    m=smat('#d8d1bd','#8f836a',.6,.8); box(0,-.75,.6,2.35,6.0,2.5,m,.06); 
    prism([[-1.1,2.2],[-1.0,2.62],[-.7,2.78],[.7,2.78],[1.0,2.62],[1.1,2.2]],2.0,3.0,m,.12)
    for sx in(-1,1): box(sx*1.1,-.75,3.09,.05,5.9,.03,steel(),.01); box(sx*1.1,-.75,2.6,.16,5.5,.05,mat('#7a5434',.5),.02)
    box(0,-.3,3.1,.72,1.0,.28,mat('#e9e7df',.5),.1); [box(-.24+i*.08,-.4,3.375,.03,.55,.01,black(),0) for i in range(7)]
    for y in(1.3,-2.6): box(.3,y,3.1,.42,.42,.1,mat('#c9cccb',.3,0,.5),.04)
    cyl(-.6,-2.2,3.1,.06,.2,black()); lathe([(0,.05),(.35,.09),(.37,.1),(.35,.05),(0,0)],-.5,1.5,3.25,mat('#d8d8d6',.4)); dual(-2.0,2.3,r=.4,w=.22)
    for i in range(7): box(.92,-3.72+.0,1.0+i*.3,.4,.05,.03,steel(),.005)
    text('PINNACLE',.27,0,2.0,3.03,mat('#7a5434',.5),.02)
    for x in(.75,1.07): tube([[x,-3.78,.8],[x,-3.78,3.15],[x,-3.4,3.2]],.018,steel())
# ---- semis
def semi(id,t,sub,L,col,cab,after):
    @bigreg(id,t,sub,L,2.5,mw=1.9,mh=1.1)
    def f():
        k={**CAB,**dict(W=2.4,H=2.7,color=col,doors=(),wheels=(1.2,),wr=.52,g=.008)}; k.update(cab); k['oy']=(L-k['L'])/2; car(**k)
        frame(-L/2,L/2-k['L']+.3); 
        for y in(-L/2+.75,-L/2+2.05): dual(y,2.45,r=.52); wfl(y,2.45,1.06) if after!='old' else [box(sx*.92,y,1.0,.62,.5,.02,black(.7),.01) for sx in(-1,1)]
        yy=-L/2+1.5; lathe([(0,.09),(.46,.09),(.48,.06),(.48,0)],0,yy,1.12,mat('#2a2826',.5,.7)); prism([[-.09,yy-.55],[.09,yy-.55],[.03,yy],[-.03,yy]],1.215,1.222,black(.9))
        yt=L/2-k['L']+(1.0 if after!='day' else .55)
        for sx in(-1,1): tube([[sx*1.0,yt-.95,.72],[sx*1.0,yt-.93,.72],[sx*1.0,yt+.6,.72],[sx*1.0,yt+.62,.72]],[.02,.30,.30,.02],chrome() if after!='full' else steel(),32)
        yb=L/2-k['L']
        box(0,yb-.42,1.1,1.5,.55,.03,tex('metal_plate',.4,metal=.6,rough=.42,bright=2.6,sat=.1),.005)
        for i,c in enumerate(('#b01010','#1040a0','#151515')): 
            a=np.linspace(0,1,40); tube(np.stack([-.25+i*.25+.05*np.sin(a*50),yb-.1-a*1.2,1.5-.5*np.sin(a*3.1)+.05*np.cos(a*50)],-1),.014,mat(c,.5),6)
        if after in('old','day'):
            for sx in(-1,1): 
                x,y=sx*(1.02),yb-.12; tube([[x,y,1.0],[x,y,3.6]],.085,chrome(),20); tube([[x,y,3.59],[x,y,3.605]],.07,black(.9),20)
        if after=='old':
            for sx in(-1,1): tube([[sx*.72,L/2-1.2,2.0],[sx*.72,L/2-1.7,2.0]],[.13,.13],chrome(),20)
            for x in(-.7,-.35,0,.35,.7): soft(x,L/2-k['wt']-.12,2.68,.12,.1,.07,lamp('#ff9a20',.4),.8)
            for sx in(-1,1): tube([[sx*.3,L/2-k['wt']-.3,2.78],[sx*.3,L/2-k['wt']-.95,2.78]],[.07,.025],chrome(),16)
semi('v46','80s vintage semi truck','',7.4,'#7d1218',dict(L=4.6,cowl=2.25,wt=2.55,rt=4.45,rb=4.55,wpts=[(0,.62),(.4,.64),(2.0,.72),(2.3,.92),(4.6,.92)],flare=0,prof=[(0,.9),(.15,1.5),(.6,1.72),(2.25,1.85),(4.6,1.85)],bow=(.02,.0),cr=(.1,.05),bump=('chrome','body'),bumpd=(.28,.1),stripes=('#e8dcc0',.36,.44),hoodcut=(.3,2.15,.98),wscurve=.06,mirrors='chrome'),'old')
semi('v47','2000s day cab semi truck','Business',6.2,'#e8e8e6',dict(L=3.6,cowl=1.75,wt=2.25,rt=3.45,rb=3.55,wpts=[(0,.88),(1.2,.92),(1.6,.90),(2.0,.92),(3.6,.92)],prof=[(0,.9),(.15,1.35),(1.75,1.85),(3.6,1.85)],bow=(.3,.0),cr=(.35,.05),bump=('black','body'),bumpd=(.26,.1),lights=MH,hoodcut=(.3,1.62,.7),wscurve=.14),'day')
semi('v48','20s full cab semi truck','Business',8.0,'#1b3f7a',dict(L=5.5,H=3.7,cowl=1.6,wt=2.7,rt=5.35,rb=5.48,wpts=[(0,.86),(1.2,1.0),(5.5,1.0)],prof=[(0,.8),(.15,1.3),(1.6,1.9),(5.5,2.0)],bow=(.42,.0),cr=(.45,.06),lights=SH,bump=('black','body'),bumpd=(.24,.1),hoodcut=(.45,1.48,.72),wscurve=.26,gb=.97,gr=.80,metal=.4,vents=[]),'full')
# ---- semi trailers
def tr_base(L,W=2.5):
    frame(-L/2+.3,L/2-.5); 
    for y in(-L/2+1.1,-L/2+2.4): dual(y,W,r=.5)
    box(0,-L/2+.03,.55,W-.1,.12,.12,mat('#8a1010',.5),.01)
def trailer(id,t,L,gnd='concrete'): return bigreg(id,t,'Business',L,2.55,gnd,mw=2.0,mh=1.2,cat='trucks',land=True)
@trailer('v49','Liquid trailer',12.2)
def f():
    tr_base(12.2); m=mat('#c9cdd1',.16,1,bump=.02,bscale=3)
    a=np.linspace(0,1,40); y=5.95*np.sin(np.linspace(-np.pi/2,np.pi/2,60)); r=1.18*np.sqrt(np.clip(1-(np.clip(np.abs(y)-5.35,0,1)/.6)**2,0,1))+.01; tube(np.stack([0*y,y,0*y+2.1],-1),r,m,72)
    for i in range(7): ring_y=-4.8+i*1.6; tube([[1.2*math.cos(q),ring_y,2.1+1.2*math.sin(q)] for q in np.linspace(0,2*np.pi,49)[:-1]],.022,steel(),8,True)
    box(0,0,3.29,.52,9.4,.03,tex('metal_plate',.4,metal=.6,rough=.42,bright=2.6,sat=.1),.005)
    for sx in(-1,1): tube([[sx*.3,-4.7,3.42],[sx*.3,4.7,3.42]],.02,steel())
    for y in(-3.2,0,3.2): cyl(0,y,3.3,.27,.12,steel()); cyl(0,y,3.42,.23,.03,chrome()); box(.26,y,3.4,.12,.06,.05,black(),.01)
    for sx in(-1,1): box(sx*1.05,-5.4,1.0,.35,.9,.02,black(.6),.01)
@trailer('v50','Grain trailer',12.2)
def f():
    tr_base(12.2); w=mat('#d5d8da',.35,.7); L=12.0;W=2.5
    for sx in(-1,1): box(sx*(W/2-.05),0,1.2,.1,L,1.9,w,.02)
    for sy in(-1,1): box(0,sy*(L/2-.05),1.2,W,.1,1.9,w,.02)
    from scipy.ndimage import gaussian_filter
    gr=mat('#c89a45',.85,noise=.35,nscale=60,bump=.8,bscale=90); grid(-1.15,1.15,-5.9,5.9,80,300,lambda X,Y:2.72+.24*np.cos(X*1.3)*(.75+.25*np.cos(Y*2.1))+.05*fbm(X,Y,2,3),gr)
    for i in range(6): 
        y=-5+i*2; a=np.linspace(-1.2,1.2,15); tube(np.stack([a,0*a+y,3.12+.22*(1-(a/1.2)**2)],-1),.03,steel())
    t=mat('#1f3f73',.7,bump=.25,bscale=9); a=np.linspace(-5.9,5.9,60); tube(np.stack([0*a+1.18,a,0*a+3.2],-1),.11+.012*np.sin(a*9),t,14)
    for y in(-4,-1.5,1,3.5): box(1.18,y,3.1,.27,.05,.23,black(),.01)
@trailer('v51','Container trailer',12.4)
def f():
    tr_base(12.4); container(0,0,1.15,12.19,'#a8431f')
def container(x,y,z,L,col,rot=0,W=2.44,H=2.6,wear=.35):
    m=smat(col,'#5a3524',.85,1.1,.55,lo=.56,hi=.66); n=int(L/.0135)
    def fn(X,Y): return z+H-.03+.018*np.clip(np.sin(Y*2*np.pi/.27)*2.2,-1,1)
    p=[]
    o=grid(-W/2+.08,W/2-.08,-L/2+.1,L/2-.1,3,min(n,1400),fn,m,smooth=False); p.append(o)
    b=box(0,0,z,W,L,H-.06,m,.02); p.append(b)
    for sx in(-1,1): p.append(box(sx*(W/2-.05),0,z+H-.1,.1,L,.1,m,.01))
    for sy in(-1,1): p.append(box(0,sy*(L/2-.06),z+H-.1,W,.12,.1,m,.01))
    for sx in(-1,1):
        for sy in(-1,1): p.append(box(sx*(W/2-.09),sy*(L/2-.09),z+H-.09,.18,.18,.115,mat('#54463c',.6,.3),.01)); p.append(box(sx*(W/2-.09),sy*(L/2-.09),z+H+.02,.06,.1,.01,black(),.0))
    rs=mat('#6b3a22',.95,noise=.4,nscale=20)
    for i in range(int(L*1.2)): p.append(soft(R.uniform(-W/2+.2,W/2-.2),R.uniform(-L/2+.3,L/2-.3),z+H-.028,R.uniform(.05,.35),R.uniform(.03,.16),.035,rs,.9,nz=.1,n=14)) if 0 else None
    for o in [q for q in p if q]:
        if rot or x or y:
            l=rotz([o.location.x,o.location.y],rot); o.location.x=l[0]+x; o.location.y=l[1]+y; o.rotation_euler[2]+=math.radians(rot)
    return p
@trailer('v52','Box trailer',13.6)
def f(): tr_base(13.6); boxbody(0,13.6,2.55,1.15,4.0,'#ececea',22,m=smat('#e2e2df','#8d8a82',.6,.7))
@bigreg('v53','Pickup trailer for cars and boats','Towed by pickups, SUVs and vans',6.2,2.4,'asphalt',mw=1.4,mh=1)
def f():
    m=mat('#1a1a1c',.45,.3); d=tex('weathered_planks',1,rot=0)
    for sx in(-1,1): box(sx*.93,-.5,.5,.1,5.0,.1,m,.01); box(sx*.55,-.5,.55,.62,4.9,.05,d,.006); tube([[sx*.93,2.0,.55],[0,3.0,.55]],.05,m)
    for y in(-2.9,-1.5,0,1.2,1.95): box(0,y,.5,1.9,.09,.08,m,.01)
    box(0,2.95,.5,.1,.5,.1,m,.01); cyl(0,3.18,.5,.07,.12,steel()); cyl(.0,2.6,.45,.05,.5,steel())
    for y in(-.3,-1.2):
        for sx in(-1,1): tube([[sx*.99,y,.33],[sx*1.17,y,.33]],.32,rubber(),32); 
    for sx in(-1,1): box(sx*1.09,-.75,.68,.24,1.95,.03,m,.03); box(sx*1.0,-2.95,.55,.18,.08,.1,lamp('#a00a0c',.1),.01); box(sx*.55,-3.05,.52,.5,.55,.03,tex('metal_plate',.3,metal=.6,rough=.42,bright=2.6,sat=.1),.0)
    box(0,2.2,.6,.3,.25,.25,mat('#8b1a12',.4),.03); tube([[-.12,2.2,.8],[.12,2.2,.8]],.09,mat('#c8a030',.8))
@bigreg('v60','RV semi trailer','Can be bought and lived in, towed by a semi',14.2,2.55,'concrete',mw=3.4,mh=1.2,land=True)
def f():
    L=14.2; frame(-L/2+.3,L/2-.5); [dual(y,2.5,r=.5) for y in(-L/2+1.3,-L/2+2.55)]
    m=mat('#e6e4de',.32,0,.7,noise=.03,nscale=1); g=mat('#33363c',.25,.3,1); box(0,0,1.1,2.55,L,2.85,m,.16,seg=5)
    for sx in(-1,1): box(sx*1.17,0,3.93,.10,L-.5,.05,mat('#a8abb0',.35,.8),.015); box(sx*1.02,0,3.945,.07,L-.9,.012,g,.0)
    # slide-outs, the parts that make it a home when parked
    for sx,y,l in((-1,1.7,4.6),(1,-1.5,3.4),(-1,-4.6,2.6)): box(sx*1.62,y,1.25,.95,l,2.35,m,.05); box(sx*1.62,y,3.6,.97,l+.03,.035,mat('#d3d1ca',.5),.012); box(sx*2.08,y,3.61,.05,l,.05,g,.01)
    for y in(4.6,.2,-4.2): box(0,y,3.95,.78,1.1,.27,mat('#f0efea',.35),.11); [box(-.28+i*.08,y-.12,4.215,.03,.62,.01,black(),0) for i in range(8)]
    for y in(2.6,-2.2,-6.0): box(.42,y,3.95,.46,.46,.1,mat('#9fb2ba',.08,0,1),.04)
    for x in(-.5,.55): 
        for y in(-.95,): solar(x*1.0,y-.0,3.96,1,1,w=.82,d=1.2)
    box(0,6.0,3.95,1.3,.9,.03,mat('#0b0e12',.05,0,1),.01); lathe([(0,.3),(.22,.26),(.33,.13),(.35,0)],-.55,3.2,3.95,mat('#f4f4f2',.3)); cyl(.7,1.6,3.95,.06,.16,black())
    tube([[1.36,2.6,3.55],[1.36,6.6,3.55]],.09,mat('#4a4e55',.7),16); text('PINNACLE GRAND',.30,-.0,-3.15,3.955,g,.004); [box(.95,-L/2-.05,1.0+i*.3,.4,.05,.03,steel(),.005) for i in range(9)]
    for sx in(-1,1): box(sx*1.1,-L/2-.0,1.3,.12,.05,.5,lamp('#a00a0c',.2),.01)
# ---- buses
def bus(id,t,sub,L,col,**k):
    H=k.pop('H',3.0); deco=k.pop('deco')
    @bigreg(id,t,sub,L,2.55,'asphalt',mw=2.1,mh=1.2,land=True,cat='trucks')
    def f():
        d={**CAB,**dict(L=L,W=2.5,H=H,color=col,cowl=.15,wt=.62,rt=L-.12,rb=L-.03,gb=.99,gr=.94,prof=[(0,1.2),(.1,1.35),(L,1.35)],bow=(.14,.03),cr=(.22,.14),hoodcut=None,bump=('black','black'),bumpd=(.1,.08),wheels=(2.4,L-3),wr=.48,g=.012,wscurve=.1)}; d.update(k); car(**d); deco(L,H)
def d_school(L,H):
    m=paint('#e09a10',.4)
    for i in range(11): box(0,L/2-2.6-i*(L-3.0)/10.8,H-.02,2.2,.05,.025,m,.01)
    for sx in(-1,1): box(sx*.8,-.8,H-.012,.03,L-3.4,.02,m,.005)
    for y in(1.6,-2.8): box(0,y,H-.01,.62,.62,.09,mat('#e8e6e0',.5),.04)
    for y,c in((L/2-2.2,1),(-L/2+.32,1)):
        for x,cc in((-.75,'#ff8a10'),(-.45,'#c00808'),(.45,'#c00808'),(.75,'#ff8a10')): cyl(x,y,H-.03,.09,.08,lamp(cc,.25))
    soft(0,-L/2+1.1,H-.02,.16,.16,.16,lamp('#ffffff',.3),.9); text('24',.9,0,-.7,H+.012,mat('#141414',.6),.002,rot=0)
bus('v54','90s school bus','Business',10.6,'#e09a10',H=2.95,cowl=1.45,wt=1.9,wpts=[(0,.80),(1.3,.84),(1.7,1),(10.6,1)],prof=[(0,.9),(.12,1.25),(1.45,1.5),(1.7,1.5),(10.6,1.5)],hoodcut=(.25,1.35,.9),lights=OH,wheels=(1.1,7.9),bow=(.06,.03),mirrors='black',deco=d_school,gr=.92,stripes=('#141414',1.19,1.215))
def d_city(L,H):
    w=mat('#e6e7e8',.45)
    box(0,-3.4,H-.03,1.9,3.0,.3,w,.12)
    for y in(-4.3,-3.4,-2.5):
        for x in(-.45,.45): cyl(x,y,H+.27,.3,.03,black(.6)); [box(x,y,H+.3,.58,.02,.01,steel(),0,rot=a) for a in(0,60,120)]
    box(0,1.2,H-.03,1.6,2.8,.2,w,.1); [box(0,.2+i*.24,H+.165,1.2,.1,.012,mat('#9a9da0',.5),.0) for i in range(9)]
    for y in(3.7,-.9): box(0,y,H-.01,.65,.65,.08,mat('#cfd2d3',.4),.03)
    text('E7',1.0,0,4.75,H+.0,mat('#101820',.5),.004,rot=-90)
    box(0,L/2-.52,2.6,1.7,.1,.3,black(),.02)
bus('v55','10s city bus','Business',12.0,'#e9eaea',H=3.0,stripes=('#1a7a4c',.98,1.16),deco=d_city)
def d_coach(L,H):
    m=mat('#1a1c20',.3,0,1)
    for y in(4.2,.2,-4.2): box(0,y,H-.01,.7,.7,.08,mat('#d5d7d8',.4),.04)
    box(0,-2.1,H-.03,1.7,2.2,.24,mat('#dfe1e2',.4),.1)
    for x in(-.42,.42): cyl(x,-2.1,H+.21,.3,.02,black(.6)); [box(x,-2.1,H+.23,.58,.02,.01,steel(),0,rot=a) for a in(0,60,120)]
    box(0,2.2,H-.02,1.5,2.4,.02,mat('#0b0e12',.05,0,1),.005)
bus('v56','20s coach bus','Business',13.2,'#b9bec6',metal=.5,H=3.7,cowl=.1,wt=.95,bow=(.3,.05),cr=(.36,.2),wscurve=.2,stripes=('#7a1420',1.0,1.17),deco=d_coach)
# ---- emergency
def redblue(y,z,w=1.5,cs=('#c00008','#e8e8e8','#0828d8')):
    box(0,y,z,w,.3,.07,black(),.03); n=6
    for i in range(n): box(-w/2+w/2/n+i*w/n,y,z+.05,w/n-.03,.25,.07,mat(cs[min(i//2,2)],.12,0,1,.18),.02)
def star(x,y,z,s,c='#1040a0'):
    m=mat(c,.9,spec=.1)
    for a in(0,60,120): box(x,y,z+a*4e-5,s*.3,s,.004,m,0,rot=a)
@bigreg('v57','90s van ambulance','Business',6.6,2.35,mw=1.8,mh=1)
def f():
    car(**{**CAB,**dict(L=2.5,W=2.0,H=2.05,color='#f0efe9',cowl=1.05,wt=1.6,rt=2.4,rb=2.48,prof=[(0,.85),(.14,1.05),(1.05,1.22),(2.5,1.25)],bow=(.08,0),cr=(.16,.05),doors=(1.2,2.25),hoodcut=(.2,.95,.8),lights=OH,bump=('chrome','body'),wheels=(1.0,),oy=2.05,stripes=('#d06010',.80,.98))})
    box(0,-1.1,.7,2.3,4.3,2.2,mat('#f0efe9',.4,noise=.05),.05)
    for sx in(-1,1): box(sx*1.09,-1.1,2.86,.08,4.26,.05,paint('#d06010'),.01)
    star(0,-1.3,2.905,1.25); redblue(.85,2.9,1.9,('#c00008','#c00008','#c00008')); redblue(-3.05,2.9,1.9,('#c00008','#c00008','#c00008')); box(.6,-2.5,2.9,.4,.4,.08,mat('#d8d8d4',.4),.03); dual(-1.9,2.28,r=.4,w=.22); box(0,-3.35,.5,2.1,.3,.05,tex('metal_plate',.3,metal=.6,rough=.42,bright=2.6,sat=.1),.01)
@bigreg('v58','20s van ambulance','Business',6.2,2.2,mw=1.7,mh=1)
def f():
    k=dict(V20); k.update(L=6.2,rt=6.0,rb=6.15,color='#f3f3f1',vents=[],stripes=None,wheels=(1.05,4.9))
    def cut(B):
        A,T=B.A,B.T; ch=((T+A*1.0)%.6<.3); m=aa(T-5.55)*(B.F['glass']<.1); B.put(m*ch,'#c8e020',.4); B.put(m*~ch,'#c01010',.4)
        q=np.minimum(A-.60,.70-A); B.put(aa(np.minimum(q,T-1.9))*(T<5.5),'#c01010',.3,0,1)
    k['cut']=cut; car(**k); redblue(1.05,2.68,1.4); redblue(-2.45,2.68,1.4); star(0,-.5,2.70,1.0); box(0,-1.55,2.68,.8,.6,.12,mat('#e2e2e0',.4),.05)
@bigreg('v59','90s fire truck','Drives by, no job',9.6,2.5,mw=2,mh=1.2,land=True)
def f():
    L=9.6; rd='#a80d12'
    car(**{**CAB,**dict(L=3.2,W=2.45,H=2.7,color=rd,cowl=.1,wt=.42,rt=3.05,rb=3.15,gb=.98,gr=.90,prof=[(0,1.2),(.1,1.4),(3.2,1.5)],bow=(.05,0),cr=(.15,.05),hoodcut=None,bump=('chrome','body'),bumpd=(.25,.1),wheels=(1.5,),oy=3.2,doors=(),wscurve=.05,wr=.5)})
    m=mat(rd,.3,0,1); dp=tex('metal_plate',.4,metal=.6,rough=.42,bright=2.6,sat=.1); 
    for sx in(-1,1): box(sx*.95,-1.75,.7,.58,5.9,1.75,m,.03); box(sx*.95,-1.75,2.45,.5,5.7,.02,dp,.0)
    box(0,1.35,.8,2.45,.5,1.5,dp,.02); [cyl(x,1.35,2.3,.09,.06,chrome()) for x in(-.9,-.6,-.3,0,.3,.6,.9)]
    box(0,-1.9,1.0,1.3,5.6,.9,mat('#2a2a2a',.8),.01)
    a=mat('#c9b27a',.85,bump=.3,bscale=30)
    for i in range(6): 
        for k in range(2): box(-.42+i*.17,-3.2+k*1.9,1.95+R.uniform(0,.06),.15,1.8,.12,a if i%2 else mat('#c8c4b4',.85,bump=.3,bscale=31),.05)
    # ladder
    al=mat('#c4c8cb',.3,1)
    for x in(-.3,.3): tube([[x,-4.6,2.75],[x,.9,2.85]],.04,al)
    for i in range(17): tube([[-.3,-4.45+i*.33,2.75+.0063*i],[.3,-4.45+i*.33,2.75+.0063*i]],.018,al,8)
    cyl(0,.75,2.4,.35,.25,steel()); redblue(3.55,2.7,1.9,('#c00008','#e8e8e8','#c00008')); lathe([(0,.0),(.08,.0),(.1,.5),(.06,.55),(0,.55)],.0,2.2,2.7,chrome()); dual(-2.9,2.45); box(0,-4.68,.6,2.4,.3,.05,dp,.01)
    text('ENGINE 5',.42,0,2.55,2.705,mat('#e8c860',.3,.6),.002,rot=0)
if __name__=='__main__': main()
