from props import *
def F_(id,t,sub,w,h=None,g='wood',cat='furniture',**k): return reg(id,t,cat,w,h or w,g,sub=sub,px=820,el=62,**k)
fab=lambda n,s=.25,**k:tex(n,s,**k)
CL={'grey':lambda:fab('poly_wool_herringbone',.35,bright=.95),'linen':lambda:tex('hessian_230',.25,tint='#f0e4d0',bright=1.3,sat=.5),'blue':lambda:tex('velour_velvet',.3,sat=0,tint='#3f5f86',bright=1.3),'green':lambda:tex('velour_velvet',.3,sat=0,tint='#4a7058',bright=1.2),'brown':lambda:tex('brown_leather',.6,bright=1.15),'red':lambda:tex('velour_velvet',.3,bright=.8,sat=.8),'white':lambda:tex('hessian_230',.2,sat=.1,bright=1.7),'mustard':lambda:tex('hessian_230',.25,tint='#e8a838',bright=1.4),'black':lambda:tex('brown_leather',.6,sat=0,bright=.35),'plaid':lambda:tex('wool_boucle',.35)}
def sofa(w,m,n=3,d=.92,arm=.2,x=0,y=0,rot=0,pil=(),worn=False,legs=True):
    with at(x,y,rot):
        soft(0,0,.08,w,d,.32,m,.13,ez=.4); soft(0,d/2-.13,.2,w-.04,.27,.62,m,.16,ez=.5); [soft(s*(w/2-arm/2),-.02,.12,arm,d-.05,.5,m,.18,ez=.55) for s in(-1,1)]
        iw=(w-2*arm)/n
        for i in range(n): X=-w/2+arm+iw*(i+.5); soft(X,-.09,.34,iw*1.0,d*.70,.2,m,.17,nz=.004,ez=.6); soft(X,d/2-.31,.46,iw*.97,.24,.44,m,.28,nz=.012,tilt=(-10,0),ez=.7)
        for (px,c,a) in pil: soft(px,.06,.62,.44,.44,.17,CL[c](),.42,rot=a,nz=.012,ez=.9,tilt=(24,0))
def chair(x,y,rot=0,m=None,seat=None):
    m=m or oak(.4)
    with at(x,y,rot): box(0,0,.43,.44,.43,.035,seat or m,.02); [cyl(a*.18,b*.18,0,.018,.44 if b<0 else .85,m,12) for a in(-1,1) for b in(-1,1)]; [box(0,.2,z,.36,.022,.07,m,.008) for z in(.6,.78)]
def rug(w,d,m,x=0,y=0,rot=0,fr=True):
    with at(x,y,rot):
        grid(-w/2,w/2,-d/2,d/2,60,60,lambda X,Y:.012+.002*fbm(X,Y,3,2),m)
        if fr: n=int(w/.018); xs=np.linspace(-w/2,w/2,n); [leaves(np.c_[xs,0*xs+s*d/2,0*xs+.012],np.c_[R.normal(size=n)*.2,0*xs+s,0*xs],.06,.012,leafmat(.9,.1),cols=vary('#d8ccb4','#efe6d2',n),droop=.1,shape=((0,1),(1,.7))) for s in(-1,1)]
def persian(w=2.4,d=1.6,x=0,y=0,rot=0,a='#7a1c1c',b='#1c2a4a',c='#d8c49a'):
    with at(x,y,rot):
        k=0
        def L_(ww,dd,col): 
            nonlocal k; k+=1; box(0,0,.0,ww,dd,.010+k*.0004,mat(col,.95,noise=.14,nscale=50,bump=.4,bscale=260),.0)
        L_(w,d,a);L_(w-.10,d-.10,c);L_(w-.13,d-.13,b);L_(w-.40,d-.40,c);L_(w-.43,d-.43,a)
        def dia(px,py,s,col,z,r=45): box(px,py,.0,s,s,.0125+z*.0004,mat(col,.95,noise=.14,nscale=50),0,rot=r)
        for s in(-1,1):
            for i in range(int(w/.15)): dia(-w/2+.17+i*.15,s*(d/2-.133),.07,c if i%2 else a,1)
            for i in range(int((d-.3)/.15)): dia(s*(w/2-.133),-d/2+.24+i*.15,.07,c if i%2 else a,1)
        a_=np.linspace(0,6.283,60)[:-1]; 
        for q,(rx,col) in enumerate(((.52,c),(.49,b),(.36,c),(.33,a),(.16,c))): prism(np.c_[rx*w*.5*np.cos(a_)*(1+.07*np.cos(12*a_)),rx*w*.36*np.sin(a_)*(1+.07*np.cos(12*a_))],0,.0135+q*.0004,mat(col,.95,noise=.14,nscale=50),0)
        for sx in(-1,1):
            for sy in(-1,1): dia(sx*w*.32,sy*d*.27,.16,c,2); dia(sx*w*.32,sy*d*.27,.12,b,3); dia(sx*w*.32,sy*d*.27,.05,c,4)
@F_('f01','Old couch','In the trailer',3)
def f(): sofa(2.1,CL['plaid'](),3,pil=((-.55,'mustard',12),)); 
F_('f02','Modern sofa','Furnitri',3.2)(lambda:sofa(2.3,CL['grey'](),3,pil=((-.62,'mustard',14),(.66,'white',-12))))
@F_('f03','Corner sofa','Furnitri',3.8)
def f(): m=CL['linen'](); sofa(2.8,m,3,x=0,y=.75,pil=((-.9,'blue',10),(.2,'white',-8))); soft(-.93,-.55,.08,.94,1.7,.32,m,.13,ez=.4); soft(-.93,-.52,.34,.9,1.6,.2,m,.15,ez=.6)
F_('f04','Leather sofa','',3)(lambda:sofa(2.1,CL['brown'](),2,arm=.25))
F_('f05','Loveseat','Furnitri',2.4)(lambda:sofa(1.6,CL['green'](),2,pil=((.35,'mustard',-14),)))
F_('f06','Armchair','Furnitri',1.7)(lambda:sofa(.98,CL['blue'](),1,d=.9))
@F_('f07','Recliner','',2.0)
def f(): m=CL['black'](); sofa(.98,m,1,d=.95,arm=.22,y=.2); soft(0,-.52,.3,.54,.45,.16,m,.2)
@F_('f08','Coffee table','Furnitri',1.9,1.5)
def f(): box(0,0,.36,1.2,.65,.045,wal(.6),.03); [cyl(sx*.5,sy*.24,0,.022,.37,black()) for sx in(-1,1) for sy in(-1,1)]; box(.25,.06,.405,.27,.2,.022,mat('#2a5a6a',.4),.004,12); box(.26,.07,.427,.24,.18,.018,mat('#d8d0bc',.5),.004,4); item_mug(-.3,-.08,.405)
@F_('f09','Glass table','Furnitri',1.7)
def f(): lathe([(0,.40),(.52,.40),(.54,.415),(.52,.43),(0,.43)],0,0,0,glass('#a8c4c0',.35),64); ring(0,0,.415,.535,.008,mat('#6aa098',.05,0,1)); [tube([[0,0,.12],[.36*math.cos(a),.36*math.sin(a),0]],.02,steel()) for a in(.5,2.6,4.7)]; [tube([[0,0,.12],[.36*math.cos(a),.36*math.sin(a),.4]],.02,steel()) for a in(.5,2.6,4.7)]
@F_('f10','Dining table for six','',3.4,2.8)
def f(): dining()
def dining(x=0,y=0,rot=0):
    with at(x,y,rot): box(0,0,.71,1.9,.95,.04,wal(.8,rot=90),.02); [box(sx*.85,sy*.38,0,.07,.07,.71,wal(.5),.01) for sx in(-1,1) for sy in(-1,1)]; [chair(cx,s*.62,0 if s>0 else 180,wal(.5),CL['linen']()) for cx in(-.6,0,.6) for s in(-1,1)]; vase(0,0,.75)
