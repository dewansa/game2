from com import *
from nat import blades,rock,mark,agave,smat,cracks
import nat
def O_(id,t,sub,w,h=None,g='concrete',cat='street',**k): return reg(id,t,cat,w,h or w,g,sub=sub,px=820,**k)
wood=lambda s=.6,**k:tex('rough_wood',s,**k); oak=lambda s=.5,**k:tex('oak_veneer_01',s,**k); wal=lambda s=.5,**k:tex('oak_veneer_01',s,**{**dict(tint='#8a5a3c',bright=1.0),**k})
def crate(x=0,y=0,s=1.0,rot=0):
    with at(x,y,rot):
        w1=tex('Planks021',.5,tint='#c89a68',bright=.85,stain=.5,stcol='#4a3420',stscale=3); w2=tex('Planks021',.7,rot=90,tint='#b8854f',bright=.8,stain=.5,stcol='#4a3420',stscale=3); h=.75*s
        for i in range(6): box((i-2.5)*s/6,0,0,s/6-.008,s*.98,h,w2,.006)
        for k in(-1,1): box(k*(s/2-.06),0,h-.02,.12,s,.05,w1,.008); box(0,k*(s/2-.06),h-.02,s-.24,.12,.05,w1,.008)
        box(0,0,h-.02,.12,(s-.24)*1.36,.045,w1,.008,rot=-45); n=steel()
        for a in(-1,1):
            for b in(-1,1): [cyl(a*(s/2-.06)+dx,b*(s/2-.06)+dy,h+.03,.008,.004,n,10) for dx,dy in((.03,.03),(-.03,-.03))]
O_('p01','Wooden crate','The one from your page 1',1.6,None,'dirt')(lambda:crate(rot=-8))
@O_('p02','Shipping crate','',2,)
def f(): crate(-.12,.1,1.2,3); text('FRAGILE',.14,-.1,.62,.945,mat('#a82018',.8),.0005,3)
@O_('p03','Pallet','',1.7)
def f(): pallet()
def pallet(x=0,y=0,rot=0,z=0):
    with at(x,y,rot,z):
        w=wood(.5,bright=1.35); [box((i-1)*.5,0,0,.1,1.0,.1,w,.004) for i in range(3)]; [box(0,(i-3)*.155,.1,1.2,.105,.022,tex('rough_wood',.6,rot=90,bright=1.3+.15*(i%2)),.004) for i in range(7)]
@O_('p04','Wooden barrel','',1.2)
def f(): 
    w=wood(.5,bright=.9,tint='#c89868'); lathe([(.24,0),(.31,.25),(.32,.42),(.31,.6),(.26,.86),(.235,.86),(.235,.82),(0,.82)],0,0,0,w); [ring(0,0,z,r,.012,smat('#4a4642','#7a4428',.7,6,.5,.7)) for z,r in((.85,.262),(.70,.298),(.55,.316))]; [box(i*.052,0,.822,.003,.44,.002,black(.9),0) for i in range(-4,5)]; cyl(.1,0,.82,.025,.02,wal())
@O_('p05','Oil drum','',1.1)
def f(): m=smat('#1f4f7a','#7a4226',.8,3,.45); cyl(0,0,0,.29,.86,m); ring(0,0,.865,.283,.012,m); ring(0,0,.87,.2,.004,m); cyl(.16,.1,.86,.035,.02,steel()); cyl(-.17,-.09,.86,.018,.02,steel())
@O_('p06','Cardboard boxes','',1.9)
def f():
    def cb(x,y,w,d,h,r,z=0):
        with at(x,y,r,z): m=mat('#a87c4c',.85,noise=.12,nscale=14,bump=.1,bscale=220); box(0,0,0,w,d,h,m,.008); box(0,0,h,.05,d+.01,.001,mat('#c8a468',.25),0); box(0,0,h-.001,w,.004,.0025,mat('#6a4a2a',.9),0); box(w*.28,-d*.25,h,.16,.11,.001,mat('#e8e6e0',.6),0); [box(w*.28-.06+i*.012,-d*.25,h+.001,.005,.07,.0006,black(),0) for i in range(10)]
    cb(-.2,.1,.75,.6,.5,6); cb(.52,-.25,.45,.45,.35,-18); cb(-.25,.12,.42,.34,.3,22,.5); cb(-.45,-.62,.5,.35,.28,-4)