def vase(x,y,z,c='#e8e4da'): lathe([(.05,0),(.085,.1),(.05,.2),(.055,.22),(.045,.22),(.04,.12),(0,.02)],x,y,z,mat(c,.25,0,.5)); bush(x,y,.13,('#3a5a24','#7a9a48'),220,.8,z+.2,flowers='#d8506a')
@F_('f11','Round kitchen table','',2.4)
def f(): cyl(0,0,.7,.55,.035,oak(.6),64,.01); cyl(0,0,0,.05,.7,black()); cyl(0,0,0,.28,.03,black()); [chair(.72*math.cos(a),.72*math.sin(a),math.degrees(a)-90) for a in(.4,2.5,4.6)]
F_('f12','Wooden chair','',1)(lambda:chair(0,0))
@F_('f13','Bar stool','',.8)
def f(): soft(0,0,.68,.38,.38,.08,CL['brown'](),1); ring(0,0,.3,.17,.01,steel()); [tube([[.12*math.cos(a),.12*math.sin(a),.68],[.2*math.cos(a),.2*math.sin(a),0]],.012,steel()) for a in(.8,2.36,3.93,5.5)]
def bed(w,m,pm=None,frame=None,x=0,y=0,rot=0,L=2.05,throw=None,fold=True):
    pm=pm or CL['white'](); frame=frame or wal(.8)
    with at(x,y,rot):
        box(0,0,.1,w+.08,L+.06,.2,frame,.02); box(0,L/2+.05,.1,w+.12,.07,.95,frame,.02); soft(0,0,.25,w,L,.26,pm,.07,ez=.35)
        n=140; W=w+.10; top=L/2-.52
        def z(X,Y):
            q=np.minimum(np.minimum((W/2-np.abs(X)),(Y+L/2+.05))/.09,1).clip(0,1); return .30+.27*np.sqrt(1-(1-q)**2)+.02*fbm(X,Y,1.6,7)+.018*np.sin(X*7+4*fbm(X,Y,1.1,9)*3+Y*2)*q*fbm(X,Y,.8,3)
        grid(-W/2,W/2,-L/2-.05,top,n,n,z,m)
        if fold: grid(-W/2-.005,W/2+.005,top-.26,top+.02,n,40,lambda X,Y:z(X,np.minimum(Y,top))+.035*np.sqrt(np.clip(1-((Y-(top-.12))/.145)**2,0,1)),pm)
        k=1 if w<1.2 else 2
        for i in range(k): soft((i-(k-1)/2)*w*.48,L/2-.27,.49,min(.68,w*.8/k+.05),.42,.17,pm,.36,rot=R.uniform(-4,4),nz=.014,ez=.95)
        if throw: grid(-W/2-.01,W/2+.01,-L/2+.22,-L/2+.75,n,50,lambda X,Y:z(X,Y)+.014,throw)
F_('f14','Trailer bed','Old and simple',1.9,2.9)(lambda:bed(.95,tex('hessian_230',.3,tint='#a8b0a0',bright=1.0,sat=.4),frame=wood(.6)))
F_('f15','Double bed','',2.5,2.9)(lambda:bed(1.45,CL['blue'](),throw=CL['linen']()))
F_('f16','King bed','Furnitri',3,2.9)(lambda:bed(1.95,CL['white'](),throw=CL['mustard'](),frame=CL['grey']()))
@F_('f17','Bunk bed','',1.9,2.9)
def f(): bed(.95,tex('jersey_melange',.3)); fr=oak(.6); [box(sx*.52,sy*1.05,0,.07,.07,1.9,fr,.01) for sx in(-1,1) for sy in(-1,1)]; [box(s*.52,0,1.6,.04,2.1,.12,fr,.01) for s in(-1,1)]; box(0,0,1.3,1.0,2.08,.06,fr,.0); soft(0,0,1.36,.96,2.02,.16,tex('jersey_melange',.3),.08); soft(0,.74,1.5,.6,.38,.14,CL['white'](),.36,nz=.01); [box(.62,-.8,.3+i*.3,.05,.4,.04,fr,.005) for i in range(5)]
@F_('f18','Nightstand and lamp','',1.1)
def f(): nights(0,0)
def nights(x,y): box(x,y,0,.48,.42,.55,wal(.5),.012); lathe([(.14,.0),(.17,-.2)],x-.05,y+.03,1.0,mat('#e8dcc0',.8,emit=.35)); lathe([(.07,0),(.075,.02),(.02,.05),(.02,.24)],x-.05,y+.03,.55,mat('#b8903a',.25,1)); box(x+.13,y-.1,.55,.07,.14,.01,black(.1),.008)
@F_('f19','Dresser','',1.9,1.2)
def f(): box(0,0,0,1.35,.5,.82,oak(.6,rot=90),.012); vase(.4,.05,.82,'#5a7a86'); [soft(-.35+i*.09,-.05+R.normal()*.05,.82,.06,.06,.1,mat(c,.15,0,.5),.7) for i,c in enumerate(('#d8a8b0','#c8b070','#a8c0c8'))]; box(0,-.265,.6,1.2,.02,.02,black(),0)
@F_('f20','Wardrobe','',2,1.3)
def f(): box(0,0,0,1.4,.6,2.1,mat('#dcd8ce',.45,noise=.04),.012); box(0,-.31,1.0,.02,.03,.3,steel(),.004); box(0,-.302,.05,.006,.01,2.0,black(),0); box(.3,.05,2.1,.5,.35,.2,mat('#a87c4c',.85,noise=.12,nscale=14),.01,8)
@F_('f21','Desk with laptop','',2,1.9)
def f(): box(0,.25,.7,1.4,.68,.035,oak(.7,rot=90),.01); [box(s*.62,.25,0,.05,.6,.7,black(),.005) for s in(-1,1)]; laptop(-.1,.25,.735); item_mug(.45,.38,.735); ochair(0,-.45); box(-.5,.3,.735,.21,.29,.004,mat('#ecebe6',.7),0,-10); cyl(.52,.1,.735,.035,.1,black())
def ochair(x,y,rot=0,c=None):
    c=c or mat('#202224',.8,bump=.2,bscale=200)
    with at(x,y,rot): [tube([[0,0,.1],[.3*math.cos(a),.3*math.sin(a),.06]],.022,black()) for a in np.arange(5)*1.257]; [soft(.31*math.cos(a),.31*math.sin(a),0,.06,.06,.06,black(),1,n=10) for a in np.arange(5)*1.257]; soft(0,0,.42,.5,.5,.1,c,.35); soft(0,-.25,.55,.46,.1,.55,c,.35); [soft(s*.28,-.02,.62,.07,.27,.04,black(),.5) for s in(-1,1)]
F_('f22','Office chair','',1.1)(lambda:ochair(0,0,180))
def laptop(x,y,z,rot=0):
    with at(x,y,rot,z): m=mat('#9a9da0',.35,.8); box(0,-.02,0,.33,.23,.014,m,.006); [box(-.135+i*.0225,.055-j*.02,.0145,.019,.0165,.0012,black(.5),.0) for i in range(13) for j in range(5)]; box(0,-.095,.0145,.1,.055,.0006,mat('#8a8d90',.3,.8),0); o=box(0,.125,.012,.33,.012,.22,m,.004); o.rotation_euler[0]=-.42; o=box(0,.117,.024,.315,.002,.2,mat('#3a7ab0',.1,emit=.7),0); o.rotation_euler[0]=-.42