def fence(x0,y0,x1,y1,kind):
    L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(y1-y0,x1-x0))
    with at((x0+x1)/2,(y0+y1)/2,a):
        if kind=='rail':
            n=int(round(L/1.2)); [cyl(-L/2+i*L/n,0,0,.075,1.05+R.uniform(-.02,.02),wood(.5,bright=1.25),12) for i in range(n+1)]; [box(0,0,z,L,.075,.11,tex('rough_wood',.6,rot=90,bright=1.45),.01) for z in(.45,.88)]
        if kind=='picket': [box(-L/2+.07+i*.14,.03,0,.09,.02,1.0+.04*(i%2),mat('#e6e4dc',.5),.004) for i in range(int(L/.14))]; [box(0,0,z,L,.04,.08,mat('#dcdad2',.5),.004) for z in(.3,.75)]; [box(-L/2+i*L/2,0,0,.1,.1,1.15,mat('#e6e4dc',.5),.01) for i in range(3)]
        if kind=='chain':
            [cyl(-L/2+i*L/2,0,0,.035,1.9,steel()) for i in range(3)]; tube([[-L/2,0,1.85],[L/2,0,1.85]],.022,steel()); n=int(L/.06)
            for i in range(n): x=-L/2+i*.06; tube([[x,.006,1.85],[x+.03,-.006,1.3]],.0025,steel(),5)
        if kind=='privacy': [box(-L/2+.075+i*.15,.0,0,.145,.025,1.8+R.uniform(-.01,.01),tex('rough_wood',.6,bright=1.2+R.uniform(-.2,.2)),.004) for i in range(int(L/.15))]; box(0,.0,1.8,L,.1,.03,wood(.6,rot=90),.004); [box(-L/2+i*L/2,-.07,0,.1,.1,1.9,wood(.5),.01) for i in range(3)]
        if kind=='wall': box(0,0,0,L,.24,1.6,tex('red_brick_03',.7),.005); box(0,0,1.6,L+.05,.32,.07,tex('Concrete034',.8,bright=.85),.01)
        if kind=='iron': [box(0,0,z,L,.03,.03,black(.4),.002) for z in(.2,1.5)]; [(cyl(-L/2+i*.12,0,0,.009,1.7,black(.4),8),lathe([(0,.08),(.018,.02),(0,0)],-L/2+i*.12,0,1.7,black(.4),8)) for i in range(int(L/.12)+1)]; [box(s*L/2,0,0,.08,.08,1.8,black(.4),.01) for s in(-1,1)]
for i,(t,k,g,s) in enumerate((('Trailer park fence','rail','dirt','From your page 1'),('White picket fence','picket','lawn',''),('Chain-link fence','chain','concrete',''),('Wood privacy fence','privacy','lawn',''),('Brick wall','wall','pave',''),('Iron fence','iron','lawn',''))):
    O_(f'p{7+i:02d}',t,s,2.9,1.5,g)(lambda k=k:fence(-1.2,0,1.2,0,k))
@O_('p13','Fence gate','Opens and closes',2.6,None,'dirt')
def f():
    fence(-1.3,-.4,-.5,-.4,'rail'); [cyl(x,-.4,0,.07,1.2,wood(.5),12) for x in(-.5,.62)]
    with at(-.45,-.36,38): [box(.5,0,z,1.0,.04,.1,wood(.5,rot=90,bright=1.2),.008) for z in(.3,.85)]; [box(x,.03,.2,.08,.03,.85,wood(.5,bright=1.2),.005) for x in(.05,.35,.65,.95)]; tube([[.05,0,.35],[.95,0,.9]],.02,steel())
O_('p14','Stepping stones','From your page 1',2.6,None,'dirt')(lambda:(stones([(-.8,.4),(-.2,-.2),(.45,.3),(.95,-.35),(-.75,-.7),(.35,.95)]),None))
@O_('p15','Billboard','Seen from above, the picture faces the road',8.5,5.5,'drygrass')
def f():
    m=steel(); cyl(0,.2,0,.28,6,smat('#8a8e90','#7a4a2c',.6,2,.5,.6)); box(0,0,5.4,7.3,.3,3.2,mat('#3a3d40',.5,.4),.02); box(0,-.17,5.6,7,.03,2.8,mat('#d8d8d4',.5),0); box(0,-.75,5.35,7.3,.7,.04,tex('metal_plate',.3,metal=.6,rough=.4,bright=2.6,sat=.1),.0); tube([[-3.6,-1.08,6.2],[3.6,-1.08,6.2]],.02,m); [tube([[x,-1.08,5.4],[x,-1.08,6.2]],.015,m) for x in np.linspace(-3.6,3.6,7)]
    [ (tube([[x,-.2,5.4],[x,-1.6,5.3]],.025,m),box(x,-1.65,5.25,.42,.2,.12,mat('#2a2c2e',.4),.03),box(x,-1.60,5.365,.34,.06,.01,lamp('#fff2cc',.6),0)) for x in(-2.7,-.9,.9,2.7)]; [tube([[s*3,.15,5.6],[s*1.0,.9,5.6],[0,.3,5.5]],.05,m) for s in(-1,1)]; box(0,.35,5.6,7.0,.08,.12,m,0); [box(x,.25,5.5,.08,.35,3,m,0) for x in(-3,-1,1,3)]
@O_('p16','Street lamp','',3.6,2.2,'pave')
def f(): cyl(-1.3,0,0,.11,.5,mat('#4a4e50',.5,.5)); tube([[-1.3,0,.3],[-1.3,0,7.2],[-1.0,0,7.7],[.4,0,7.9]],.055,mat('#6a6e70',.4,.7)); soft(.75,0,7.82,.85,.32,.16,mat('#7c8082',.35,.7),.5)
@O_('p17','Traffic light','',4.6,2.4,'newroad')
def f():
    p=mat('#5a5e60',.4,.7); cyl(-2,0,0,.16,.6,p); tube([[-2,0,.3],[-2,0,6.2]],.09,p); tube([[-2,0,6],[1.9,0,6.2]],.06,p)
    for x in(.1,1.6): box(x,-.12,5.4,.36,.26,1.05,mat('#d8a818',.45),.03); [tube([[x,-.24,5.6+k*.32],[x,-.46,5.6+k*.32]],.12,black(.5),20) for k in range(3)]; box(x,-.02,6.15,.7,.02,.06,black(),0)