@F_('f23','Gaming PC','',2,1.5)
def f(): box(0,0,.7,1.6,.75,.035,black(.5),.01); box(0,.25,.98,.8,.05,.35,black(.3),.02); box(0,.222,1.0,.78,.004,.32,mat('#5a3ac0',.1,emit=1.2),0); box(-.0,.26,.735,.25,.18,.01,black(.3),.01); kb=box(0,-.1,.735,.44,.15,.02,black(.4),.006); [box(-.2+i*.029,-.04-j*.03,.755,.024,.024,.008,mat(('#c02a6a','#6a2ac0','#2a6ac0','#2ac0a0')[(i+j)//5%4],.4,emit=.5),.003) for i in range(15) for j in range(5)]; soft(.34,-.1,.735,.065,.11,.035,black(.3),.6); box(.34,-.1,.735,.24,.22,.002,mat('#1a1c20',.9),0); box(.64,.05,.735,.21,.46,.46,mat('#15161a',.2,.3,.5),.01); [fan(.64,.05+s*.12,1.2,.075) for s in(-1,1)]; ring(.64,.17,1.21,.08,.004,mat('#30c0e0',.2,emit=2)); ring(.64,-.07,1.21,.08,.004,mat('#c030a0',.2,emit=2)); [box(s*.53 if s<0 else -.42,.27,.735,.09,.12,.22,black(.4),.01) for s in(-1,)]
@F_('f24','TV and stand','',2.2,1.2)
def f(): tv(0,0)
def tv(x,y,rot=0):
    with at(x,y,rot): box(0,0,0,1.7,.42,.45,wal(.6,rot=90),.012); box(0,.05,.45,.5,.22,.015,black(.2),.01); box(0,.06,.55,1.3,.045,.74,black(.25),.012); box(0,.035,.57,1.27,.003,.7,mat('#101418',.05),0); box(.55,-.08,.45,.26,.2,.05,black(.4),.01); box(-.5,-.08,.45,.05,.17,.018,black(.5),.006,20)
def bookshelf(x=0,y=0,rot=0,w=1.1):
    "standing upright against a wall, seen from straight above: the closed top board with things on it, front edge of the shelves and book spines just peeking out"
    with at(x,y,rot):
        fr=wal(.6,rot=90,bright=1.15); dk=wal(.5,rot=90,bright=.75); H=1.8; box(0,.0,H-.03,w,.32,.03,fr,.006); box(0,.15,0,w,.012,H,dk,0); [box(s*(w/2-.012),0,0,.024,.30,H-.03,fr,.002) for s in(-1,1)]
        cs=['#7a1f22','#1f3f5f','#d8c8a0','#2f5a40','#b8782a','#4a2a4a','#e0dcd0','#1a1c1e']
        for k in range(5):
            z=.06+k*.35; box(0,0,z-.025,w-.05,.29,.025,fr,.002); xx=-w/2+.04
            while xx<w/2-.08: ww=float(R.uniform(.018,.045)); box(xx+ww/2,-.075+float(R.uniform(-.018,.012)),z,ww-.002,.19,float(R.uniform(.18,.28)),mat(cs[R.integers(8)],.6,noise=.05),.002); xx+=ww
        # on top: a lying stack, a leaning-free row held by a box, a small plant and a frame
        z=H
        for i,(c,a) in enumerate((('#1f3f5f',4),('#d8c8a0',-6),('#7a1f22',9))): box(-w*.30,.0,z,.24-.02*i,.17-.012*i,.03,mat(c,.6,noise=.05),.003,rot=a); box(-w*.30,.0,z+.004,.236-.02*i,.172-.012*i,.022,mat('#e8e2d2',.9),0,rot=a); z+=.031
        box(.02,.0,H,.26,.20,.13,tex('hessian_230',.2,bright=1.2),.02); box(.02,.0,H+.10,.22,.16,.032,mat('#5a4632',.9),0); vase(w*.33,.0,H,'#c86a3a')
F_('f25','Bookshelf','Stands upright against a wall',1.6,.9)(lambda:bookshelf())
F_('f26','Persian rug','',3,2.2)(lambda:persian())
F_('f27','Shaggy rug','',2.6,2)(lambda:(grid(-1,1,-.7,.7,30,30,lambda X,Y:0*X+.01,mat('#d8d0c0',.95)),(lambda p,a:leaves(np.c_[p,0*a+.01],np.c_[np.cos(a)*.7,np.sin(a)*.7,0*a+.8],.06,.009,leafmat(.9,.2),cols=vary('#bfb5a2','#efe8da',len(a)),shape=((0,1),(1,.5)),droop=.5))((R.random((46000,2))-.5)*[2,1.4],R.random(46000)*6.283)))
@F_('f28','Floor lamp','',1.2)
def f(): cyl(0,0,0,.15,.025,black()); cyl(0,0,0,.012,1.5,black()); lathe([(.12,1.75),(.2,1.45)],0,0,0,mat('#e8dcc0',.8,emit=.35)); soft(0,0,1.58,.07,.07,.1,lamp('#fff0c8',2),.9); [tube([[0,0,1.74],[.12*math.cos(a),.12*math.sin(a),1.74]],.003,black(),5) for a in(0,2.1,4.2)]
def counter(w,x=0,y=0,rot=0,d=.62,top='granite_tile',cab='#dcd8cc',sink=False,hob=False,h=.88):
    with at(x,y,rot):
        box(0,.0,0,w-.02,d-.05,h-.04,mat(cab,.4),.004); t=tex(top,.8,rough=.18,coat=.5,bright=1.0)
        if sink:
            for (bx,by,bw,bd) in((-w/2+(w-.56)/4,0,(w-.56)/2,d),(w/2-(w-.56)/4,0,(w-.56)/2,d),(0,d/2-.06,.56,.12),(0,-d/2+.05,.56,.10)): box(bx,by,h-.04,bw,bd,.04,t,.0)
            m=mat('#b8bcc0',.22,1); shell(rr(.56,.40,.05)+[0,-.01],rr(.50,.34,.07)+[0,-.01],h+.004,h-.17,m,m,h-.05); cyl(0,-.01,h-.17,.035,.006,mat('#6a6d70',.3,1)); tube([[0,.24,h],[0,.24,h+.22],[0,.2,h+.28],[0,.1,h+.28],[0,.06,h+.22]],.013,chrome()); box(.09,.24,h,.03,.03,.06,chrome(),.008)
        else: box(0,0,h-.04,w,d,.04,t,.004)
        if hob: hobtop(0,0,h)
def rr(w,d,r,n=8):
    P=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for a in np.radians(np.linspace(a0,a0+90,n)): P.append([cx+r*math.cos(a),cy+r*math.sin(a)])
    return np.array(P)
def hobtop(x,y,h):
    box(x,y,h,.56,.5,.008,black(.08),.004)
    for a,b,r in((-.14,.11,.07),(.14,.11,.09),(-.14,-.12,.09),(.14,-.12,.07)): cyl(x+a,y+b,h+.006,r*.45,.018,mat('#2a2b2d',.5,.4)); ring(x+a,y+b,h+.012,r*.6,.006,mat('#8a8d90',.3,.9)); [box(x+a,y+b,h+.028,2*r+.04,.012,.012,black(.6),.002,rot=q) for q in(0,90)]
F_('f29','Kitchen counter','',2,1.3,'kitchen')(lambda:(counter(1.4),item_board(-.2,0,.88)))
F_('f30','Kitchen sink','',2,1.3,'kitchen')(lambda:counter(1.4,sink=True))
@F_('f31','Stove','',1.2,None,'kitchen')
def f(): box(0,0,0,.6,.62,.88,mat('#d8d9d8',.3,.2,.4),.012); hobtop(0,0,.88); box(0,.29,.88,.6,.05,.12,mat('#d8d9d8',.3),.01); [cyl(-.2+i*.1,-.33,.8,.018,.04,steel()) for i in range(5)]; tube([[-.24,-.36,.68],[.24,-.36,.68]],.01,steel())
@F_('f32','Fridge','',1.4,None,'kitchen')
def f(): box(0,0,0,.72,.68,1.8,mat('#b8bcbe',.28,.85,noise=.05),.02); box(0,-.345,.02,.71,.05,1.76,mat('#c4c8ca',.28,.85),.015); tube([[-.28,-.41,1.0],[-.28,-.41,1.6]],.012,steel()); box(.1,.05,1.8,.34,.24,.09,mat('#c8a878',.6),.01,rot=6); vase(-.2,.1,1.8,'#a85a3a')
@F_('f33','Kitchen island','',2.8,2,'kitchen')
def f(): counter(1.9,d=.95,top='marble_01',cab='#2f4550'); [(cyl(x,-.72,.0,.02,.64,black()),soft(x,-.72,.62,.36,.36,.07,CL['linen'](),.9)) for x in(-.55,0,.55)]; lathe([(.05,0),(.16,.07),(.17,.08),(.155,.075),(.04,.015),(0,.015)],.35,.05,.88,mat('#e8e6e0',.25,0,.4)); [soft(.35+.06*math.cos(a),.05+.06*math.sin(a),.9,.075,.075,.075,mat(c,.35,0,.3),1) for a,c in((0,'#b8201c'),(2.1,'#7aa030'),(4.2,'#d89020'))]
@F_('f34','Microwave','',.9,.7,'counter')
def f(): box(0,0,0,.5,.36,.28,mat('#c4c8ca',.3,.8),.015); box(-.06,-.182,.03,.33,.01,.22,black(.1),.004); [box(-.18+i*.03,.12,.281,.015,.07,.002,black(),0) for i in range(6)]
@F_('f35','Washing machine','',1.1,None,'tile')
def f(): box(0,0,0,.6,.6,.85,mat('#e2e3e2',.3,0,.3),.02); box(0,.0,.85,.58,.56,.012,mat('#d4d6d6',.35),.01); box(0,-.31,.72,.56,.03,.1,mat('#c8caca',.35),.01); tube([[0,-.3,.4],[0,-.335,.4]],.19,mat('#4a4e52',.2,.6),40); soft(.1,.08,.86,.12,.09,.2,mat('#2a6ab0',.35),.5)
def toilet(x=0,y=0,rot=0):
    c=mat('#e6e6e3',.12,0,.8)
    with at(x,y,rot): soft(0,.28,.36,.42,.2,.42,c,.22,ez=.35); soft(0,.28,.76,.45,.225,.05,c,.2,ez=.5); cyl(0,.28,.805,.022,.01,chrome()); a=np.linspace(0,6.283,50)[:-1]; q=np.where(np.sin(a)>0,.55,1.0); P=np.c_[.19*np.cos(a),-.10+.27*np.sin(a)*np.where(np.sin(a)>0,.95,1)]; prism(P*[.8,.9],0,.36,c,.02); prism(P,.36,.405,c,.02); prism(P*[.94,.95]+[0,-.005],.405,.43,c,.012)
F_('f36','Toilet','',1.1,1.3,'tile')(toilet)
@F_('f37','Bathtub','',1.5,2.3,'tile')
def f(): tub()
def tub(x=0,y=0,rot=0,water_=True):
    c=mat('#e6e6e3',.12,0,.8)
    with at(x,y,rot): shell(rr(.8,1.7,.1),rr(.62,1.48,.24),.56,.14,c,c,0); box(0,0,0,.76,1.66,.3,c,.05) if 0 else None; prism(rr(.60,1.46,.24),.38,.385,mat('#8fc8d0',.03,alpha=.45)) if water_ else None; tube([[0,.80,.56],[0,.80,.7],[0,.62,.68]],.02,chrome()); [cyl(s*.12,.79,.56,.025,.05,chrome()) for s in(-1,1)]; [soft(R.uniform(-.2,.2),R.uniform(-.6,-.1),.385,R.uniform(.08,.2),R.uniform(.08,.2),.05,mat('#f0f6f6',.4,alpha=.9),.9,nz=.08,n=14) for _ in range(12)]
@F_('f38','Shower','',1.5,None,'tile')
def f(): shower()
def shower(x=0,y=0):
    c=mat('#dcdcd8',.25,0,.5); box(x,y,0,.95,.95,.06,c,.03); box(x,y,.055,.82,.82,.01,mat('#d2d3d0',.35,bump=.15,bscale=60),.05); cyl(x,y,.064,.045,.004,chrome()); [box(x+.46*a,y+.46*b,.06,.93 if b else .012,.93 if a else .012,1.9,glass('#b0d0cc',.25),0) for a,b in((1,0),(0,-1))]; tube([[x-.4,y+.42,1.2],[x-.4,y+.42,2.05],[x-.2,y+.2,2.1]],.012,chrome()); cyl(x-.2,y+.2,2.06,.11,.02,chrome())
@F_('f39','Bathroom sink','',1.4,1.1,'tile')
def f(): bsink()
def bsink(x=0,y=0,rot=0):
    c=mat('#e6e6e3',.12,0,.8)
    with at(x,y,rot): box(0,0,0,.86,.46,.6,wal(.5),.01); shell(rr(.9,.5,.03),rr(.5,.30,.13)+[0,-.03],.82,.70,c,c,.55); cyl(0,-.03,.70,.022,.004,chrome()); tube([[0,.17,.82],[0,.17,.95],[0,.05,.95]],.013,chrome()); soft(.34,.1,.82,.07,.07,.15,mat('#4a8a7a',.2,0,.5),.7)
@F_('f40','Grand piano','',2.3,2.5)
def f(): P=np.array([[-.74,-.8],[.74,-.8],[.74,-.1],[.70,.2],[.52,.5],[.28,.72],[.08,.98],[-.15,1.1],[-.45,1.12],[-.68,1.02],[-.74,.8]]); k=mat('#08080a',.05,0,1); prism(P,.65,.98,k,.02); box(0,-.88,.62,1.48,.2,.1,k,.01); [box(-.62+i*.0239,-.9,.72,.0225,.14,.018,mat('#ecebe4',.2),.002) for i in range(52)]; [box(-.608+i*.0239,-.865,.738,.012,.085,.012,black(.2),.002) for i in range(51) if i%7 not in(2,6)]; box(0,-.6,.98,.7,.03,.2,k,.01); box(0,-1.18 if 0 else -1.12,.42,.6,.24,.07,CL['black'](),.02)
@F_('f41','Pool table','',3.4,2.4)
def f(): W,D=2.5,1.4; shell(np.array([[W/2,-D/2],[W/2,D/2],[-W/2,D/2],[-W/2,-D/2]]),np.array([[W/2-.15,-D/2+.15],[W/2-.15,D/2-.15],[-W/2+.15,D/2-.15],[-W/2+.15,-D/2+.15]]),.85,.79,wal(.6,rough=.2,coat=.6),mat('#0f6a44',.95,bump=.2,bscale=300,noise=.05),.3); [cyl(sx*(W/2-.15) if sx else 0,sy*(D/2-.14),.79,.062,.07,mat('#030303',1)) for sx in(-1,0,1) for sy in(-1,1)]; cs=['#e0b010','#1a3a9a','#b01818','#5a1a7a','#d86a10','#0f5a30','#6a1414','#101010']*2; [soft(-.55+.05*(i if i<5 else 0)*0+R.uniform(-.5,1.5),R.uniform(-.5,.5),.79,.057,.057,.057,mat(c,.05,0,1),1) for i,c in enumerate(cs[:9])]; soft(-.9,0,.79,.057,.057,.057,mat('#ecebe4',.05,0,1),1); tube([[-1.5,-.35,.95],[-.35,.12,.9]],[.013,.006],wal(.3))
@F_('f42','Fireplace','',2.2,1.2)
def f(): box(0,.1,0,1.6,.5,1.1,tex('red_brick_03',.6),.01); box(0,.02,1.1,1.75,.6,.08,wal(.6,rot=90),.012); box(0,.25,1.18,.9,.2,1.0,tex('red_brick_03',.6),.0); slab(0,-.35,1.7,.4,tex('granite_tile',.6),.05); vase(-.62,-.08,1.18); item_frame(.62,-.05,1.18)
def item_frame(x,y,z): box(x,y,z,.2,.03,.26,wal(.4),.004,8)
@F_('f43','Potted plant','',1.5)
def f(): potted(0,0)
def potted(x,y,s=1):
    with at(x,y,0,0,s): lathe([(.13,0),(.2,.32),(.215,.33),(.215,.36),(.19,.36),(.18,.3),(0,.3)],0,0,0,mat('#d8d4ca',.5,noise=.05)); cyl(0,0,.28,.185,.03,mat('#2a1c12',.95,bump=.8,bscale=60)); n=17; a=np.arange(n)*2.4; el=np.linspace(1.25,.15,n); d=np.c_[np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]; L_=np.linspace(.4,.52,n); base=np.c_[0*a,0*a,0*a+.32]; tip=base+d*L_[:,None]*.6; [tube([b,t],.006,mat('#4a7a34',.5),5) for b,t in zip(base,tip)]; e=d.copy(); e[:,2]*=.2; leaves(tip,e,.32,.24,leafmat(.25,.25),cols=vary('#1f4a1c','#4f8a38',n),droop=.35,shape=((0,.3),(.15,.85),(.4,1),(.75,.6),(1,.03)),fold=.08)
@F_('f44','Treadmill','',1.4,2.4)
def f(): box(0,0,.05,.78,1.75,.14,mat('#2a2c2e',.4),.04); box(0,-.05,.19,.5,1.45,.01,mat('#101112',.8,bump=.4,bscale=200),0); [tube([[s*.34,.75,.15],[s*.34,.62,1.15],[s*.34,.2,1.0]],.022,steel()) for s in(-1,1)]; box(0,.66,1.12,.74,.24,.06,black(.3),.04); box(0,.66,1.18,.3,.14,.004,mat('#3a90c8',.1,emit=.8),0)
@F_('f45','Aquarium','',1.7,1)
def f():
    box(0,0,0,1.2,.45,.6,black(.4),.01); m=glass('#a0c8c8',.3); [box(x,y,.6,w,d,.5,m,0) for x,y,w,d in((0,.2,1.16,.012),(0,-.2,1.16,.012),(.58,0,.012,.41),(-.58,0,.012,.41))]; box(0,0,.6,1.15,.4,.05,tex('gravel_floor',.4),0); plane(0,0,1.02,1.15,.4,mat('#4aa8b8',.03,alpha=.3)); [rock(x,y,r,.62) for x,y,r in((-.3,.05,.09),(.1,.08,.06))]; bush(.35,.06,.11,('#2a6a2a','#6ab050'),200,1.5,.64); [soft(x,y,.88,.1,.035,.05,mat('#e8781a',.3),.8,rot=a) for x,y,a in((-.1,-.05,20),(.12,.02,160),(-.38,-.08,-30),(.28,-.1,70))]
@F_('f46','Interior door','Opens and closes',2.2,1.7)
def f(): w=mat('#dedcd4',.6); [box(s*.98,0,0,1.0,.14,2.4,w,0) for s in(-1,1)]; [box(s*.45,0,0,.06,.18,2.42,mat('#c8c4b8',.5),.006) for s in(-1,1)]; 
    
def door(x,y,rot,m=None): 
    with at(x,y,rot): box(.42,0,.01,.84,.04,2.05,m or wal(.7),.005); [cyl(.78,s*.045,1.0,.028,.05,mat('#b89a4a',.25,1)) for s in(-1,1)]
_f46=S['f46']['fn']; S['f46']['fn']=lambda:(_f46(),door(-.42,.06,52))
@F_('f47','Staircase','',2.2,3.4)
def f(): [box(0,-1.3+i*.26,0,1.0,.28,.18*(i+1),oak(.6,rot=90),.008) for i in range(11)]; [box(s*.54,0,0,.06,2.9,.15,mat('#dcd9d0'),.0) for s in()]; [tube([[.47,-1.3+i*.26,.18*(i+1)],[.47,-1.3+i*.26,.18*(i+1)+.9]],.012,mat('#e2e0d8')) for i in range(11)]; tube([[.47,-1.4,1.0],[.47,1.4,2.95]],.03,wal(.5))
@F_('f48','Crib','',1.4,1.7)
def f(): fr=mat('#e4e2da',.4); soft(0,0,.3,.68,1.28,.14,CL['white'](),.1); [box(s*.36,0,.85,.035,1.36,.04,fr,.008) for s in(-1,1)]; [box(0,s*.68,.85,.75,.035,.04,fr,.008) for s in(-1,1)]; [box(s*.36,-.62+i*.1,.2,.015,.02,.66,fr,0) for s in(-1,1) for i in range(13)]; [box(-.3+i*.1,s*.68,.2,.02,.015,.66,fr,0) for s in(-1,1) for i in range(7)]; soft(.05,.4,.43,.16,.2,.14,mat('#a8794a',.95,bump=.5,bscale=200),.9); [soft(.05+s*.06,.5,.46,.06,.05,.05,mat('#a8794a',.95),1) for s in(-1,1)]
# ---- items
def I_(id,t,sub,w,h=None,g='counter',**k): return reg(id,t,'items',w,h or w,g,sub=sub,px=720,el=62,**k)
def item_mug(x,y,z,c='#2f5f7a',s=1): m=mat(c,.2,0,.5); lathe([(0,0),(.038,0),(.041,.095),(.036,.095),(.034,.078),(0,.078)],x,y,z,m,32); cyl(x,y,z+.07,.0345,.01,mat('#2a1409',.1,0,.5),32); tube([[x+.036,y+.0,z+.08],[x+.068,y+.012,z+.07],[x+.068,y+.012,z+.03],[x+.037,y,z+.02]],.006,m)
def item_board(x,y,z): box(x,y,z,.36,.24,.02,oak(.25),.012); [cyl(x-.08+i*.028,y+.02,z+.02,.032,.004,mat('#c8301c',.3),24) for i in range(4)]; knife(x+.08,y-.05,z+.022,30)
def knife(x,y,z,r=0):
    with at(x,y,r,z): prism([[0,-.014],[.17,-.012],[.2,.004],[.19,.014],[0,.014]],0,.003,mat('#c8ccd0',.15,1),0); box(-.06,0,0,.12,.024,.014,black(.4),.006)
@I_('i01','Frying pan','',.62)
def f(): p=mat('#1a1a1c',.35,.3,.3); lathe([(0,.012),(.115,.012),(.14,.045),(.146,.045),(.12,0),(0,0)],-.06,.05,.002,p,64); cyl(-.06,.05,.012,.112,.003,mat('#242426',.5,.2),64); tube([[.055,-.055,.042],[.19,-.17,.06]],[.012,.014],black(.4)); a=np.linspace(0,6.28,40)[:-1]; prism(np.c_[-.07+.055*np.cos(a)*(1+.14*np.sin(3*a)+.07*np.sin(5*a+1)),.055+.05*np.sin(a)*(1+.1*np.cos(4*a))],.015,.021,mat('#eeece4',.3),.003); soft(-.068,.06,.017,.04,.04,.022,mat('#e89a14',.15,0,.6),1)
@I_('i02','Cooking pot','',.6)
def f(): m=mat('#c0c4c8',.18,1); lathe([(0,0),(.12,0),(.125,.13),(.13,.132),(.12,.13),(.117,.01),(0,.01)],0,0,0,m,64); cyl(0,0,.09,.117,.005,mat('#b84a1c',.2,0,.3,noise=.3,nscale=60)); [tube([[s*.124,-.03,.11],[s*.165,-.025,.115],[s*.165,.025,.115],[s*.124,.03,.11]],.006,m) for s in(-1,1)]; tube([[.03,.02,.1],[.1,.17,.15],[.13,.25,.17]],[.02,.007,.008],oak(.2)); [soft(.07*math.cos(a)*q,.07*math.sin(a)*q,.09,.03,.025,.014,mat(c,.4),.8,rot=a*50,n=10) for a,q,c in((0,1,'#e08020'),(1.3,.8,'#5a8a30'),(2.8,1.1,'#d8c080'),(4,.6,'#e08020'),(5.2,1,'#d8c080'))]
@I_('i03','Plate and cutlery','',.56,None,'table')
def f(): plate(0,0); [box(-.175,-.02,0,.012,.13,.004,steel(),.002),box(-.175,.075,0,.024,.035,.003,steel(),.004)]; [box(-.183+i*.0055,.11,0,.003,.05,.003,steel(),0) for i in range(4)]; box(.175,.05,0,.018,.12,.003,steel(),.004); box(.175,-.06,0,.013,.1,.005,steel(),.002)
def plate(x,y,z=0,r=.135): lathe([(0,.006),(r*.62,.006),(r*.7,.014),(r,.022),(r*1.01,.019),(r*.7,.003),(0,0)],x,y,z,mat('#e4e2dc',.15,0,.6),64); ring(x,y,z+.0205,r*.95,.0012,mat('#2a4a7a',.2))
I_('i04','Coffee mug','',.3,None,'table')(lambda:item_mug(0,0,0,s=1))
@I_('i05','Burger','',.4,None,'table')
def f():
    plate(0,0); b=mat('#b8702a',.35,0,.25,noise=.25,nscale=30); n=60; a=np.linspace(0,6.28,n)[:-1]; prism(np.c_[.068*np.cos(a)*(1+.08*np.sin(9*a)),.068*np.sin(a)*(1+.08*np.sin(9*a+1))],.035,.04,mat('#5a9a2c',.4),0); box(0,0,.03,.1,.1,.004,mat('#e8a81c',.35),0,25); lathe([(0,.05),(.02,.049),(.045,.04),(.056,.022),(.055,.0)],0,0,.036,b,48); q=R.random((70,2)); a=q[:,0]*6.28; rr_=.048*np.sqrt(q[:,1]); [soft(r_*math.cos(t),r_*math.sin(t),.036+.0495-r_*r_*5.4,.006,.0036,.002,mat('#ecd8a8',.5),.8,rot=t*57,n=6) for r_,t in zip(rr_,a)]
    [box(.09+R.normal()*.015,R.normal()*.04,.02+i*.001,.05,.008,.008,mat('#e0a83a',.5),.001,rot=R.uniform(0,180)) for i in range(16)]
@I_('i06','Pizza','',.55,None,'table')
def f():
    cyl(0,0,0,.2,.012,oak(.3),64); lathe([(0,.012),(.145,.012),(.155,.024),(.17,.024),(.175,.01),(.17,0)],0,0,.012,mat('#c08a48',.7,noise=.35,nscale=25),64); cyl(0,0,.02,.15,.006,smat('#e2b04a','#b8301a',.95,16,.35,0,.46,.56),64)
    for i in range(13): a=i*2.4; r=.036*math.sqrt(i+.4); cyl(r*math.cos(a),r*math.sin(a),.025,.018,.004,mat('#9a2414',.35,noise=.3,nscale=90),24)
    leaves(np.c_[R.uniform(-.11,.11,(14,2)),np.full(14,.031)],R.normal(size=(14,3))*[1,1,.1],.03,.018,leafmat(),cols=vary('#2a5a1c','#4a8a34',14)); [box(0,0,.02,.36,.002,.013,mat('#7a4a20',.8),0,a) for a in(20,65,110,155)]
@I_('i07','Fruit','',.5,None,'table')
def f():
    def ap(x,y,c): lathe([(0,.055),(.012,.062),(.028,.066),(.038,.045),(.033,.015),(.012,0),(0,.004)],x,y,0,mat(c,.25,0,.4,noise=.25,nscale=30),32); tube([[x,y,.055],[x+.006,y+.004,.08]],.0018,mat('#4a2a14'),5)
    ap(-.08,.05,'#a81c18'); ap(.0,.10,'#6a9a24'); soft(.09,.08,0,.075,.075,.072,mat('#e07a10',.45,bump=.3,bscale=400),1)
    for k in range(4): a=np.linspace(-.9,.9,14); tube(np.c_[-.02+.0*a+.11*np.sin(a)+.0,-.16+k*.027+.10*np.cos(a)-.03,.015+.004*k+0*a],.0145*np.sqrt(np.clip(1-np.abs(a/.95)**6,0,1))+.003,mat('#e0b81c',.4,noise=.08,nscale=30),12)
@I_('i08','Bread','',.4,None,'table')
def f(): soft(0,0,0,.24,.13,.1,mat('#a8682a',.6,noise=.3,nscale=18,bump=.3,bscale=60),.6,nz=.012); [soft(-.07+i*.05,0,.092,.018,.08,.009,mat('#dcb880',.8),.7,rot=25) for i in range(4)]
@I_('i09','Soda can','',.24,None,'table')
def f(): soda(0,0)
def soda(x,y): m=mat('#c0c4c8',.2,1); lathe([(.026,0),(.033,.006),(.033,.108),(.028,.12),(.0275,.123),(.0255,.121),(.025,.117),(0,.117)],x,y,0,m,48); lathe([(.0332,.01),(.0332,.106)],x,y,0,mat('#1c7a4a',.25,.3,.6)); soft(x,y-.012,.1165,.018,.013,.002,black(.4),.9); soft(x,y+.004,.1185,.013,.024,.002,m,.8)
@I_('i10','Water bottle','',.3,None,'table')
def f(): o=tube([[-.1,0,.034],[-.095,0,.034],[.05,0,.034],[.085,0,.034],[.1,0,.034]],[.028,.033,.033,.014,.013],glass('#b8dcea',.4),32); tube([[.1,0,.034],[.118,0,.034]],.016,mat('#1f6ab0',.4),24); tube([[-.05,0,.034],[.02,0,.034]],.0335,mat('#2f8ad0',.4),32)
@I_('i11','Takeaway coffee','',.26,None,'table')
def f(): lathe([(.028,0),(.041,.105),(.044,.107),(.044,.115),(.036,.122),(.034,.119),(0,.119)],0,0,0,mat('#ecebe6',.45),48); lathe([(.034,.03),(.0405,.085)],0,0,0,mat('#8a5a34',.85)); soft(0,.024,.119,.012,.005,.001,black(),.8)
def itm_phone(x,y,rot=0):
    with at(x,y,rot): box(0,0,0,.074,.152,.008,black(.2),.004); box(0,0,.0078,.069,.147,.0006,mat('#1a3a6a',.06,0,1,emit=.4),0); [box(-.022+(i%4)*.0148,.05-(i//4)*.018,.0084,.011,.011,.0003,mat(c,.2,emit=.4),0) for i,c in enumerate(('#38b060','#e0a020','#c03a3a','#3a7ae0','#8a4ad0','#20a0a0','#e06a2a','#d8d8d8'))]
I_('i12','Phone','',.3,None,'table')(lambda:itm_phone(0,0,12))
@I_('i13','Keys','',.2,None,'table')
def f():
    ring(0,.03,.004,.014,.0012,steel()); 
    for a,c in((-28,'#c8a850'),(4,'#b8bcc0')): 
        with at(0,.02,a,.002+a*.00002): cyl(0,-.018,0,.012,.0022,mat(c,.25,1)); box(0,-.045,0,.0075,.04,.002,mat(c,.25,1),0); [box(.005,-.05-i*.006,0,.004,.0035,.002,mat(c,.25,1),0) for i in range(3)]
    with at(0,.02,42,.002): soft(0,-.035,0,.032,.055,.012,black(.4),.45); [cyl(0,-.024-i*.012,.0115,.0045,.001,mat('#7a7d80',.4)) for i in range(3)]
@I_('i14','Wallet and cash','',.34,None,'table')
def f(): 
    for i in range(4):
        with at(.03+.004*i,.03,-14+i*7,.001*i): cash()
    m=CL['brown'](); box(-.05,-.04,.004,.115,.095,.018,m,.007,rot=12)
def cash(): m=mat('#a8b894',.8,noise=.06,nscale=90); box(0,0,0,.156,.066,.0006,m,0); [box(0,s*.029,.0006,.148,.0015,.0002,mat('#4a6a4a',.8),0) for s in(-1,1)]; [box(s*.072,0,.0006,.0015,.058,.0002,mat('#4a6a4a',.8),0) for s in(-1,1)]; soft(0,0,.0004,.034,.044,.0008,mat('#6a8a68',.8),1,n=16); text('100',.017,-.05,.017,.0008,mat('#3a5a3a',.8),.0001); text('100',.017,.05,-.017,.0008,mat('#3a5a3a',.8),.0001)
@I_('i15','Stack of cash','',.34,None,'table')
def f():
    for i in range(3):
        for k in range(2):
            with at(-.0+R.normal()*.004,-.04+k*.078+R.normal()*.002,R.normal()*2,i*.012): box(0,0,0,.156,.066,.0115,mat('#9aaa86',.8),.001); bpy.context.view_layer.update()
    for k in range(2):
        with at(0,-.04+k*.078,0,.036): cash(); box(0,0,.0008,.03,.067,.0005,mat('#d8b058',.7),0)
@I_('i16','Toolbox','',.8,None,'garage')
def f(): m=mat('#b01c1a',.35,.2,.3); box(0,0,0,.48,.24,.2,m,.012); box(0,0,.2,.485,.245,.02,m,.01); tube([[-.09,0,.22],[-.09,0,.25],[.09,0,.25],[.09,0,.22]],.01,black()); [box(s*.16,-.125,.15,.04,.02,.05,steel(),.004) for s in(-1,1)]
@I_('i17','Wrench and hammer','',.5,None,'garage')
def f():
    m=mat('#b8bcc0',.22,1)
    with at(-.08,0,14): box(0,0,0,.022,.18,.008,m,.003); [ (lathe([(.026,0),(.026,.01),(.013,.01),(.013,0)],0,-.1,0,m,6),) ]; prism([[-.028,.13],[-.012,.09],[.012,.09],[.028,.13],[.014,.135],[.01,.112],[-.01,.112],[-.014,.135]],0,.01,m,.002)
    with at(.09,0,-10): tube([[0,-.15,.018],[0,.1,.018]],[.015,.011],oak(.2)); tube([[-.05,.11,.02],[.035,.11,.02]],.015,mat('#8a8d90',.3,1),20); prism([[.03,.098],[.09,.112],[.092,.12],[.03,.124]],.01,.03,mat('#8a8d90',.3,1),.002)
@I_('i18','Gas can','',.6,None,'garage')
def f(): m=mat('#b81814',.45); box(0,0,0,.24,.32,.26,m,.035); tube([[0,-.1,.26],[0,-.08,.31],[0,.04,.31],[0,.06,.26]],.014,m); tube([[0,.12,.26],[0,.15,.3],[.02,.24,.38]],[.022,.018,.012],mat('#e0b010',.4)); cyl(.0,-.13,.255,.0,.0,m) if 0 else None
@I_('i19','Spray paint','',.24,None,'garage')
def f(): cyl(0,0,0,.033,.16,mat('#1f5ab0',.3,.3,.3)); lathe([(.033,.16),(.02,.178),(.014,.18),(.014,.195),(.0,.195)],0,0,0,mat('#d8dadc',.3,.5)); cyl(0,.0,.195,.009,.01,mat('#e8e8e6',.4)); cyl(.075,.03,0,.034,.05,mat('#1f5ab0',.3))
I_('i20','Laptop','',.55,None,'table')(lambda:laptop(0,0,0,8))
@I_('i21','Camera','',.32,None,'table')
def f(): b=mat('#17181a',.6,bump=.3,bscale=700); box(0,0,0,.135,.05,.09,b,.012); box(0,.0,.09,.05,.05,.025,b,.008); [tube([[0,-.02,.045],[0,-.09,.045],[0,-.095,.045]],[.036,.036,.032],black(.35),40)]; [tube([[0,-.04-i*.018,.045],[0,-.048-i*.018,.045]],.0375,black(.7),40) for i in range(3)]; cyl(.045,.0,.09,.012,.012,steel()); cyl(-.047,.0,.09,.014,.008,black()); cyl(.05,-.014,.09,.006,.008,steel()); a=np.linspace(0,1,30); tube(np.c_[-.067+.13*a+0*a,.03+.07*np.sin(a*3.14),.006+0*a],.005,mat('#8a2a1c',.7),8)
@I_('i22','Backpack','',.8,None,'wood')
def f(): m=mat('#24466a',.85,bump=.3,bscale=300,noise=.08); soft(0,0,0,.34,.48,.2,m,.3,nz=.008); soft(0,-.08,.13,.26,.24,.12,m,.3); tube([[-.12,.04,.237],[.12,.04,.237]],.004,black()); tube([[-.05,.22,.16],[-.04,.28,.16],[.04,.28,.16],[.05,.22,.16]],.008,black()); [tube([[s*.1,.2,.05],[s*.22,.1,.03],[s*.2,-.18,.02]],.014,m) for s in(-1,1)]
@I_('i23','Books','',.5,None,'table')
def f(): [ (box(R.normal()*.01,R.normal()*.01,i*.032,.17,.24,.03,mat(c,.5,noise=.06),.003,rot=a)) for i,(c,a) in enumerate((('#7a1f22',4),('#1f3f5f',-9),('#c89a3a',14)))]; text('EL CAPITAN',.018,-.01,.05,.0945,mat('#2a1c10'),.0002,14)
@I_('i24','First aid kit','',.6,None,'plain')
def f(): box(0,0,0,.32,.22,.1,mat('#e6e6e2',.35,0,.2),.02); box(0,0,.1,.035,.11,.002,mat('#1a8a4c',.4),0); box(0,0,.1001,.11,.035,.002,mat('#1a8a4c',.4),0); tube([[-.05,-.11,.05],[-.05,-.14,.05],[.05,-.14,.05],[.05,-.11,.05]],.007,steel())
@I_('i25','Flashlight','',.36,None,'garage')
def f(): tube([[-.1,0,.022],[.04,0,.022],[.055,0,.022],[.095,0,.022]],[.015,.015,.022,.024],mat('#1a1b1d',.4,.5),32); [tube([[-.09+i*.012,0,.022],[-.086+i*.012,0,.022]],.016,black(.6),24) for i in range(9)]; tube([[.0945,0,.022],[.097,0,.022]],.021,mat('#e8eef0',.05,emit=.5),24); soft(.03,0,.034,.014,.01,.008,mat('#c83018',.5),.6)
@I_('i26','Umbrella','',1.5,None,'pave')
def f():
    n=8; m=mat('#16181c',.6,.0)
    for i in range(n):
        a=np.linspace(i,i+1,9)*2*np.pi/n; r=np.linspace(.01,1,10); ed=1-.09*np.sin((a-a[0])/(a[-1]-a[0])*np.pi); V=np.array([[.55*q*e*math.cos(b),.55*q*e*math.sin(b),1.15-.22*q*q-.05*(1-e)*8*q] for q in r for b,e in zip(a,ed)]); idx=np.arange(90).reshape(10,9); mk(V,np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4),mat('#a81c24',.55,sheen=.3),smooth=True); tube([[.55*q*math.cos(a[0]),.55*q*math.sin(a[0]),1.153-.22*q*q] for q in r],.004,steel(),5)
    cyl(0,0,.2,.006,1.0,steel())
@I_('i27','Letter','The welcome letter',.5,None,'table')
def f(): box(-.03,.0,0,.21,.28,.0008,mat('#ece6d4',.85,noise=.04),0,rot=6); [box(-.045+.002*i+(0 if i%4 else -.02),.075-i*.014,.0008,.15 if i%4 else .1,.0018,.0001,mat('#2a2a3a',.8),0,rot=6) for i in range(12)]; box(.09,-.09,.001,.2,.12,.002,mat('#d8ccb0',.8),0,rot=-14); prism(rotz([[-.01,-.03],[.19,-.03],[.09,-.1]],-14,(.09,-.09)),.003,.0036,mat('#cabd9e',.8),0); cyl(.087,-.094,.0034,.016,.003,mat('#8a1a1a',.35,0,.4,bump=.3,bscale=200))
@I_('i28','Grocery bag','',.7,None,'counter')
def f():
    m=mat('#b08450',.85,noise=.08,nscale=20); P=np.array([[.15,-.09],[.15,.09],[-.15,.09],[-.15,-.09]]); shell(P,P*.985,.36,.05,m,mat('#6a4a2a',.9),0); soft(-.08,.0,.26,.1,.1,.1,mat('#b8201c',.3,0,.3),1); soft(.09,.03,.24,.09,.09,.1,mat('#e07a10',.45),1); tube([[-.02,-.05,.2],[.02,.06,.45]],[.03,.026],mat('#c08a48',.7,noise=.25,nscale=30),14); bush(.03,-.05,.06,('#3a7a24','#7ab040'),160,1,.33); box(-.1,.05,.1,.07,.07,.28,mat('#e8eef0',.3),.006); box(.1,-.05,.1,.075,.06,.3,mat('#2a6ab0',.35),.004)
@I_('i29','Fishing rod','',1.4,2.0,'dirt')
def f(): tube([[-.1,-.8,.03],[-.09,-.45,.03]],.014,mat('#b89060',.9)); tube([[-.09,-.45,.03],[.12,.85,.03]],[.007,.002],mat('#1f3a5a',.25,0,.6)); cyl(-.13,-.5,.02,.035,.035,mat('#3a3d40',.3,.8)); [ring(-.09+.21*t,-.45+1.3*t,.035,.008*(1.3-t),.0014,steel()) for t in(.15,.35,.55,.75,.95)]; t=np.linspace(0,1,30); tube(np.c_[.12+.1*np.sin(t*4),.85-t*.5,.01+0*t],.0008,mat('#e8e8e8'),4); soft(.04,.33,0,.03,.03,.03,mat('#c81c1c',.3),1)
@I_('i30','Fish','',.6,.4,'counter')
def f(): fishy(0,0)
def fishy(x,y): a=np.linspace(0,1,40); r=.05*np.sin(np.pi*a**.75)**.8+.004; o=tube(np.c_[-.17+.32*a,0*a,.03+0*a],r,mat('#8aa0a8',.2,.6,.5,noise=.35,nscale=60),24); o.scale[2]=.55; prism([[.14,0],[.2,.055],[.185,0],[.2,-.055]],.015,.02,mat('#6a7f88',.35,.4),0); prism([[-.02,.04],[.05,.075],[.06,.03]],.015,.019,mat('#6a7f88',.35,.4),0); soft(-.135,.018,.034,.013,.013,.01,black(.05),1)
@I_('i31','Sunglasses','',.26,None,'table')
def f(): b=black(.15); [ (prism(rr(.055,.043,.018)+[s*.034,0],.0,.006,mat('#0c1014',.03,0,1),.002),tube(np.c_[rr(.057,.045,.019)+[s*.034,0],np.full(32,.004)],.0026,b,8,True),tube([[s*.062,.012,.005],[s*.066,.02,.02],[s*.06,.1,.015],[s*.05,.13,.004]],.0024,b)) for s in(-1,1)]; tube([[-.008,.008,.006],[.008,.008,.006]],.003,b)
@I_('i32','Baseball cap','',.44,None,'wood')
def f(): cap_(0,0,0,'#1c3a6a')
def cap_(x,y,z,c,s=1): m=mat(c,.85,bump=.3,bscale=500); lathe([(0,.115),(.04,.11),(.075,.085),(.092,.04),(.093,0)],x,y,z,m,48); [tube([[x+.093*q*math.cos(a),y+.093*q*math.sin(a),z+.117-.117*q**2.6] for q in np.linspace(0,.98,10)],.0012,mat('#0c1a30' if c!='#0c1a30' else '#444'),5) for a in np.arange(6)*1.047]; soft(x,y,z+.112,.014,.014,.008,m,1); a=np.linspace(np.pi+.35,2*np.pi-.35,20); P=np.vstack([np.c_[x+.09*np.cos(a),y+.09*np.sin(a)],np.c_[x+.088*np.cos(a[::-1]),y-.07+.1*np.sin(a[::-1])]]); prism(P,z+.004,z+.01,m,.002)
@I_('i33','Moving box','EZmove',.9,None,'wood')
def f(): m=mat('#a87c4c',.85,noise=.1,nscale=14); box(0,0,0,.5,.42,.38,m,.008); box(0,0,.38,.505,.05,.001,mat('#e06a18',.35),0); text('EZmove',.075,0,-.1,.382,mat('#e06a18',.6),.0004); text('KITCHEN',.05,0,.11,.382,mat('#2a2018',.8),.0004,3)
@I_('i34','Pet food','PetGo',.6,None,'wood')
def f(): soft(-.1,.02,0,.24,.34,.1,mat('#c8781a',.45,noise=.05),.16,ez=.8,nz=.006); box(-.1,.02,.099,.15,.12,.002,mat('#ece6d8',.6),.0); text('PetGo',.05,-.1,.03,.102,mat('#2f6a4a'),.0003); lathe([(0,.012),(.07,.012),(.078,.045),(.088,.045),(.1,0),(0,0)],.13,-.05,0,mat('#3a7a9a',.3,0,.4)); [soft(.13+r_*math.cos(t),-.05+r_*math.sin(t),.014+R.random()*.016,.016,.016,.01,mat('#8a5228',.85),.8,n=8) for r_,t in zip(.062*np.sqrt(R.random(110)),R.random(110)*6.28)]
@I_('i35','Pizza box','',.6,None,'table')
def f(): box(0,0,0,.36,.36,.045,mat('#cdb48c',.8,noise=.06,nscale=20),.004); text('PIZZA',.08,0,.03,.0455,mat('#b8201c',.7),.0003); ring(0,.02,.0455,.14,.002,mat('#b8201c',.7)); 
@I_('i36','Watch','',.22,None,'table')
def f(): st=CL['brown'](); [soft(0,s*.045,0,.02,.075,.006,st,.3) for s in(-1,1)]; cyl(0,0,0,.021,.009,mat('#c8a850',.18,1),48); cyl(0,0,.0088,.0175,.0006,mat('#ecebe4',.3)); [box(.0145*math.cos(a),.0145*math.sin(a),.0094,.003,.0008,.0002,black(),0,rot=math.degrees(a)) for a in np.arange(12)*.5236]; box(.003,.003,.0096,.001,.011,.0002,black(),0,-40); box(-.004,.003,.0097,.0008,.015,.0002,black(),0,55); cyl(.0225,0,.003,.002,.004,mat('#c8a850',.2,1))
# ---- rooms
def RM(id,t,sub,w,h): return reg(id,t,'rooms',w+.9,h+.9,None,sub=sub,px=1100,el=68,sun=3.2)
def room(w,h,fl,wall='#d8d2c4',doorx=None,wins=(),out='lawn',t=.14,H=1.6):
    plane(0,0,-.02,60,60,G[out]()); plane(0,0,.0,w,h,fl); m=mat(wall,.8,noise=.03); top=mat('#3a3a3c',.8)
    def wl(x0,y0,x1,y1,gaps=()):
        L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(y1-y0,x1-x0)); e=[0]+[v for g in sorted(gaps) for v in(g[0]-g[1]/2,g[0]+g[1]/2)]+[L]
        with at(x0,y0,a):
            for i in range(0,len(e),2):
                if e[i+1]-e[i]>.01: box((e[i]+e[i+1])/2,0,0,e[i+1]-e[i],t,H,m,0); box((e[i]+e[i+1])/2,0,H,e[i+1]-e[i],t,.01,top,0)
            for g in gaps:
                if g[2]=='win': box(g[0],0,0,g[1],t,.9,m,0); box(g[0],0,.9,g[1],.02,H-.9,glass('#a8c8d0',.25),0); [box(g[0]+s*(g[1]/2-.02),0,.9,.04,t*.7,H-.88,mat('#e8e8e4',.4),0) for s in(-1,1)]; box(g[0],0,H-.02,g[1],.05,.04,mat('#e8e8e4',.4),0); box(g[0],0,.9,g[1],t+.06,.025,mat('#e8e8e4',.4),.004)
    return wl
def shellroom(w,h,fl,gn=(),gs=(),ge=(),gw=(),**k):
    wl=room(w,h,fl,**k); a=w/2+.07;b=h/2+.07; wl(-a,b,a,b,gn); wl(-a,-b,a,-b,gs); wl(-a,-b,-a,b,gw); wl(a,-b,a,b,ge)
@RM('r01','Trailer interior','Where you start',10.4,3.4)
def f():
    shellroom(10.4,3.4,tex('Planks012',1.2,bright=1.2),gn=((2,1.2,'win'),(7.2,1.4,'win')),gs=((5.3,.9,'door'),(8.6,1.3,'win')),wall='#c8b898',out='dirt'); m=mat('#c8b898',.8); box(-2.2,.9,0,.1,1.7,1.6,m,0); box(-2.2,-1.35,0,.1,.75,1.6,m,0); box(2.9,.75,0,.1,2.0,1.6,m,0)
    bed(1.3,tex('hessian_230',.3,tint='#a8b0a0',bright=1.0,sat=.4),x=-4.0,y=.0,rot=90,frame=wood(.6)); nights(-4.7,1.3); box(-2.55,.9,0,.5,1.3,1.4,wood(.6),.01)
    sofa(1.8,CL['plaid'](),3,x=.6,y=1.15,pil=((.5,'mustard',10),)); persian(1.7,1.1,.6,-.1); box(.6,-.1,.0,.8,.45,.36,wood(.5),.01); item_mug(.5,-.05,.36); tv(1.6,-1.4,180); door(-.35,-1.77,-60)
    counter(1.6,-1.3,1.35,0,sink=True,top='marble_01',cab='#9a7a52'); box(-1.9,-.0,0,.6,.6,1.5,mat('#d8d8d2',.4),.02) if 0 else None
    toilet(4.75,1.15,0); shower(4.65,-1.15); bsink(3.4,-1.4,180); plane(4.05,0,.003,2.2,3.38,tex('square_tiles_02',.6)); potted(2.4,1.3,.7)
@RM('r02','Living room','',6.4,5)
def f():
    shellroom(6.4,5,tex('WoodFloor051',1.4),gn=((3.2,2.6,'win'),),ge=((1.2,.95,'door'),),wall='#dcd8ce'); persian(3.2,2.2,-.2,.1); sofa(2.4,CL['grey'](),3,x=-.2,y=1.35,pil=((-.7,'mustard',12),(.75,'white',-10))); sofa(.98,CL['blue'](),1,d=.9,x=-2.2,y=-.1,rot=90); box(-.2,.05,.3,1.2,.65,.05,wal(.6),.03); [cyl(-.2+sx*.5,.05+sy*.24,0,.022,.31,black()) for sx in(-1,1) for sy in(-1,1)]; item_mug(-.4,.0,.35); box(.1,.1,.35,.27,.2,.025,mat('#2a5a6a',.4),.004,12); tv(-.2,-2.15,180); potted(2.75,1.9,1.1); potted(-2.75,1.95,1); bookshelf(1.6,2.32,0); door(3.26,-1.76,155)
@RM('r03','Kitchen','',5,4.2)
def f():
    shellroom(5,4.2,tex('Tiles074',1.6,rough=.2,bright=.95),gn=((2.6,1.6,'win'),),gs=((1.1,.95,'door'),),wall='#c8d0c4'); counter(1.5,-1.65,1.75,0); counter(1.4,-.2,1.75,0,sink=True); counter(1.3,1.15,1.75,0,hob=True); counter(1.6,-2.15,.6,90)
    with at(2.12,1.72): S['f32']['fn']()
    item_board(-1.7,1.72,.88); item_mug(-2.15,.2,.88); [soda(-2.2,.5),]; 
    with at(.6,-.65): S['f11']['fn']()
    with at(1.29,1.87,0,.91): S['i02']['fn']()
@RM('r04','Bedroom','',5,4.4)
def f(): shellroom(5,4.4,mat('#b0a48e',.95,noise=.12,nscale=60,bump=.7,bscale=150),gw=((2.2,1.6,'win'),),gs=((4.1,.95,'door'),),wall='#b8c4cc'); bed(1.95,CL['white'](),throw=CL['blue'](),x=-.1,y=1.02); nights(-1.45,1.9); nights(1.25,1.9); rug(2.8,1.3,CL['blue'](),-.1,-.35); box(2.15,.6,0,.6,2.0,1.55,mat('#dcd8ce',.45),.01); box(-1.6,-1.9,0,1.3,.48,.8,oak(.6,rot=90),.01); vase(-1.9,-1.9,.8); potted(-2.1,1.9 if 0 else -1.0,.9)
@RM('r05','Bathroom','',3.2,2.8)
def f(): shellroom(3.2,2.8,tex('interior_tiles',1,bright=1.15),gn=((1.7,.8,'win'),),gs=((2.4,.85,'door'),),wall='#c4d4d2'); tub(-1.17,.4); toilet(.55,1.0); bsink(1.32,.2,-90); grid(-.45,.45,-.35,.25,30,30,lambda X,Y:.015+.004*fbm(X,Y,8,1),tex('terry_cloth',.15,sat=.4,bright=1.2))
if __name__=='__main__': main()