@O_('p18','Stop sign','',1.6,None,'pave')
def f(): cyl(0,0,0,.03,2.2,steel()); prism([[.38*math.cos(a),-.04+.0*a] for a in(0,1)]+[[-.38,-.05]],2,2.02,steel()) if 0 else None; box(0,-.045,1.75,.76,.012,.76,mat('#b81418',.3),.002); box(0,-.02,1.95,.1,.05,.06,steel(),.0); box(0,-.02,2.2,.1,.05,.06,steel(),0)
@O_('p19','Fire hydrant','',1.1,None,'pave')
def f(): m=smat('#c03018','#e0c0a0',.4,7,.4); lathe([(.17,0),(.17,.05),(.115,.06),(.115,.5),(.15,.51),(.15,.55),(.12,.58),(.08,.67),(0,.69)],0,0,0,m); prism([[.035*math.cos(a),.035*math.sin(a)] for a in np.arange(5)*1.257],.68,.74,m); [tube([[s*.1,0,.4],[s*.19,0,.4],[s*.2,0,.4]],[.055,.055,.065],m,20) for s in(-1,1)]; tube([[0,-.1,.38],[0,-.21,.38]],.075,m,20); [cyl(.13*math.cos(a),.13*math.sin(a),.55,.012,.015,steel(),8) for a in np.arange(8)*.785]
@O_('p20','Park bench','',2.2,1.4,'pave')
def f(): bench()
def bench(x=0,y=0,rot=0):
    with at(x,y,rot): [box(0,-.16+i*.11,.42,1.7,.09,.035,wal(.6,rot=90,bright=1.5),.006) for i in range(4)]; [box(0,.27+i*.035,.55+i*.14,1.7,.03,.1,wal(.6,rot=90,bright=1.5),.006) for i in range(3)]; [(box(s*.75,.02,0,.05,.5,.45,black(.4),.01),box(s*.82,.04,.6,.05,.48,.03,black(.4),.01)) for s in(-1,1)]
@O_('p21','Picnic table','',2.6,None,'lawn')
def f(): w=tex('rough_wood',.7,rot=90,bright=1.35); [box(0,-.3+i*.15,.72,1.85,.14,.04,w,.005) for i in range(5)]; [box(0,s*(.7+k*.14),.42,1.85,.13,.04,w,.005) for s in(-1,1) for k in(-.5,.5)]; [box(x,0,.38,.08,1.5,.08,wood(.5),.005) for x in(-.65,.65)]
@O_('p22','Trash can','',1.2,None,'pave')
def f(): m=mat('#2f4a3a',.45,.2,noise=.1); lathe([(.24,0),(.28,.8),(.3,.82),(.3,.86),(.15,.92),(.14,.86),(.0,.6)],0,0,0,m); [box(.27*math.cos(a),.27*math.sin(a),.05,.02,.03,.75,m,0,rot=math.degrees(a)) for a in np.arange(24)*.2618]
@O_('p23','Dumpster','',3,2.4)
def f(): m=smat('#2c5a44','#7a4a2c',.8,1.6,.5); box(0,0,.1,2,1.3,1.1,m,.02); [box(s*.5,.02,1.2,.97,1.26,.05,mat('#1d1f20',.6,noise=.15),.03) for s in(-1,1)]; [box(s*.5,-.3+k*.3,1.25,.85,.04,.015,mat('#26282a',.6),.005) for s in(-1,1) for k in range(3)]; [box(s*1.08,0,.7,.16,.9,.12,m,.02) for s in(-1,1)]; tube([[-.95,.64,1.24],[.95,.64,1.24]],.02,steel())
@O_('p24','Wheelie bins','',1.9,1.4)
def f():
    for x,c in((-.38,'#1f5a8a'),(.38,'#2a2d2f')): box(x,0,.1,.56,.62,.9,mat(c,.5),.05); box(x,-.03,1.0,.6,.66,.06,mat(c,.5,noise=.08),.05); tube([[x-.22,.36,.98],[x+.22,.36,.98]],.02,mat(c,.5)); [tube([[x+s*.24,.3,.1],[x+s*.3,.3,.1]],.1,rubber(),16) for s in(-1,1)]
@O_('p25','Mailbox','',1.1,None,'lawn')
def f(): box(0,0,0,.1,.1,1.0,wood(.5),.008); a=np.linspace(0,np.pi,16); y=np.array([-.26,.26]); m=mat('#b8bcc0',.3,.9); V=np.vstack([np.c_[.09*np.cos(a),0*a+q,1.1+.09*np.sin(a)] for q in y]); mk(V,[[i,i+1,17+i,16+i] for i in range(15)]+[list(range(16)),list(range(31,15,-1))],m,smooth=False); box(0,0,1.0,.18,.52,.1,m,0); box(.1,.05,1.1,.01,.16,.05,mat('#c01818',.4),0)
@O_('p26','Traffic cone','',.8,None,'asphalt')
def f(): m=mat('#e2520e',.5,noise=.08); box(0,0,0,.37,.37,.03,m,.02); lathe([(.14,.03),(.075,.36),(.05,.5),(.025,.7),(.018,.7),(.018,.6)],0,0,0,m); lathe([(.079,.34),(.052,.49)],0,0,.004,mat('#e8e8e4',.3))
@O_('p27','Road barrier','',2.6,1.2,'asphalt')
def f(): 
    for i in range(8): box(-.875+i*.25,0,.75,.25,.05,.25,mat('#d8581a' if i%2 else '#e6e4de',.45),0)
    [box(s*.8,0,0,.06,.6,.05,steel(),.01) for s in(-1,1)]; [box(s*.8,0,0,.05,.05,1.0,steel(),.01) for s in(-1,1)]; [cyl(s*.8,0,1.0,.08,.07,lamp('#ffa010',.6)) for s in(-1,1)]
@O_('p28','Concrete barrier','',3.4,1.3,'asphalt')
def f(): m=tex('Concrete034',.8,bright=.75,stain=.4,stcol='#4a463e',stscale=2); P=np.array([[-.3,0],[.3,0],[.3,.08],[.12,.35],[.08,.8],[-.08,.8],[-.12,.35],[-.3,.08]]); V=np.vstack([np.c_[np.full(8,x),P] for x in(-1.4,1.4)]); mk(V,[[i,(i+1)%8,8+(i+1)%8,8+i] for i in range(8)]+[list(range(8)),list(range(15,7,-1))],m)
@O_('p29','Bus stop','',4.6,2.8,'pave')
def f(): [cyl(x,y,0,.04,2.4,black(.4)) for x in(-1.8,1.8) for y in(-.6,.6)]; box(0,0,2.4,4.0,1.6,.07,mat('#9fb8bf',.06,0,.6,alpha=.55),.01); [box(x,0,2.38,.06,1.6,.1,mat('#2f3436',.4,.5),.005) for x in(-1.97,-.66,.66,1.97)]; [box(0,s*.78,2.38,4.0,.06,.1,mat('#2f3436',.4,.5),.005) for s in(-1,1)]; bench(0,.2); box(1.9,0,.3,.08,1.2,1.7,mat('#dcdcd8',.4),.01)
@O_('p30','Parking meter','',.8,None,'pave')
def f(): cyl(0,0,0,.03,1.1,steel()); soft(0,0,1.1,.2,.14,.32,mat('#5a6064',.35,.7),.6); box(0,-.05,1.36,.1,.06,.03,glass('#101820',.9),.01)
@O_('p31','Manhole cover','',1.2,None,'asphalt')
def f():
    m=mat('#4a4744',.5,.7,noise=.3,nscale=12); cyl(0,0,-.02,.36,.035,m); ring(0,0,.012,.39,.018,m)
    for i in range(-5,6):
        for j in range(-5,6):
            if i*i+j*j<26: box(i*.062,j*.062,.014,.04,.04,.007,m,.003)
O_('p32','Storm drain','',1.4,1,'asphalt')(lambda:(box(0,0,-.02,.95,.5,.03,mat('#55524e',.5,.6,noise=.25),.01),[box(-.36+i*.09,0,.004,.045,.4,.008,mat('#050505',.95),0) for i in range(9)],None)[-1])
@O_('p33','Shopping cart','Yours to push around',1.5)
def f():
    m=mat('#c0c4c8',.2,1); X=lambda t:.23+.06*t
    for z in np.linspace(.45,.98,8): t=(z-.45)/.53; w=.2+.08*t; tube([[-w,-.42,z],[w,-.42,z],[w-.03,.42+.05*t,z],[-w+.03,.42+.05*t,z]],.0045 if z<.95 else .009,m,6,True)
    for i in range(13): u=-1+2*i/12; tube([[.2*u,-.42,.45],[.2*u*.85,.42,.45]],.004,m,5); tube([[.2*u,-.42,.45],[.28*u,-.42,.98]],.004,m,5); tube([[.17*u,.42,.45],[.25*u,.47,.98]],.004,m,5)
    for i in range(18): y=-.42+i*.05; tube([[-.2,y,.45],[.2,y,.45]],.0035,m,5); [tube([[s*.2,y,.45],[s*(.28-.03*i/18),y,.98]],.0035,m,5) for s in(-1,1)]
    tube([[-.28,-.56,1.03],[.28,-.56,1.03]],.018,mat('#1d5aa6',.4)); [tube([[s*.28,-.42,.98],[s*.28,-.56,1.03]],.01,m) for s in(-1,1)]; [tube([[s*.22,-.4,.12],[s*.18,.5,.12]],.012,m) for s in(-1,1)]; [soft(s*x,y,0,.04,.12,.12,rubber(),.6,n=12) for s,x,y in((-1,.22,-.4),(1,.22,-.4),(-1,.18,.45),(1,.18,.45))]
@O_('p34','Barbecue grill','',1.8,1.4,'lawn')
def f(): b=mat('#1c1d1f',.3,.3,.4); box(0,0,.2,.75,.5,.6,b,.02); soft(0,.0,.72,.78,.52,.42,b,.35); [box(s*.58,0,.78,.38,.46,.03,mat('#b8bcc0',.3,.9),.01) for s in(-1,1)]; tube([[-.25,-.3,.95],[.25,-.3,.95]],.014,steel()); cyl(0,-.12,1.12,.03,.01,steel()); box(.6,0,.82,.05,.4,.02,oak(),.004)
@O_('p35','Lawnmower','',1.4,1.9,'lawn')
def f():
    r=paint('#b81c1a',.35); soft(0,.25,.1,.56,.62,.2,r,.35); [tube([[s*.3,y,.1],[s*.35,y,.1]],.1,rubber(),20) for s in(-1,1) for y in(.02,.5)]; cyl(0,.28,.28,.13,.14,black()); cyl(0,.28,.42,.1,.03,mat('#3a3c3e',.4,.6)); soft(.12,.4,.28,.1,.1,.08,mat('#d8d8d4',.4),.6); [tube([[s*.22,0,.3],[s*.22,-.75,.98]],.012,black()) for s in(-1,1)]; tube([[-.22,-.75,.98],[.22,-.75,.98]],.016,black()); tube([[-.18,-.7,1.0],[.18,-.7,1.0]],.006,r); soft(0,-.32,.2,.42,.52,.34,mat('#2a2c2e',.95,bump=.4,bscale=90),.4)
@O_('p36','Garden shed','',4.2,None,'lawn')
def f(): gable(0,0,2.8,2.2,2.0,.7,tex('grey_roof_01',.8,tint='#9ab0a0',bright=1.4),ov=.18,walls=tex('Planks012',1),gut=False); slab(0,-1.7,1.2,.8,tex('concrete_pavement',.8))
@O_('p37','Swing set','',4.4,3.4,'grass')
def f():
    p=mat('#2f6aa8',.4,.3); tube([[-1.5,0,2.2],[1.5,0,2.2]],.045,p); [tube([[s*1.5,0,2.2],[s*1.7,t*1.1,0]],.04,p) for s in(-1,1) for t in(-1,1)]; soft(0,0,-.06,3.0,2.2,.1,G['dirt'](),.6)
    for x,a in((-.6,.35),(.6,-.1)): [tube([[x+s*.22,0,2.2],[x+s*.22,a*1.4,.55]],.006,steel(),5) for s in(-1,1)]; box(x,a*1.4,.5,.48,.18,.04,black(.7),.02)
@O_('p38','Beach umbrella','',3.2,None,'sand')
def f(): parasol(0,0,1.25,'#d8402a','#ecE6d8'.lower()); soft(-.3,-1.0,0,.8,.12,.02,mat('#fff'),.9) if 0 else None
O_('p39','Sun lounger','',1.6,2.6,'sand')(lambda:lounger(0,0))
@O_('p40','Beach towel','',1.8,2.6,'sand')
def f(): [grid(-.45+i*.1,-.35+i*.1,-.9,.9,6,60,lambda X,Y:.02+.012*np.sin(Y*5+X*3)+.008*np.sin(X*17),mat(c,.95,bump=.5,bscale=300)) for i,c in enumerate(['#1f6f9a','#e8e4da']*4+['#1f6f9a'])]; soft(.25,.55,.03,.2,.09,.06,mat('#e0a020',.4),.7); [soft(-.1+k*.14,-.6,.03,.1,.26,.04,mat('#d8502a',.7),.6,rot=6*k) for k in(0,1)]
@O_('p41','Gas pump','',2.0,1.6)
def f(): box(0,0,0,1.3,.8,.14,tex('Concrete034',.8,bright=.9),.03); box(0,0,.14,.85,.5,1.75,mat('#dcdcd8',.35),.04); box(0,0,1.86,.9,.55,.12,mat('#b3161c',.35,0,.5),.03); [ (box(s*.48,0,.8,.1,.12,.3,black(),.02),tube([[s*.48,.1,.9],[s*.62,.25,.5],[s*.6,-.2,.3],[s*.47,-.22,1.0]],.016,black(.5))) for s in(-1,1)]
@O_('p42','Vending machine','',1.6,1.5,'pave')
def f(): box(0,.05,0,.95,.85,1.85,mat('#a81820',.35,0,.4),.02); box(0,.05,1.85,.88,.78,.01,smat('#b8b6ae','#6a6458',.7,3),0); [box(-.3+i*.07,.3,1.86,.03,.16,.01,black(),0) for i in range(9)]; box(0,-.39,.6,.8,.03,1.1,mat('#dfe8ec',.1,emit=.5),0)
@O_('p43','Cash machine','El Capitan Bank',1.3,None,'pave')
def f(): box(0,.05,0,.62,.6,1.5,mat('#1f4a3a',.35,0,.4),.03); box(0,-.3,.95,.5,.24,.04,mat('#9aa0a4',.3,.8),.01); [box(-.09+i*.06,-.33,.99,.045,.03,.01,mat('#d8d8d4',.4),.002) for i in range(4)]; box(0,-.2,1.05,.4,.02,.32,mat('#3a8ac8',.1,emit=.6),0); text('BANK',.16,0,.06,1.502,mat('#e8d8a0',.4),.001)
@O_('p44','Propane tank','',2.6,1.5,'gravel')
def f(): t=np.linspace(-np.pi/2,np.pi/2,30); tube(np.c_[.95*np.sin(t),0*t,0*t+.6],.38*np.sqrt(np.clip(1-(np.clip(np.abs(.95*np.sin(t))-.62,0,1)/.34)**2,0,1))+.004,smat('#dedcd4','#9a6a44',.6,2,.4),40); cyl(0,0,.95,.13,.14,mat('#c8c6be',.4)); [box(x,0,0,.12,.6,.3,tex('Concrete034',.6),.02) for x in(-.5,.5)]
@O_('p45','Tire stack','',1.4)
def f(): tire(0,0,4); [ring(.0,0,.85+.0*k,.17+k*.02,.012,mat('#0c0c0c',.6)) for k in(0,)]; ring(.45,-.35,.1,.22,.09,rubber())
@O_('p46','Air conditioner','',1.5)
def f(): ac(0,0,0,.95,.95,1)
@O_('p47','Generator','',1.4,1.2)
def f(): b=black(.4); [tube([[-.4,y,.1],[-.4,y,.55],[.4,y,.55],[.4,y,.1]],.018,b) for y in(-.28,.28)]; [tube([[x,-.28,.55],[x,.28,.55]],.018,b) for x in(-.4,.4)]; box(-.1,0,.12,.5,.42,.36,mat('#c8a010',.4),.04); box(.27,0,.12,.2,.4,.3,mat('#3a3c3e',.4,.6),.02); cyl(-.1,0,.48,.05,.03,black()); [box(.27,-.15+i*.05,.42,.16,.02,.01,black(),0) for i in range(7)]
@O_('p48','Satellite dish','',1.3)
def f(): dish(0,0,0,.45,20)
O_('p49','Solar panels','',3.4,2.6,'plain')(lambda:solar(0,0,.1,3,1,tilt=12))
O_('p50','Fountain','',4.6,None,'pave')(lambda:fountain(0,0,1.7))
@O_('p51','Bicycle','',1.3,2.2,'pave')
def f():
    p=paint('#1f6a8a',.3)
    for y in(-.52,.52): [tube([[ .012*s,y+.33*math.cos(a),.34+.33*math.sin(a)] for a in np.linspace(0,6.28,40)[:-1]],.016,rubber(),8,True) for s in(0,)]
    tube([[0,-.52,.34],[0,-.1,.32],[0,.42,.8],[0,.52,.34]],.016,p); tube([[0,-.1,.32],[0,-.2,.82]],.016,p); tube([[0,-.2,.78],[0,.4,.82]],.018,p); tube([[0,-.52,.34],[0,-.2,.76]],.01,p); soft(0,-.24,.86,.15,.27,.07,black(.6),.7); tube([[-.3,.3,1.0],[-.22,.4,1.0],[0,.43,.98],[.22,.4,1.0],[.3,.3,1.0]],.013,steel()); [tube([[s*.3,.31,1.0],[s*.27,.2,1.0]],.018,rubber()) for s in(-1,1)]; [box(s*.13,-.1+s*.14,.3+s*.06,.1,.07,.02,black(),.005) for s in(-1,1)]; tube([[-.13,-.24,.24],[.13,.04,.36]],.01,steel())
@O_('p52','Kayak','',1.6,4.2,'water')
def f(): a=np.linspace(-1,1,50); tube(np.c_[0*a,a*1.8,.1+.06*a**4],.34*np.sqrt(np.clip(1-np.abs(a)**2.4,0,1))+.002,mat('#d8641a',.3,0,.5),30); soft(0,-.1,.32,.42,.95,.14,black(.6),.7); soft(0,-.3,.40,.34,.3,.08,mat('#2a2c2e',.7),.5); tube([[-.95,.5,.5],[.95,.1,.5]],.015,black()); [soft(s*1.0,.3-s*.21,.47,.4,.16,.04,mat('#e0c020',.4),.7,rot=-12) for s in(-1,1)]
@O_('p53','Surfboard','',1.2,2.6,'sand')
def f(): a=np.linspace(-1,1,60); w=.27*np.sqrt(np.clip(1-np.abs(a)**2.6,0,1))*(1-.12*a); P=np.vstack([np.c_[w,a*1.05],np.c_[-w,a*1.05][::-1][1:-1]]); prism(P,.03,.1,mat('#e6e2d6',.15,0,1),.03); box(0,0,.1,.012,2.05,.002,oak(),0); prism(P[(P[:,1]>.35)&(P[:,1]<.62)][np.argsort(np.arctan2(P[(P[:,1]>.35)&(P[:,1]<.62)][:,1]-.48,P[(P[:,1]>.35)&(P[:,1]<.62)][:,0]))],.099,.1015,mat('#1f7a9a',.15,0,1)); box(0,-.75,.1,.3,.3,.004,black(.9),.0)
@O_('p54','Lifeguard tower','',4.4,None,'sand')
def f(): w=tex('Planks021',1,bright=.9); [box(sx*.9,sy*.9,0,.14,.14,2.2,wood(.5),.01) for sx in(-1,1) for sy in(-1,1)]; box(0,-.2,1.9,2.7,3.0,.1,w,.01); hip(0,.3,2.0,1.9,4.2,.6,mat('#c02a1c',.5,noise=.1),ov=.3,gut=False,capm=mat('#9a1c14',.5),walls=mat('#dedacd',.6)); [box(0,-1.9-i*.28,1.7-i*.24,.9,.26,.05,w,.005) for i in range(6)]; ring(1.15,-1.2,2.1,.28,.07,mat('#e8581a',.5))
@O_('p55','Rocks','',3,None,'sand')
def f(): rock(0,.1,.7); rock(.85,-.5,.38); rock(-.8,-.55,.3); rock(.6,.8,.2); [rock(R.uniform(-1.2,1.2),R.uniform(-1.2,1.2),R.uniform(.04,.1)) for _ in range(16)]
def fire(x,y,r):
    for k in range(7):
        m,nt,b=lib._new(('fire',k)); N=nt.nodes; L=nt.links; u=N.new('ShaderNodeUVMap'); g=N.new('ShaderNodeVectorMath'); g.operation='LENGTH'; L.new(u.outputs[0],g.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['W'].default_value=k*3.1; n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=1.4; L.new(u.outputs[0],n.inputs['Vector'])
        a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=-2.6; a.inputs[2].default_value=1.78; L.new(n.outputs[0],a.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='SUBTRACT'; L.new(a.outputs[0],q.inputs[0]); L.new(g.outputs['Value'],q.inputs[1]) # flame density
        c=N.new('ShaderNodeValToRGB'); e=c.color_ramp.elements; e[0].position=.0; e[0].color=(.35,.012,.0,1); e[1].position=.75; e[1].color=(1,.62,.12,1); z=e.new(.35); z.color=(.95,.15,.006,1); L.new(q.outputs[0],c.inputs[0]); em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=1.5; L.new(c.outputs[0],em.inputs[0])
        al=N.new('ShaderNodeMapRange'); al.inputs[1].default_value=0; al.inputs[2].default_value=.5; al.inputs[4].default_value=.62; L.new(q.outputs[0],al.inputs[0]); t=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(al.outputs[0],mx.inputs[0]); L.new(t.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); w=r*(1.25-.09*k)*1.3; X=x+.02*math.sin(k*2); Y=y+.02*math.cos(k*3); z_=.16+.05*k
        o=mk([[X-w,Y-w,z_],[X+w,Y-w,z_],[X+w,Y+w,z_],[X-w,Y+w,z_]],[[0,1,2,3]],m,uv=np.array([[-1.3,-1.3],[1.3,-1.3],[1.3,1.3],[-1.3,1.3]])); o.visible_shadow=False; o.visible_diffuse=False
    d=bpy.data.lights.new('fire','POINT'); d.energy=14; d.color=(1,.42,.12); d.shadow_soft_size=.15; o=bpy.data.objects.new('fire',d); bpy.context.scene.collection.objects.link(o); o.location=(x,y,.5)
@O_('p56','Campfire','',2,None,'dirt')
def f(): [rock(.5*math.cos(a),.5*math.sin(a),.13) for a in np.arange(11)*.571]; spot(0,0,.42,'#080706',.95,rough=.95); [tube([[.34*math.cos(a),.34*math.sin(a),.06],[-.05*math.cos(a),-.05*math.sin(a),.24]],.045,tex('bark_brown_02',.3,bright=.5),10) for a in np.arange(6)*1.05]; fire(0,0,.30) 
@O_('p57','Camping tent','',3.4,None,'grass')
def f(): m=mat('#c8601c',.7,bump=.15,bscale=12); g=lambda X,Y:np.maximum(-.05,1.25*(1-(np.abs(X)/1.05)**1.6-(np.abs(Y)/1.3)**2.4))+.012*np.sin(X*18+Y*7); grid(-1.05,1.05,-1.3,1.3,60,70,g,m); [tube([[s*.70*q,s2*.91*q,float(g(np.array(.70*q),np.array(.91*q)))+.012] for q in np.linspace(0,1.03,20)],.012,black()) for s in(-1,1) for s2 in(-1,1)]; [tube([[s*1.05,t*.5,.05],[s*1.35,t*.6,.02]],.004,mat('#e0e0d8'),5) for s in(-1,1) for t in(-1,1)]
@O_('p58','Power pole','',3.4,2.2,'grass')
def f(): cyl(0,0,0,.15,9,wood(.6),r2=.11); [box(0,0,z,2.4,.12,.14,wood(.6,rot=90),.01) for z in(8.2,)]; [lathe([(.05,0),(.07,.05),(.04,.09),(.06,.13),(0,.18)],x,0,8.34,mat('#5a3a2a',.2,0,.8),16) for x in(-1.05,-.6,.6,1.05)]; [tube([[x,-6,8.4],[x,0,8.5],[x,6,8.4]],.012,black(),5) for x in(-1.05,-.6,.6,1.05)]; cyl(.32,.1,6.8,.2,.7,mat('#8a9092',.4,.5))
@O_('p59','Forklift','',2,3.4)
def f(): y=mat('#d89a10',.4,0,.4); box(0,-.3,.25,1.05,1.7,.6,y,.08); box(0,-1.0,.3,1.05,.5,.85,mat('#2a2c2e',.5),.1); seatm=black(.6); soft(0,-.35,.85,.5,.5,.18,seatm,.3); soft(0,-.6,.95,.5,.14,.45,seatm,.3); [box(sx*.42,yy,.8,.05,.05,1.25,black(),.005) for sx in(-1,1) for yy in(.4,-.95)]; [box(0,-.95+i*.225,2.05,.9,.05,.04,black(),.005) for i in range(7)]; [box(sx*.44,-.28,2.05,.05,1.4,.05,black(),.005) for sx in(-1,1)]; [box(sx*.3,.68,.1,.1,.12,2.0,steel(),.01) for sx in(-1,1)]; [box(sx*.25,1.22,.06,.12,1.05,.04,mat('#3a3c3e',.4,.7),.005) for sx in(-1,1)]; [tube([[sx*.48,yy,.24],[sx*.6,yy,.24]],.24,rubber(),24) for sx in(-1,1) for yy in(.35,-.95)]; wheel(0,.12,1.15,.15)
@O_('p60','Wheelbarrow','',1.1,1.8,'dirt')
def f():
    P=np.array([[-.3,-.35],[.3,-.35],[.22,.38],[-.22,.38]]); m=smat('#2a6a4a','#7a4a2c',.7,4,.5); V=np.vstack([np.c_[P*.6,np.full(4,.32)],np.c_[P,np.full(4,.6)]]); mk(V,[[0,1,2,3]]+[[i,(i+1)%4,4+(i+1)%4,4+i] for i in range(4)],m); tube(np.c_[P,np.full(4,.6)],.012,m,8,True); soft(0,0,.36,.42,.5,.2,mat('#4a3420',.95,bump=.8,bscale=30,noise=.3),.6,nz=.06); [tube([[s*.1,.6,.25],[s*.26,-.2,.45],[s*.3,-.8,.62]],.016,oak()) for s in(-1,1)]; tube([[-.04,.62,.19],[.04,.62,.19]],.19,rubber(),24)
@O_('p61','Ladder','',1.0,3.2)
def f(): m=mat('#b8bcc0',.3,.9); [box(s*.2,0,.02,.05,2.8,.08,m,.01) for s in(-1,1)]; [box(0,-1.25+i*.28,.04,.4,.04,.035,m,.008) for i in range(10)]
@O_('p62','Garden hose','',1.4,None,'lawn')
def f(): t=np.linspace(0,7*2*np.pi,420); r=.3+.02*np.sin(t*.37)+.012*(t%6.28); tube(np.c_[r*np.cos(t),r*np.sin(t),.05+t*.0028],.013,mat('#2f7a3a',.45),8); tube([[.37,0,.15],[.5,-.25,.04],[.42,-.5,.03]],.013,mat('#2f7a3a',.45),8); tube([[.42,-.5,.03],[.39,-.6,.03]],[.015,.022],mat('#c8a030',.3,1),12)
@O_('p63','Doghouse','',2,None,'lawn')
def f(): gable(0,0,1.1,.9,.6,.35,tex('grey_roof_01',.5,tint='#c07060',bright=1.6),ov=.1,walls=tex('Planks021',.5),gut=False); cyl(.75,-.6,0,.13,.07,steel()); cyl(.75,-.6,.05,.11,.02,water('#2d7f8a','#58b0b4',9,.03,.2))
@O_('p64','Basketball hoop','',2.4,None,'asphalt')
def f(): cyl(0,.85,0,.07,3.4,black(.4)); box(0,.3,2.9,1.8,.05,1.05,mat('#e6e8ea',.2),.005); tube([[0,.85,3.2],[0,.35,3.2]],.05,black(.4)); ring(0,-.02,3.05,.225,.011,mat('#d84a10',.4)); [tube([[.225*math.cos(a),-.02+.225*math.sin(a),3.05],[.12*math.cos(a+.3),-.02+.12*math.sin(a+.3),2.65]],.004,mat('#e8e8e4'),5) for a in np.arange(12)*.5236]; soft(-.6,-.7,0,.24,.24,.24,mat('#b8541a',.7,bump=.2,bscale=200),1)
@O_('p65','Trampoline','',4.2,None,'lawn')
def f(): cyl(0,0,.8,1.45,.02,mat('#151618',.8),64); lathe([(1.4,.86),(1.45,.88),(1.72,.88),(1.76,.84)],0,0,0,mat('#1f5a9a',.5,bump=.1),64); [ (cyl(1.8*math.cos(a),1.8*math.sin(a),0,.025,2.4,steel()),cyl(1.8*math.cos(a),1.8*math.sin(a),2.3,.04,.12,mat('#1f5a9a'))) for a in np.arange(8)*.785]; ring(0,0,2.3,1.78,.012,black())
@O_('p66','Hot tub','',3,None,'pave')
def f(): box(0,0,0,2.1,2.1,.85,tex('Planks012',.6,bright=1.5),.12); box(0,0,.85,2.16,2.16,.06,mat('#d8dce0',.25,0,.4),.14); box(0,0,.9,1.7,1.7,.02,poolwater(),.4 if 0 else 0); [soft(R.uniform(-.7,.7),R.uniform(-.7,.7),.905,R.uniform(.1,.3),R.uniform(.1,.3),.04,mat('#e8f4f6',.3,alpha=.75),.9,nz=.1,n=14) for _ in range(18)]; [soft(sx*.93,sy*.93,.9,.2,.2,.08,mat('#3a4a54',.6),.5) for sx in(-1,1) for sy in(-1,1)]
@O_('p67','Phone booth','',1.8,None,'pave')
def f(): box(0,0,0,.9,.9,2.3,glass('#9ab4bc',.5),.0); box(0,0,2.3,1.0,1.0,.18,mat('#1f4a8a',.35,0,.5),.06); box(0,0,2.47,.6,.6,.05,mat('#e8e8e4',.3,emit=.2),.03)
@O_('p68','Security camera','',.8,None,'plain')
def f(): box(0,.2,0,.12,.03,.12,steel(),.01); tube([[0,.2,.05],[0,.02,.1]],.015,steel()); box(0,-.08,.06,.08,.26,.09,mat('#e2e4e4',.3),.025); tube([[0,-.2,.1],[0,-.225,.1]],.035,black(.1))
@O_('p69','Speed bump','',4,1.6,'asphalt')
def f(): [box(-1.6+i*.4,0,0,.4,.42,.07,mat('#d8a818' if i%2 else '#1a1a1b',.7,noise=.15,nscale=8),.03) for i in range(9)]
if __name__=='__main__': main()
