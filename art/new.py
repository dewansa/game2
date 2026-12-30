from home import *
from com import icon,C_,helipad,walk
import nat
# ---------------------------------------------------------------- small street things
GRN='#0f6a3c'
def pole(h=2.6,r=.03,x=0,y=0,m=None): cyl(x,y,0,r,h,m or steel(),20); cyl(x,y,0,.09,.02,steel(),20)
def plate(w,d,c,txt=None,x=0,y=0,z=.02,rot=0,tc='#f2f2ee',ts=None):
    with at(x,y,rot,z):
        P=rr(w,d,min(w,d)*.16); prism(P,0,.012,mat('#eceee9',.35)); prism(rr(w-.03,d-.03,min(w,d)*.13),.012,.0135,mat(c,.35))
        if txt: text(txt,ts or d*.62,0,0,.0136,mat(tc,.4),.0008)
@O_('p70','Street-name sign','Two green blades on a pole, at corners',1.6,None,'pave')
def f():
    pole(3.1)
    for r,z in((0,2.86),(90,2.98)):
        with at(0,0,r): box(0,0,z,1.05,.045,.18,mat(GRN,.35),.006); [box(s*.515,0,z,.012,.05,.18,mat('#eceee9',.35),0) for s in(-1,1)]
    lathe([(0,.05),(.045,.03),(.045,0)],0,0,3.16,steel(),20)
O_('p71','Street-name plate','Blank: the map creator writes the name',1.5,.6,'pave')(lambda:plate(1.25,.26,GRN))
def newsbox(x,y,c,rot=0):
    with at(x,y,rot):
        m=mat(c,.35,0,.6,noise=.05); box(0,0,.12,.46,.40,.92,m,.03); soft(0,.02,.98,.47,.40,.14,m,.25); box(0,-.205,.62,.36,.02,.34,glass('#a8c4cc',.5),.01); box(0,-.19,.64,.32,.012,.28,mat('#e6e3da',.8),0); box(0,-.215,.98,.24,.03,.03,steel(),.008); box(.13,-.12,1.10,.10,.12,.05,steel(),.012); [cyl(a*.17,b*.14,0,.02,.13,black(),12) for a in(-1,1) for b in(-1,1)]
        box(-.07,.03,1.105,.17,.24,.004,mat('#e9e6dd',.85),0,rot=7); [box(-.07+.0*i,.03+.075-i*.03,1.110,.13 if i else .15,.010 if i else .022,.001,mat('#2a2a2a',.8),0,rot=7) for i in range(6)]
O_('p72','Newspaper box','',1.1,None,'pave')(lambda:newsbox(0,0,'#b81e1c'))
O_('p73','Newspaper boxes in a row','',2.3,1.2,'pave')(lambda:[newsbox((i-1.5)*.5,0,c) for i,c in enumerate(('#1f4f9a','#d8a818','#b81e1c','#2a6a48'))])
@O_('p74','Street mailbox','Drop letters here',1.2,None,'pave')
def f():
    m=mat('#1d3f86',.32,0,.7,noise=.04); a=np.linspace(0,np.pi,24); V=np.vstack([np.c_[.255*np.cos(a),0*a+y,.98+.25*np.sin(a)] for y in(-.27,.27)]); n=24; mk(V,[[i,i+1,n+i+1,n+i] for i in range(n-1)]+[list(range(n)),list(range(n,2*n))[::-1]],m,smooth=False); box(0,0,.12,.51,.54,.87,m,.01); [box(a_*.2,b*.2,0,.06,.06,.13,m,.005) for a_ in(-1,1) for b in(-1,1)]
    box(0,-.285,1.0,.36,.03,.14,mat('#16306a',.3,0,.7),.01); tube([[-.13,-.315,1.09],[.13,-.315,1.09]],.012,steel()); box(0,.02,1.228,.20,.13,.004,mat('#eceae4',.5),0); [box(0,.05-i*.03,1.232,.14,.008,.001,mat('#1d3f86',.6),0) for i in range(3)]
@O_('p75','Cluster mailboxes','For apartments and trailer parks',2.0,1.2,'pave')
def f(): m=mat('#a89c84',.4,.4,noise=.05); box(0,0,.35,1.3,.42,1.15,m,.015); box(0,0,1.5,1.36,.5,.05,m,.02); box(0,0,0,.35,.3,.36,mat('#6a6458',.5),.01); slab(0,0,1.6,.8,tex('brushed_concrete',.8),.05); [box(-.52+i*.21,-.22,.5+k*.24,.18,.02,.2,mat('#968a72',.35,.5),.004) for i in range(6) for k in range(4)]
@O_('p76','Bollard','',.7,None,'pave')
def f(): m=mat('#d8a818',.45,noise=.08); lathe([(.085,0),(.085,.86),(.07,.93),(0,.96)],0,0,0,m,40); [ring(0,0,z,.087,.012,mat('#1a1a1b',.5)) for z in(.72,.8)]; cyl(0,0,0,.13,.015,steel())
@O_('p77','Utility box','',1.9,1.5,'grass')
def f(): slab(0,0,1.4,1.0,tex('brushed_concrete',.8),.08); m=smat('#5a7a62','#8a8570',.45,2.5,.5); box(0,0,.08,1.1,.7,1.0,m,.03); box(0,0,1.08,1.16,.76,.04,m,.015); box(0,-.36,.12,.012,.02,.92,black(),0); [box(-.3+i*.055,.18,1.12,.03,.22,.01,black(.8),0) for i in range(11)]; box(.35,-.18,1.122,.16,.12,.002,mat('#d8b020',.5),0)
@O_('p78','Bike rack','',2.4,1.4,'pave')
def f(): m=steel(); [tube(np.c_[0*np.linspace(0,np.pi,20)+x,.30*np.cos(np.linspace(0,np.pi,20)),.45+.36*np.sin(np.linspace(0,np.pi,20))],.024,m,12) for x in(-.8,-.4,0,.4,.8)]; [tube([[-.95,y,.03],[.95,y,.03]],.022,m) for y in(-.3,.3)]; [tube([[x,s*.3,.03],[x,s*.3,.46]],.024,m,12) for x in(-.8,-.4,0,.4,.8) for s in(-1,1)]
def curb(c=None,L=2.0,n=2):
    st=tex('brushed_concrete',.9,bright=1.1,stain=.3,stcol='#6a655a',stscale=2)
    for i in range(n):
        y=(i-(n-1)/2)*L/n; box(0,y,-.05,.16,L/n-.006,.20,st,.018)
        if c: box(-.004,y,-.045,.163,L/n-.008,.1975,smat(c,'#8d877c',.8,5,.6,0,.50,.68),.018)
O_('p79','Curb','2 meters, snaps end to end',1.2,2.2,'asphalt')(lambda:curb())
O_('p80','Red curb','No stopping, fire lane',1.2,2.2,'asphalt')(lambda:curb('#a8201c'))
O_('p81','Yellow curb','Loading zone',1.2,2.2,'asphalt')(lambda:curb('#d0a01c'))
O_('p82','Blue curb','Disabled parking',1.2,2.2,'asphalt')(lambda:curb('#2a5aa0'))
@O_('p83','Curb ramp','Yellow bumps at crossings',2.2,1.9,'pave')
def f(): box(0,0,-.02,1.8,1.4,.035,tex('brushed_concrete',1),.004); m=mat('#d8a41c',.6,noise=.1); box(0,-.35,.0,1.5,.62,.022,m,.003); [cyl(-.70+i*.061,-.62+j*.061,.02,.013,.007,m,10) for i in range(24) for j in range(10)]
@O_('p84','Tree grate','Put a tree on it',1.9,None,'pave')
def f():
    m=mat('#3a3734',.55,.6,noise=.25,nscale=8); plane(0,0,.002,1.5,1.5,mat('#2a1d14',.95,noise=.3)) 
    for k in range(4):
        with at(0,0,k*90): box(0,.735,0,1.5,.05,.03,m,.004); [box(x,.47 if abs(x)<.30 else .40,.0,.022,.50 if abs(x)<.30 else .62,.028,m,.003) for x in np.arange(-.68,.70,.055) if abs(x)<.72-.0 and True] if k%2==0 else None
    ring(0,0,.02,.26,.02,m)
def planter(x,y,w,d,h=.5,fl='#d0507a',m=None): box(x,y,0,w,d,h,m or tex('brushed_concrete',.8),.03); box(x,y,h-.02,w-.12,d-.12,.03,mat('#2a1c12',.95,bump=.6),0); [bush(x+(i-(int(w/.4)-1)/2)*.42,y,.27,flowers=fl if i%2==0 else '#ece6da',z=h-.08,n=900) for i in range(int(w/.4))]
O_('p85','Planter box','',2.4,1.2,'pave')(lambda:planter(0,0,1.8,.55))
@O_('p86','Round flower planter','',1.6,None,'pave')
def f(): lathe([(.32,0),(.52,.5),(.56,.52),(.56,.58),(.49,.58),(.47,.5),(0,.5)],0,0,0,tex('brushed_concrete',.8),56); [bush(.24*math.cos(a),.24*math.sin(a),.22,flowers=c,z=.44,n=900) for a,c in zip(np.arange(5)*1.257,('#e0a020','#c8283a','#ece6da','#8a4ab8','#e06a9a'))]; bush(0,0,.2,z=.5,n=700)
@O_('p87','Recycling bin','',1,None,'pave')
def f(): m=mat('#1f5f9a',.4,noise=.06); lathe([(.24,0),(.27,.85),(.285,.87),(.27,.95),(.10,1.0),(.10,.98),(0,.9)],0,0,0,m,48); ring(0,0,.99,.10,.012,mat('#e8e8e4',.4))
def sidesign(face,w=.6,h=.75,z=1.9): pole(z+h+.02); box(0,-.04,z,w,.014,h,mat('#b8bcc0',.35,.8),.004); box(0,-.05,z+.01,w-.02,.006,h-.02,mat(face,.4),0)
O_('p88','No-parking sign','',1,None,'pave')(lambda:sidesign('#e8e6e0',.32,.46))
O_('p89','Speed-limit sign','',1.1,None,'pave')(lambda:sidesign('#e8e6e0',.6,.75))
O_('p90','Yield sign','',1.2,None,'pave')(lambda:(pole(2.8),box(0,-.045,2.0,.8,.014,.7,mat('#c01c1c',.4),.004)))
@O_('p91','Traffic signal cabinet','',1.6,1.3,'pave')
def f(): slab(0,0,1.0,.8,tex('brushed_concrete',.8),.08); m=mat('#a9adae',.35,.75,noise=.08); box(0,0,.08,.75,.55,1.4,m,.02); box(0,0,1.48,.82,.62,.05,m,.02); box(.2,-.29,.7,.05,.03,.16,black(),.005)
@O_('p92','Sidewalk sandwich board','',1.1,None,'pave')
def f(): 
    for s in(-1,1): 
        V=[[-.3,s*.05,.95],[.3,s*.05,.95],[.3,s*.30,0],[-.3,s*.30,0]]; quad(V,oak(.4)); V=[[-.26,s*.066,.92],[.26,s*.066,.92],[.26,s*.296,.08],[-.26,s*.296,.08]]; quad(V,mat('#1c2422',.7)); tube([[-.3,s*.05,.95],[.3,s*.05,.95]],.014,oak(.4),8)
@O_('p93','Hot dog cart','',2.8,2.4,'pave')
def f(): box(0,-.1,.35,1.4,.75,.6,mat('#c02018',.35,0,.5),.03); box(0,-.1,.95,1.46,.8,.04,steel(),.01); [box(-.45+i*.3,-.1,.99,.26,.45,.02,mat('#8f9396',.25,1),.01) for i in range(3)]; [soft(-.45+(i%3)*.05-.05,-.25+i*.08,1.0,.16,.035,.035,mat('#8a3018',.4),.9) for i in range(5)]; [cyl(.55,-.3+i*.11,.99,.03,.18,mat(c,.35)) for i,c in enumerate(('#c01c14','#e0b010'))]; parasol(-.2,.12,.95,'#c02018','#ece6d8',1.9); [tube([[s*.72,.25,.28],[s*.80,.25,.28]],.27,rubber(),28) for s in(-1,1)]; tube([[.75,-.4,.9],[1.05,-.4,.9],[1.05,.2,.9],[.75,.2,.9]],.018,steel())
@O_('p94','Ice cream cart','',2.6,2.2,'pave')
def f(): box(0,0,.3,1.2,.7,.65,mat('#e8a8b8',.35,0,.5),.05); box(0,0,.95,1.24,.74,.04,mat('#f2f0ea',.3),.015); [(cyl(-.35+i*.35,0,.98,.13,.04,steel()),soft(-.35+i*.35,0,.98,.2,.2,.06,mat(c,.5,bump=.2,bscale=40),1)) for i,c in enumerate(('#f0dcc0','#7a4a30','#e08aa0'))]; parasol(.1,.3,.8,'#e8a8b8','#f6f2ea',1.9); [tube([[s*.62,.2,.25],[s*.7,.2,.25]],.24,rubber(),28) for s in(-1,1)]
@O_('p95','Cafe table with chairs','',2.2,None,'pave')
def f(): cyl(0,0,.70,.36,.03,mat('#dcdad2',.3),56,.008); cyl(0,0,0,.03,.7,black()); cyl(0,0,0,.22,.02,black()); [chair(.62*math.cos(a),.62*math.sin(a),math.degrees(a)-90,black(.4),wal(.5)) for a in(.5,3.64)]; item_mug(.12,.1,.73)
@O_('p96','Water meter cover','',.8,None,'pave')
def f(): box(0,0,-.02,.46,.3,.028,tex('brushed_concrete',.5),.004); box(0,0,-.01,.38,.22,.022,mat('#4a4744',.5,.7,noise=.3,nscale=14),.003); [box(-.15+i*.03,0,.010,.012,.18,.005,mat('#57534f',.5,.7),.001) for i in range(11)]
@O_('p97','Long drain grate','',1.0,2.2,'asphalt')
def f(): m=mat('#4d4a47',.5,.7,noise=.2,nscale=9); box(0,0,-.03,.34,2.0,.035,black(.95),0); [box(s*.16,0,-.02,.03,2.0,.03,m,.003) for s in(-1,1)]; [box(0,-.97+i*.054,-.02,.31,.024,.029,m,.003) for i in range(37)]
@O_('p98','Electric car charger','',1.2,None,'asphalt')
def f(): slab(0,0,.6,.5,tex('brushed_concrete',.8),.1); box(0,.02,.1,.36,.24,1.6,mat('#e8eaea',.3,0,.6),.05); box(0,.02,1.70,.30,.18,.01,mat('#1c8a5a',.2,emit=.5),0); a=np.linspace(0,1,24); tube(np.c_[.2+.16*np.sin(a*3.1),-.1-.25*np.sin(a*3.14),1.2-1.0*np.sin(a*3.0)*.8],.014,black(.5),8)
@O_('p99','Flagpole','',3.2,2,'pave')
def f(): cyl(-1.2,0,0,.05,8,steel()); lathe([(0,.1),(.08,.05),(0,0)],-1.2,0,8,mat('#d8b050',.25,1)); cyl(-1.2,0,0,.3,.12,tex('brushed_concrete',.6)); grid(-1.15,1.1,-.02,.02,120,2,lambda X,Y:7.9+0*X,mat('#6a2a94',.8)); X=np.linspace(-1.15,1.1,60); yy=.16*np.sin((X+1.15)*4.2)*(X+1.15)/2.2; mk(np.vstack([np.c_[X,yy,0*X+7.9],np.c_[X,yy-.22,0*X+6.6]]),[[i,i+1,61+i,60+i] for i in range(59)],mat('#6a2a94',.75),smooth=True)
@O_('p100','Construction fence','',2.9,1.1,'dirt')
def f(): m=mat('#d8701c',.5); tube([[-1.2,0,1.9],[1.2,0,1.9]],.02,steel()); [cyl(s*1.2,0,0,.02,1.95,steel(),12) for s in(-1,1)]; [box(s*1.05,0,0,.22,.62,.12,tex('Concrete034',.6),.03) for s in(-1,1)]; [box(-1.17+i*.13,0,.1,.03,.012,1.75,m,0) for i in range(19)]
@O_('p101','Portable toilet','',1.9,None,'gravel')
def f(): m=mat('#1f6a9a',.45,noise=.05); box(0,0,.1,1.1,1.1,2.0,m,.04); box(0,0,2.1,1.16,1.16,.08,mat('#d8dcdc',.5,trans=.2),.05); soft(0,0,2.14,.95,.95,.12,mat('#e2e5e5',.45),.35); cyl(.38,.38,2.1,.05,.3,mat('#d0d4d4',.5))
@O_('p102','Pothole','',1.6,None,'asphalt')
def f():
    a=np.linspace(0,2*np.pi,40,endpoint=False); q=np.random.default_rng(3)
    for r,z,m in((.46,.002,tex('asphalt_02',.7,bright=.6)),(.38,.003,tex('gravel_floor',.5,bright=.6)),(.24,.004,mat('#1c1916',.25,0,.6))): rr_=r*(1+.10*np.sin(3*a+r*9)+.05*np.sin(7*a)+.03*q.normal(size=40)); prism(np.c_[rr_*np.cos(a)*1.25,rr_*np.sin(a)],-.02,z,m)
@O_('p103','Electric scooter','',1.0,1.6,'pave')
def f(): b=black(.4); box(0,-.05,.12,.15,.72,.05,mat('#2a2d30',.6),.02); [tube([[-.025,y,.1],[.025,y,.1]],.1,rubber(),24) for y in(-.5,.52)]; tube([[0,.45,.15],[0,.36,1.05]],.022,mat('#1f9a6a',.35)); tube([[-.24,.34,1.06],[.24,.34,1.06]],.016,b); box(0,.36,1.06,.08,.06,.03,mat('#101820',.1,0,1),.01); box(0,-.50,.2,.10,.2,.02,mat('#1f9a6a',.35),.01)
@O_('p104','Pile of leaves','',1.8,None,'lawn')
def f(): n=5200; p=R.normal(size=(n,2))*[.32,.27]; z=.22*np.exp(-(p**2).sum(1)/.12); a=R.random(n)*6.28; leaves(np.c_[p,z+.01*R.random(n)],np.c_[np.cos(a),np.sin(a),R.normal(size=n)*.3],R.uniform(.05,.09,n),.05,leafmat(.7,.2),cols=vary('#7a3a10','#d8a030',n,j=.3))
@O_('p105','Trash bags','',1.8,1.4,'pave')
def f(): [(soft(x,y,0,.55*s,.5*s,.42*s,mat('#141416',.25,0,.3),.85,rot=r,nz=.06,nf=7),soft(x,y,.38*s,.1,.1,.12,mat('#141416',.3),.7,nz=.1)) for x,y,s,r in((-.4,.05,1,10),(.2,.12,1.1,50),(.05,-.35,.8,80))]
@O_('p106','Shopping cart return','',2.6,4.2,'asphalt')
def f():
    m=mat('#c8ccd0',.3,.9); [tube([[s*.75,-1.7,0],[s*.75,-1.7,1.0],[s*.75,1.7,1.0],[s*.75,1.7,0]],.03,m) for s in(-1,1)]; tube([[-.75,1.7,1.0],[.75,1.7,1.0]],.03,m)
    for i in range(4):
        with at(0,.9-i*.38): S['p33']['fn']()
# ---------------------------------------------------------------- shop and work furniture
PC=['#c8302a','#e0a020','#2a6ab0','#2f8a4a','#e8e4da','#7a3a8a','#d86a20','#1f3f5f','#d8c8a0','#c84a7a','#3aa0a8','#f0d040']
def goods(w,d,z,pw=.09,pd=.11,h=.2,q=None,fill_=.94,round_=False):
    "rows of products on a shelf board"
    nx=max(1,int(w/pw)); ny=max(1,int(d/pd)); c=None
    for j in range(ny):
        for i in range(nx):
            if i%5==0: c=PC[R.integers(12)]; hh=h*R.uniform(.7,1.1); rd=R.random()<.35
            if R.random()>fill_: continue
            x=(i-(nx-1)/2)*w/nx; y=(j-(ny-1)/2)*d/ny; m=mat(c,.4,0,.3)
            if rd or round_: cyl(x,y,z,min(w/nx,d/ny)*.42,hh,m,14,.004); cyl(x,y,z+hh,min(w/nx,d/ny)*.30,.012,mat('#d8d8d4',.35),12,.002)
            else: box(x,y,z,w/nx*.88,d/ny*.88,hh,m,.004); box(x,y,z+hh,w/nx*.5,d/ny*.45,.001,mat('#f0eee6',.6),0)
def gondola(x=0,y=0,rot=0,L=2.4,d=.9,two=True):
    with at(x,y,rot):
        m=mat('#d6d8d8',.35,.3); box(0,0,0,L,d,.16,m,.01); box(0,0 if two else d/2-.03,.16,L,.05,1.3,m,.005)
        for s in((-1,1) if two else (-1,)):
            for k,(z,dd) in enumerate(((.16,.40),(.55,.32),(.92,.26),(1.22,.20))): 
                yy=s*(.025+dd/2) if two else d/2-.06-dd/2-.0; box(0,yy,z,L,dd,.02,m,.003)
                if k in(0,1,2,3):
                    with at(0,yy,0): goods(L-.06,dd-.02,z+.02,.10,max(.09,dd/ (2 if k<2 else 1)),.22)
F_('f49','Store shelf','ValueMart',3.0,1.6,'pave')(lambda:gondola())
def checkout(x=0,y=0,rot=0):
    with at(x,y,rot): m=mat('#3f6fa8',.4); box(0,0,0,.75,2.4,.85,mat('#dcdcd8',.4),.02); box(0,.35,.85,.55,1.5,.02,mat('#1a1a1c',.6,bump=.1,bscale=200),0); box(0,-.7,.85,.7,.9,.03,steel(),.005); box(.0,-.32,.86,.42,.30,.03,mat('#101214',.1,0,1),.004); box(-.22,-.62,.88,.30,.26,.24,black(.35),.01); box(-.22,-.50,1.10,.28,.02,.18,mat('#3a7ab0',.1,emit=.6),0); box(.2,-1.0,.88,.24,.3,.02,mat('#c8302a',.4),0); [box(.02,.2+i*.3,.87,.16,.12,.14,mat(PC[(i*5+2)%12],.45),.006) for i in range(4)]; box(.42,0,.4,.06,2.3,.05,m,.01)
F_('f50','Checkout','ValueMart',1.8,3,'pave')(lambda:checkout())
def freezer(x=0,y=0,rot=0,L=2.2):
    with at(x,y,rot): m=mat('#e4e6e6',.3,0,.4); box(0,0,0,L,.95,.70,m,.03); box(0,0,.62,L-.12,.80,.02,mat('#c8dce4',.4),0); goods_z=.63; 
    with at(x,y,rot): goods(L-.2,.72,.40,.16,.18,.22); [box(s*(L/2-.03),0,.7,.06,.95,.06,m,.01) for s in(-1,1)]; [box(0,s*.445,.7,L,.06,.06,m,.01) for s in(-1,1)]; box(0,0,.745,L-.1,.84,.01,glass('#b8d4dc',.12),0); box(0,0,.75,.03,.84,.02,steel(),0)
F_('f51','Freezer','ValueMart',2.8,1.6,'pave')(lambda:freezer())
def rackc(x=0,y=0,rot=0,L=1.5):
    with at(x,y,rot): tube([[-L/2,0,1.35],[L/2,0,1.35]],.016,chrome()); [tube([[s*L/2,-.25,.03],[s*L/2,0,.10],[s*L/2,0,1.35]],.016,chrome()) for s in(-1,1)]; [tube([[s*L/2,.25,.03],[s*L/2,0,.10]],.016,chrome()) for s in(-1,1)]; [soft(-L/2+.08+i*(L-.16)/21,R.uniform(-.01,.01),.65,.055,.46,.68,mat(PC[(i//3*7+1)%12],.85,bump=.2,bscale=30),.4,nz=.03,rot=R.uniform(-4,4)) for i in range(22)]
F_('f52','Clothes rack','',2.1,1.1,'pave')(lambda:rackc())
def reception(x=0,y=0,rot=0,c='#e2ded4'):
    with at(x,y,rot): box(0,-.25,0,2.6,.35,1.08,mat(c,.4),.02); box(0,-.25,1.08,2.7,.42,.04,tex('marble_01',.8,rough=.2,coat=.4),.006); box(0,.18,0,2.5,.6,.74,oak(.7,rot=90),.01); box(-.4,.24,.74,.5,.14,.02,black(),.0); box(-.4,.20,.80,.55,.03,.34,black(.3),.008); laptop(.55,.18,.74); ochair(-.4,.85,180); ochair(.6,.9,170); item_mug(.95,.1,.74); vase(1.05,-.25,1.12)
F_('f53','Reception desk','',3.2,2.6,'tile')(lambda:reception())
def hospbed(x=0,y=0,rot=0):
    with at(x,y,rot): fr=mat('#c8ced2',.3,.5); box(0,0,.3,.92,2.05,.12,fr,.03); soft(0,0,.42,.86,1.98,.18,mat('#e8ecec',.8,bump=.1,bscale=30),.12,ez=.4); soft(0,.72,.56,.62,.40,.13,mat('#f4f6f6',.8,bump=.15,bscale=20),.4,nz=.02); grid(-.46,.46,-1.0,.35,60,80,lambda X,Y:.615-.10*np.clip(np.abs(X)-.38,0,1)*3+.012*fbm(X,Y,5,2),mat('#9cc4cc',.85,bump=.25,bscale=14)); [box(s*.50,.25,.55,.03,.9,.28,fr,.012) for s in(-1,1)]; [box(0,s*1.05,.3,.94,.05,.62,mat('#dde2e4',.35),.02) for s in(-1,1)]
def iv(x,y): cyl(x,y,.0,.02,1.9,steel()); [tube([[x,y,.04],[x+.26*math.cos(a),y+.26*math.sin(a),.03]],.014,steel()) for a in np.arange(5)*1.257]; tube([[x-.14,y,1.9],[x+.14,y,1.9]],.01,steel()); soft(x+.12,y,1.6,.11,.05,.24,glass('#d8e8ec',.5),.5)
F_('f54','Hospital bed','',2.0,2.8,'tile')(lambda:(hospbed(),iv(.72,.7)))
def booth(x=0,y=0,rot=0,c='#b01c1c'):
    with at(x,y,rot):
        for s in(-1,1): m=mat(c,.35,0,.4,bump=.03,bscale=60); soft(0,s*.72,.10,1.25,.50,.36,m,.12,ez=.4); soft(0,s*.98,.10,1.25,.16,.95,m,.2,ez=.4); [box(-.5+i*.2,s*.98,1.02,.01,.14,.012,mat('#ece8de',.5),0) for i in range(6)]
        box(0,0,.72,1.2,.66,.04,mat('#e8e6e0',.25,0,.4),.02); tube([[-.6,-.33,.74],[.6,-.33,.74],[.6,.33,.74],[-.6,.33,.74]],.012,chrome(),8,True); cyl(0,0,0,.05,.72,chrome()); [cyl(-.5,k*.07,.76,.022,.09,mat(cc,.35)) for k,cc in((-1,'#e8e4da'),(0,'#a82018'),(1,'#d8a820'))]; [(lathe([(0,.0),(.10,.0),(.13,.018),(.125,.02),(.09,.008),(0,.008)],.12,s*.17,.76,mat('#f2f0ea',.2,0,.5)),soft(.12,s*.17,.77,.13,.11,.05,mat('#b8763a',.8,bump=.4,bscale=60),.9)) for s in(-1,1)]
F_('f55','Diner booth','Diner',2,3,'tile')(lambda:booth())
def dcase(x=0,y=0,rot=0,L=1.8,k='bakery'):
    with at(x,y,rot):
        box(0,0,0,L,.75,.45,mat('#3a2a20',.4) if k=='bakery' else mat('#d8dada',.35),.02); box(0,0,.45,L-.04,.70,.02,mat('#f2efe6',.4,emit=.15),0)
        for j in range(3):
            c=('#b8742e','#d8a860','#7a4422')[j] if k=='bakery' else ('#e8c040','#c8ccd0','#c04050')[j]
            for i in range(int(L/.17)):
                X=-L/2+.13+i*.17; Y=-.22+j*.22
                if k=='bakery': (soft(X,Y,.47,.13,.10,.07,mat(c,.7,noise=.25,nscale=20,bump=.3,bscale=60),.8,rot=R.uniform(-20,20)) if j!=1 else ring(X,Y,.50,.042,.022,mat(['#e88ab0','#6a3a20','#e8dcc0'][i%3],.35,0,.4),24))
                else: ring(X,Y,.48,.025,.006,mat(c,.2,1),20); soft(X,Y+.028,.475,.016,.016,.012,mat('#c8f0ff',.03,0,1),.9,n=10)
        box(0,0,1.12,L,.75,.02,glass('#c8dce0',.10),.005); [box(s*(L/2-.01),0,.47,.012,.75,.66,glass('#c8dce0',.2),0) for s in(-1,1)]; tube([[-L/2,-.375,1.13],[L/2,-.375,1.13]],.012,chrome()); tube([[-L/2,.375,1.13],[L/2,.375,1.13]],.012,chrome())
F_('f56','Bakery display case','',2.4,1.4,'tile')(lambda:dcase())
@F_('f57','Pizza oven','',2.4,2.2,'tile')
def f(): pizzaoven()
def pizzaoven(x=0,y=0,rot=0):
    with at(x,y,rot): lathe([(.95,0),(.98,.8),(.90,1.2),(.60,1.55),(0,1.7)],0,.1,0,tex('red_brick_03',.5),56); cyl(0,.3,1.6,.14,.9,steel()); box(0,-.85,.0,1.1,.5,.85,tex('red_brick_03',.5),.01); box(0,-.85,.85,1.15,.55,.05,tex('marble_01',.6,rough=.25),.01); cyl(.1,-.86,.9,.2,.015,mat('#dca85a',.8,noise=.2,nscale=20)); cyl(.1,-.86,.913,.17,.006,mat('#c8401c',.5,noise=.3,nscale=25)); [cyl(.1+.11*math.cos(a),-.86+.11*math.sin(a),.92,.028,.006,mat('#8a1c14',.5),16) for a in np.arange(5)*1.257]
def treadmill(x=0,y=0,rot=0):
    with at(x,y,rot): b=black(.45); box(0,0,.05,.78,1.8,.14,mat('#3a3d42',.4,.3),.03); box(0,-.1,.19,.50,1.45,.01,mat('#0e0e0f',.8,bump=.1,bscale=200),0); [box(s*.36,-.1,.19,.1,1.45,.02,mat('#8a8e94',.3,.7),.005) for s in(-1,1)]; [tube([[s*.36,.75,.2],[s*.36,.68,1.15],[s*.36,.25,1.10]],.025,b) for s in(-1,1)]; box(0,.70,1.12,.74,.22,.06,b,.02); box(0,.72,1.18,.36,.14,.004,mat('#1a5a8a',.1,emit=.5),0)
F_('f58','Treadmill','Gym',1.4,2.4,'garage')(lambda:treadmill())
def wbench(x=0,y=0,rot=0):
    with at(x,y,rot): soft(0,0,.36,.30,1.25,.1,black(.5),.15); box(0,0,.05,.08,1.2,.32,steel(),.01); [box(s*.55,.5,0,.06,.06,1.05,steel(),.01) for s in(-1,1)]; tube([[-1.05,.5,1.08],[1.05,.5,1.08]],.015,chrome()); [tube([[s*(.80+k*.06),.5,1.08],[s*(.85+k*.06),.5,1.08]],r,rubber(),36) for s in(-1,1) for k,r in((0,.225),(1,.18),(2,.12))]
F_('f59','Weight bench','Gym',2.6,1.8,'garage')(lambda:wbench())
def barber(x=0,y=0,rot=0):
    with at(x,y,rot): cyl(0,0,0,.30,.04,chrome()); cyl(0,0,0,.06,.45,chrome()); m=mat('#1c1c1e',.35,0,.4); soft(0,0,.45,.52,.52,.14,m,.25); soft(0,.28,.5,.50,.14,.65,m,.3); soft(0,.34,1.1,.24,.1,.16,m,.5); [soft(s*.30,.02,.62,.09,.44,.07,m,.5) for s in(-1,1)]; box(0,-.42,.18,.36,.2,.03,chrome(),.01)
F_('f60','Barber chair','Salon',1.4,None,'tile')(lambda:barber())
def sdesk(x=0,y=0,rot=0): 
    with at(x,y,rot): box(0,.18,.68,.65,.48,.03,oak(.5,rot=90),.02); [cyl(a*.27,.18+b*.18,0,.014,.68,steel(),12) for a in(-1,1) for b in(-1,1)]; chair(0,-.28,180,mat('#2a5a9a',.4)); box(-.08,.2,.71,.2,.27,.008,mat(PC[R.integers(12)],.6),0,rot=6)
F_('f61','School desk','School',1.3,1.4,'tile')(lambda:sdesk())
def teller(x=0,y=0,n=3,rot=0):
    with at(x,y,rot): L=n*1.5; box(0,0,0,L,.6,1.05,wal(.8,rot=90,bright=.8),.01); box(0,0,1.05,L+.06,.68,.04,tex('marble_01',.8,rough=.15,coat=.5),.006); box(0,.0,1.09,L,.02,.7,glass('#b8d4d0',.25),0); [(box(-L/2+.75+i*1.5,-.12,1.09,.3,.2,.01,steel(),0),box(-L/2+.75+i*1.5,.18,1.09,.36,.04,.28,black(.3),.008),ochair(-L/2+.75+i*1.5,.80,180)) for i in range(n)]; [box(-L/2+i*1.5,.0,1.09,.03,.55,.55,wal(.5),.004) for i in range(n+1)]
F_('f62','Bank teller counter','El Capitan Bank',5.2,2.4,'tile')(lambda:teller())
def pew(x=0,y=0,rot=0,L=2.6): 
    with at(x,y,rot): w=wal(.8,rot=90); box(0,0,.42,L,.42,.04,w,.01); box(0,-.22,.42,L,.04,.45,w,.01); [box(s*L/2,-.02,0,.05,.52,.95,wal(.6),.02) for s in(-1,1)]
F_('f63','Church pew','Church',3.2,1.1,'oak')(lambda:pew())
def bunk(x=0,y=0,rot=0):
    with at(x,y,rot): box(0,0,.35,.8,1.95,.05,steel(),.01); soft(0,0,.4,.76,1.9,.12,mat('#6a7480',.85,bump=.15,bscale=20),.12,ez=.4); soft(0,.72,.5,.5,.32,.1,mat('#d8d8d2',.85),.4)
def prack(x=0,y=0,rot=0,L=2.7):
    with at(x,y,rot):
        [box(sx*L/2,sy*.5,0,.08,.08,3.2,mat('#1f4f8a',.45,.2),.005) for sx in(-1,1) for sy in(-1,1)]; [box(0,sy*.5,z,L,.05,.12,mat('#d8701c',.45,.2),.005) for sy in(-1,1) for z in(1.4,2.9)]; [pallet(s*.62,0,0,3.02) for s in(-1,1)]
        for s in(-1,1):
            for i in range(3):
                for j in range(2): box(s*.62-.36+i*.36,-.24+j*.48,3.14,.34,.45,.4+.12*((i+j)%2),mat('#a87c4c',.85,noise=.12,nscale=14),.006); box(s*.62-.36+i*.36,-.24+j*.48,3.541+.12*((i+j)%2),.05,.45,.001,mat('#d0b478',.3),0)
F_('f64','Pallet rack','Warehouse',3.4,1.8,'concrete')(lambda:prack())
def lift(x=0,y=0,rot=0): 
    with at(x,y,rot): m=mat('#c01c18',.4,.1); [box(s*1.45,0,0,.32,.42,2.8,m,.02) for s in(-1,1)]; [box(s*1.45,0,0,.5,.9,.03,steel(),.005) for s in(-1,1)]; [box(s*.95,t*.75,.12,.10,1.3,.10,m,.01,rot=s*t*38) for s in(-1,1) for t in(-1,1)]; [cyl(s*.58,t*1.2,.12,.08,.14,rubber()) for s in(-1,1) for t in(-1,1)]
F_('f65','Car lift','Auto repair',4,3.4,'garage')(lambda:lift())
def arcade(x=0,y=0,rot=0,c='#7a2ac0'): 
    with at(x,y,rot): box(0,.1,0,.68,.60,1.75,black(.4),.02); box(0,.1,1.75,.62,.5,.02,mat(c,.2,emit=.8),0); box(0,-.32,.8,.68,.35,.12,mat('#1c1c22',.4),.02); [cyl(-.12+i*.09,-.33+.03*(i%2),.92,.018,.012,lamp(k,.6),14) for i,k in enumerate(('#e02a2a','#e0c020','#2ac060','#2a80e0'))]; cyl(-.22,-.32,.92,.012,.08,black()); soft(-.22,-.32,.99,.04,.04,.04,mat('#e02a2a',.3),1)
F_('f66','Arcade machine','Games',1.3,1.4,'garage')(lambda:arcade())
def cubicle(x=0,y=0,rot=0):
    with at(x,y,rot): g=mat('#8a94a0',.9,bump=.15,bscale=120); box(0,.88,0,1.8,.05,1.3,g,.01); box(-.88,0,0,.05,1.8,1.3,g,.01); box(0,.5,.71,1.7,.7,.03,mat('#dcd9d0',.4),.01); box(0,.66,.74,.6,.18,.02,black(),0); box(0,.70,.82,.62,.04,.36,black(.3),.008); box(0,.677,.84,.58,.003,.32,mat('#3a7ab0',.1,emit=.5),0); box(0,.36,.74,.42,.14,.02,black(.45),.005); soft(.32,.36,.74,.06,.1,.03,black(),.6); ochair(0,-.15,0); item_mug(.6,.5,.74); box(-.6,.5,.74,.21,.3,.03,mat('#f0eee6',.8),.0,rot=8)
F_('f67','Office cubicle','',2.4,None,'tile')(lambda:cubicle())
def lockers(x=0,y=0,rot=0,n=6,c='#3f5f7a'): 
    with at(x,y,rot): [box((i-(n-1)/2)*.32,0,0,.31,.45,1.8,mat(c,.4,.3,noise=.05),.006) for i in range(n)]; [box((i-(n-1)/2)*.32,-.228,1.0,.03,.012,.1,steel(),0) for i in range(n)]
F_('f68','Lockers','',2.5,1.1,'garage')(lambda:lockers())
def kennel(x=0,y=0,rot=0,dog=True):
    with at(x,y,rot): m=steel(); box(0,0,.0,1.2,1.0,.04,mat('#8a9298',.5),.0); [box(0,s*.5,0,1.2,.02,.05,m,0) for s in(-1,1)]; [tube([[-.6+i*.1,-.5,0],[-.6+i*.1,-.5,1.1]],.007,m,6) for i in range(13)]; [tube([[s*.6,-.5,1.1],[s*.6,.5,1.1]],.012,m) for s in(-1,1)]; [tube([[-.6,s*.5,1.1],[.6,s*.5,1.1]],.012,m) for s in(-1,1)]; soft(-.15,.12,.04,.7,.55,.14,mat('#9a7a5a',.9,bump=.3,bscale=40),.7,nz=.03); soft(-.15,.12,.12,.48,.36,.08,mat('#d8ccb4',.9,bump=.3,bscale=40),.8); cyl(.42,-.25,.04,.1,.05,steel()); cyl(.42,-.25,.08,.08,.012,mat('#7ab0c8',.05,0,1))
F_('f69','Pet kennel','PetGo',1.8,1.6,'tile')(lambda:kennel())
def waiting(x=0,y=0,rot=0,n=4,c='#2f6a8a'): 
    with at(x,y,rot): [(soft((i-(n-1)/2)*.58,0,.38,.50,.48,.08,mat(c,.5),.25),soft((i-(n-1)/2)*.58,.24,.45,.50,.08,.45,mat(c,.5),.3)) for i in range(n)]; box(0,0,.32,n*.58,.06,.05,steel(),.01)
F_('f70','Waiting chairs','',2.9,1.2,'tile')(lambda:waiting())
def espresso(x=0,y=0,rot=0,z=.92): 
    with at(x,y,rot,z): box(0,0,0,.75,.5,.42,mat('#c8ccd0',.2,.95),.03); [cyl(-.22+i*.15,.05,.42,.035,.07,mat('#ece8de',.3),20) for i in range(4)]; [box(-.18+i*.36,-.28,.12,.09,.12,.05,black(.4),.02) for i in range(2)]
# ---------------------------------------------------------------- commercial interiors
def CI(id,t,sub,w,h): return RM(id,t,sub,w,h)
VCT=lambda:tex('interior_tiles',1.4,bright=1.05); MRB=lambda:tex('marble_01',1.5,bright=1.1,sat=.4); OAK=lambda:tex('WoodFloor051',1.4); CNC=lambda:tex('concrete_floor_worn_001',2); CPT=lambda c:mat(c,.95,noise=.12,nscale=60,bump=.7,bscale=150)
W1=lambda *x:tuple((a,b,'win') for a,b in x); D1=lambda *x:tuple((a,b,'door') for a,b in x)
@CI('r06','Gas station store','Inside the gas station',9,6)
def f(): shellroom(9,6,VCT(),gs=W1((1.8,2.4),(7.2,2.4))+D1((4.5,1.4)),wall='#d8d8d2',out='pave'); [gondola(x,.3,90,2.4) for x in(-1.9,-.2)]; gondola(-3.0,2.62,0,2.6,.6,False); [box(-.9+i*.95,2.62,0,.93,.7,2.0,mat('#c8ccd0',.3,.5),.02) for i in range(5)]; checkout(3.0,-.6,0); box(4.2,.2,0,.5,3.6,1.0,oak(.6),.01); [goodz(4.2,-1.2+i*.7,1.0) for i in range(5)]; box(-3.9,-.2,0,.6,2.0,.92,mat('#dcd8cc',.4),.01); espresso(-3.9,.3,-90); [cyl(-3.9,-.35-i*.18,.92,.045,.12,mat('#ecebe6',.45)) for i in range(4)]
def goodz(x,y,z):
    with at(x,y): goods(.42,.6,z,.1,.12,.16)
@CI('r07','Supermarket','Inside ValueMart',18,12)
def f():
    shellroom(18,12,VCT(),gs=W1((3,3.6),(15,3.6))+D1((8.2,1.8),(10.4,1.8)),wall='#dcdcd6',out='lot'); [gondola(x,1.2+s*1.35,90,2.6) for x in(-6.4,-4.2,-2.0,.2,2.4) for s in(-1,1)]; [gondola(-7.4+i*2.5,5.6,0,2.4,.6,False) for i in range(5)]; [freezer(4.9+s*0,1.4+s*1.2,90,2.2) for s in(-1,1)]; [checkout(-5.5+i*1.9,-3.4) for i in range(4)]
    for i in range(4):
        for j in range(2): 
            x,y=7.4,-1.4+i*1.5+0*j
            if j==0:
                box(x,y,0,1.6,1.1,.7,tex('Planks021',.7,bright=.9),.02); c=[('#c02a1c','#d8a020'),('#3f8a2a','#e07a1c'),('#e0c030','#8a2a4a'),('#5a9a3a','#c84a2a')][i]
                for q in(0,1): [soft(x-.38+q*.78+R.uniform(-.28,.28),y+R.uniform(-.40,.40),.68+R.uniform(0,.07),.11,.11,.11,mat(c[q],.4,0,.3,noise=.15,nscale=9),1,n=10) for _ in range(46)]
    [S_at('p33',3.6+i*.45,-5.3) for i in range(4)]
def S_at(id,x,y,rot=0,z=0):
    with at(x,y,rot,z): S[id]['fn']()
@CI('r08','Paint shop','Where your vehicles get repainted',12,8)
def f():
    shellroom(12,8,CNC(),gs=D1((3.4,3.4),(9.4,1.2)),wall='#c8ccd0',out='concrete'); box(-2.6,.4,.0,4.4,6.6,.012,mat('#b8bcc0',.6,noise=.1),0); [tube([[s*2.2-2.6,-2.9,2.2],[s*2.2-2.6,3.7,2.2]],.05,mat('#e8e8e4',.4)) for s in(-1,1)]; [box(-2.6+s*1.9,y,1.5,.14,1.2,.05,lamp('#ffffff',1.2),0) for s in(-1,1) for y in(-1.8,.4,2.6)]; car_at('v17',-2.6,.4,0,'#8a1c8a')
    for i,c in enumerate(('#c01818','#e07a10','#e2c414','#2c9a3c','#1c62b4','#6a2a94','#e8e6e0','#1a1a1c')): cyl(3.0+(i%4)*.42,3.4-(i//4)*.42,0,.17,.30,steel()); cyl(3.0+(i%4)*.42,3.4-(i//4)*.42,.29,.155,.012,mat(c,.12,0,1)); soft(1.0+R.uniform(0,1.0),-2.8+i*.35,-.01,.35,.24,.02,mat(c,.3),.95,nz=.2)
    counter(2.2,4.6,-.6,90,top='granite_tile'); lockers(5.2,3.6,0,4); box(5.4,-2.6,0,.8,1.4,1.1,mat('#c02818',.4),.02); [tube(np.c_[2.6+.28*np.cos(t:=np.linspace(0,18,200)),.9+.28*np.sin(t),.03+t*.003],.014,mat('#c02818',.45),6)]
@CI('r09','Hospital ward','You wake up here',12,8)
def f():
    shellroom(12,8,VCT(),gn=W1((2,1.6),(5,1.6),(8,1.6),(10.8,1.2)),gs=D1((6,1.8)),wall='#c4d8d8'); [(hospbed(x,2.7),iv(x+.75,3.4),box(x-.85,3.5,0,.45,.45,.75,mat('#e4e6e4',.35),.02),vase(x-.85,3.5,.75) if i%2 else None,box(x+.72,2.4,.0,.35,.4,1.2,mat('#d8dcde',.35),.02),box(x+.72,2.2,1.2,.32,.04,.24,mat('#1c4a3a',.1,emit=.6),0)) for i,x in enumerate((-4.6,-1.6,1.4,4.4))]
    for x in(-3.1,-.1,2.9): grid(x-.05,x+.05,1.2,3.95,6,120,lambda X,Y:2.0+0*X,mat('#8fb8c0',.8)); tube(np.c_[x+.05*np.sin(np.linspace(0,60,160)),np.linspace(1.2,3.95,160),0*np.linspace(0,1,160)+1.9],.012,mat('#a8ccd0',.8),6)
    reception(-3.8,-2.2,180); waiting(3.6,-3.2,180,5); waiting(5.4,-1.2,-90,3); box(.6,-.5,.0,.5,.9,.9,mat('#e8eaea',.3),.02); [cyl(.6+.1*(i%2),-.8+i*.16,.9,.03,.08,mat(('#e8e4da','#c86a20')[i%2],.4)) for i in range(4)]
@CI('r10','Police station','With two cells',13,8.5)
def f():
    shellroom(13,8.5,VCT(),gn=W1((8,2),(11,2)),gs=D1((4.2,1.8))+W1((9.5,2.4)),wall='#c4ccd6',out='pave'); reception(-2.4,-1.4,180,'#2a3f66'); waiting(-5.3,-3.4,180,3,'#2a3f66')
    for k in(0,1):
        x=-5.0+k*2.8; [tube([[x-1.3+i*.13,1.3,0],[x-1.3+i*.13,1.3,2.0]],.014,mat('#4a4e54',.4,.7),8) for i in range(21)]; box(x+1.36,2.8,0,.12,2.9,1.6,mat('#c4ccd6',.8),0); bunk(x-.85,3.0); toilet(x+.75,3.75,0)
    [cubicle(1.9+i*2.2,1.8) for i in range(2)]; cubicle(1.9,-1.4); cubicle(4.1,-1.4); lockers(5.9,.2,-90,5,'#2a3f66'); box(5.7,-3.2,0,1.2,.5,1.0,mat('#5a6068',.4,.3),.01)
@CI('r11','Fire station','Garage and bunks',15,10)
def f():
    shellroom(15,10,CNC(),gs=D1((4.2,4.4),(11.5,1.2)),gn=W1((11,1.8),(13.6,1.4)),wall='#c8b0a4',out='concrete'); 
    with at(-3.4,-.2): S['v59']['fn']()
    box(1.2,0,0,.14,10,1.6,mat('#c8b0a4',.8),0); lockers(-6.9,2.4,90,8,'#a01c18'); [soft(-6.9,-2.6+i*.35,0,.28,.24,.25,mat('#1a1a1a',.6),.7) for i in range(6)]; ring(.5,3.4,.05,.5,.05,mat('#c9b27a',.8)); ring(.5,3.4,.13,.36,.05,mat('#c9b27a',.8)); [bed(1.0,CL['red'](),x=2.6+i*1.7,y=3.6) for i in range(3)]; dining(4.4,-1.2); counter(2.6,5.6,-4.6,180,sink=True); cyl(1.9,.8,0,.05,2.6,mat('#d8b050',.2,1)); sofa(2.0,CL['black'](),3,x=2.6,y=-4.2,rot=180)
@CI('r12','Bank','Inside El Capitan Bank',12,9)
def f():
    shellroom(12,9,MRB(),gs=D1((6,2.0))+W1((2.4,2),(9.6,2)),wall='#e0d8c4',out='pave'); teller(-1.2,1.2,4); rug(3.0,2.2,CL['red'](),-1.2,-2.6); waiting(-5.2,-2.6,90,3,'#6a2a2a'); box(3.4,3.0,0,.16,3.2,1.6,mat('#b8b0a0',.8),0); m=mat('#a8adb2',.25,.95)
    with at(3.4,3.0): cyl(0,0,.0,.01,.01,m)
    tube([[3.30,3.0,.9],[3.62,3.0,.9]],.85,m,48); [tube([[3.62,3+.55*math.cos(a),.9+.55*math.sin(a)],[3.70,3+.55*math.cos(a),.9+.55*math.sin(a)]],.05,chrome(),12) for a in np.arange(8)*.785]
    for i in range(3):
        for j in range(3): box(5.0+j*.32,3.9-i*.42,0,.3,.38,.16,mat('#d8b040',.25,1),.01); box(5.0+j*.32,3.9-i*.42,.17,.26,.34,.14,mat('#d8b040',.25,1),.01)
    [box(4.6+i*.35,1.9,0,.3,.2,.12*(1+i%3),mat('#7a9a6a',.8),.004) for i in range(4)]; desk2(4.2,-1.2); desk2(4.2,-3.2); potted(-5.4,4.0,1.0); potted(5.5,-4.0,1.0); S_at('p43',-5.4,1.6,90)
def desk2(x,y,rot=0):
    with at(x,y,rot): box(0,0,.71,1.5,.75,.04,wal(.7,rot=90),.01); laptop(-.2,.02,.75,180); ochair(-.1,.75,180); chair(-.35,-.75,180,wal(.5),CL['blue']()); chair(.35,-.75,180,wal(.5),CL['blue']()); item_mug(.5,.1,.75)
@CI('r13','Diner','Inside the diner',14,6)
def f():
    shellroom(14,6,tex('Tiles074',1.5,rough=.15),gs=W1((2,2.4),(5,2.4),(11.6,3))+D1((8.2,1.2)),wall='#d8c8b8',out='pave'); [booth(x,-1.75) for x in(-6.0,-4.2,-2.4,-.6)]; box(-1.6,.95,0,8.4,.6,1.05,mat('#b8bcc0',.25,.8),.02); box(-1.6,.95,1.05,8.5,.7,.05,mat('#c41c1c',.2,0,.8),.02); [S_at('f13',-5.2+i*.9,.2) for i in range(9)]
    counter(2.4,-4.6,2.6,0,sink=True); counter(1.6,-2.4,2.6,0,hob=True); box(-.6,2.6,0,1.4,.7,.9,steel(),.01); [soft(-.95+i*.25,2.55,.9,.12,.12,.03,mat('#7a3a1c',.7,bump=.4,bscale=60),1) for i in range(4)]; [box(.8+i*.85,2.6,0,.8,.7,1.9,mat('#c4c8cc',.28,.85),.02) for i in range(2)]; S_at('f66',6.3,2.3); [booth(5.6,-1.4)]; dcase(3.4,1.0,0,1.2)
@CI('r14','Pizza place','',9.5,7.5)
def f(): shellroom(9.5,7.5,tex('Tiles074',1.5,rough=.2,sat=.6),gs=W1((2.2,2.6),(7.6,2.6))+D1((4.9,1.2)),wall='#e0c8a8',out='pave'); pizzaoven(-3.4,2.4); counter(2.6,-.9,3.35,0); counter(3.6,-1.4,.75,0,top='marble_01',cab='#2f5a3a'); [cyl(-2.6+i*.8,.75,.88,.18,.02,mat('#dca85a',.8,noise=.2,nscale=20)) for i in range(3)]; [cyl(-2.6+i*.8,.75,.90,.15,.006,mat('#c8401c',.5,noise=.3,nscale=25)) for i in range(3)]; [(cyl(x,y,.70,.42,.03,wal(.6),56),cyl(x,y,0,.04,.7,black()),[chair(x+.78*math.cos(a),y+.78*math.sin(a),math.degrees(a)-90,wal(.5)) for a in(.8,2.4,3.9,5.5)]) for x,y in((-3.1,-2.0),(2.9,-2.0),(3.0,.9))]; box(2.4,3.3,0,1.8,.6,1.8,mat('#c4c8cc',.28,.85),.02); potted(4.3,3.3,.8)
@CI('r15','Car showroom','Inside Elite Autos',16,10)
def f():
    shellroom(16,10,MRB(),gs=W1((2.6,4),(13.4,4))+D1((8,2.2)),gw=W1((5,5)),ge=W1((5,5)),wall='#d8dade',out='pave'); [cyl(x,y,0,2.7,.12,mat('#2a2c30',.15,0,1),72) for x,y in((-4.9,1.2),(4.9,1.2))]
    with at(0,0,0,.12): car_at('v05',-4.9,1.2,24); car_at('v06',4.9,1.2,-24)
    reception(0,3.4,180,'#2a2c30'); desk2(-1.4,-2.4); desk2(1.6,-2.4); sofa(2.0,CL['black'](),2,x=-6.2,y=-3.9,rot=180); sofa(2.0,CL['black'](),2,x=6.2,y=-3.9,rot=180); potted(-7.5,4.4,1.2); potted(7.5,4.4,1.2)
@CI('r16','Furniture store','Inside Furnitri',16,10)
def f(): shellroom(16,10,OAK(),gs=W1((3,3.6),(13,3.6))+D1((8,2)),wall='#dcd8cc',out='pave'); sofa(2.3,CL['grey'](),3,x=-6.2,y=3.6); S_at('f08',-6.2,2.0); rug(2.6,1.7,CL['blue'](),-6.2,2.2); sofa(1.6,CL['green'](),2,x=-6.4,y=-1.6,rot=90); S_at('f06',-4.2,-1.4); bed(1.95,CL['white'](),throw=CL['mustard'](),x=-1.4,y=3.2); nights(-2.9,4.1); bed(1.5,CL['blue'](),x=1.6,y=3.2); dining(5.6,3.2); S_at('f11',5.8,-.2); [bookshelf(2.2+i*1.2,-4.6,180) for i in range(1)]; S_at('f28',3.4,4.2); checkout(-1.6,-2.8,90); [S_at('f12',2.0+i*.8,.0) for i in range(3)]; potted(7.3,4.2,1.1); S_at('f03',5.6,-3.0)
@CI('r17','Pet shelter','Inside PetGo',11,7)
def f():
    shellroom(11,7,VCT(),gn=W1((8.6,2)),gs=D1((7.6,1.4))+W1((2.6,2.4)),wall='#c4dccc',out='lawn'); [kennel(-4.6+i*1.5,2.8) for i in range(5)]; [kennel(-4.6+i*1.5,.4,180) for i in range(3)]; reception(3.2,-.4,180,'#2f6a4a'); gondola(4.9,2.2,-90,2.2,.6,False); waiting(-3.4,-3.0,180,4,'#2f6a4a')
    for k,x,y,r in(('k01',-4.7,2.75,40),('k03',-1.6,2.75,-60),('k05',-4.7,.4,200)): 
        if k in S: S_at(k,x,y,r,.12)
    cyl(1.6,-2.6,0,.5,.12,mat('#c84a3a',.6)); potted(5.0,-3.0,.8)
@CI('r18','Warehouse','Inside',18,12)
def f(): shellroom(18,12,CNC(),gs=D1((3.5,3.6),(8.5,3.6),(15.5,1.2)),wall='#b8bcc0',out='concrete'); [prack(-7+i*2.9,y) for i in range(5) for y in(4.9,2.0)]; [prack(-7+i*2.9,-.9) for i in range(3)]; S_at('p59',4.6,-2.2,70); [(pallet(x,y,r),box(x,y,.12,1.0,.85,.8,mat('#a87c4c',.85,noise=.12,nscale=14),.01)) for x,y,r in((1.8,-3.6,8),(3.2,-4.4,-6),(-1.2,-4.4,2))]; desk2(7.4,-3.2); [plane(x,-3.5,.004,.1,4.6,mat('#d8b020',.6)) for x in(-7.4,-3.6)]
@CI('r19','Office','Inside the office tower',15,10)
def f(): shellroom(15,10,CPT('#5a6470'),gn=W1((2.5,3.6),(7.5,3.6),(12.5,3.6)),gs=D1((7.5,1.8)),ge=W1((7,4)),wall='#d8dce0',out='pave'); [cubicle(-6+i*2.0,1.9) for i in range(4)]; [cubicle(-6+i*2.0,-.4,180) for i in range(4)]; box(2.9,2.6,0,.03,4.7,1.6,glass('#a8c8d0',.35),0); box(5.2,2.6,.71,3.2,1.3,.04,wal(1,rot=90),.03); box(5.2,2.6,0,2.0,.5,.7,wal(.6),.02); [ochair(3.9+i*.85,2.6+s*1.05,0 if s<0 else 180) for i in range(4) for s in(-1,1)]; [laptop(4.3+i*1.3,2.25,.75) for i in range(2)]; reception(4.8,-2.6,180); waiting(-5.2,-4.3,180,4,'#3a4a5a'); potted(-7,4.4,1); potted(7,-4.2,1.1); potted(2.2,-4.4,.9)
@CI('r20','Classroom','Inside the school',9.5,7.5)
def f(): shellroom(9.5,7.5,OAK(),ge=W1((2.2,2.4),(5.4,2.4)),gs=D1((1.4,1.0)),wall='#dcd4bc'); [sdesk(-2.9+i*1.45,-2.0+j*1.35) for i in range(5) for j in range(3)]; box(0,3.68,.8,4.6,.05,1.2,mat('#1f4a38',.7),.01); box(0,3.60,.8,4.6,.08,.04,oak(.5),0); box(2.6,2.6,.71,1.5,.7,.04,oak(.7,rot=90),.01); ochair(2.6,3.15,180); laptop(2.4,2.6,.75,180); bookshelf(-4.55,1.8,90); S_at('i02',3.1,2.6,0,.75) if 'i02' in S else None; soft(-3.9,3.0,.8,.3,.3,.3,mat('#2a6ab0',.35,noise=.4,nscale=9),1); cyl(-3.9,3.0,0,.18,.8,wal(.5))
@CI('r21','Motel room','',5.6,6.4)
def f(): shellroom(5.6,6.4,CPT('#7a5a4a'),gs=W1((1.6,1.8))+D1((4.4,.95)),wall='#d8c4a8',out='pave'); box(.7,1.55,0,4.2,.1,1.6,mat('#d8c4a8',.8),0); plane(.0,2.4,.003,5.5,1.55,tex('interior_tiles',1)); toilet(-.2,2.75,0); shower(2.2,2.5); bsink(1.0,2.9,0); [bed(1.35,CL['brown2']() if 'brown2' in CL else CL['red'](),x=-1.75,y=y,rot=90) for y in(.55,-1.35)]; tv(2.4,-.9,-90); S_at('f06',1.7,-2.4,200); nights(-2.5,-.4); S_at('p46',-1.2,-3.65) if 0 else None
@CI('r22','Ferry terminal','',12,7)
def f(): shellroom(12,7,tex('Planks037A',1.3,bright=1.5),gn=W1((3,3),(9,3)),gs=D1((6,2)),wall='#c8dce4',out='water'); [waiting(x,y,r,4,'#1c4a78') for x,y,r in((-3.6,1.0,0),(-3.6,-1.0,180),(-.6,1.0,0),(-.6,-1.0,180))]; teller(3.8,1.6,2); S_at('p42',5.4,-2.6,-90); S_at('p42',5.4,-1.5,-90); ring(-5.6,2.4,.8,.3,.07,mat('#e06a1c',.5)); potted(-5.4,-2.9,.9); [cyl(-5.2,-1.6+i*.35,0,.14,.55,mat(('#8a3a2a','#2a4a6a','#4a4a4a')[i],.6)) for i in range(3)]
@CI('r23','Auto repair shop','Inside',13,8.5)
def f():
    shellroom(13,8.5,CNC(),gs=D1((3.0,3.4),(7.2,3.4),(11.6,1.1)),wall='#c0b8ac',out='concrete'); lift(-3.4,.4); car_at('v20',-3.4,.4,0); lift(.8,.4); car_at('v14',.8,.4,0); [spot(x,y,.5,'#0c0a09',.7,rough=.25) for x,y in((-1.2,-2.6),(2.4,-1.8),(-4.6,-3.0))]; counter(3.0,4.6,3.8,0,top='metal_plate',cab='#a02018'); lockers(5.9,.6,-90,4,'#a02018'); [tire(-5.8,3.4-i*.75) for i in range(3)]; box(2.7,3.7,0,.7,.5,1.1,mat('#c01c18',.35,.1),.02); [box(2.7,3.44,.15+i*.18,.62,.01,.02,steel(),0) for i in range(5)]; S_at('p05',-6.0,-1.6); S_at('p05',-6.0,-2.3); desk2(5.0,-2.4)
    [box(3.5+i*.22,3.75,.9,.04,.24+.05*(i%3),.02,steel(),.004,rot=R.uniform(-30,30)) for i in range(9)]
@CI('r24','Coffee shop','',9,6.5)
def f(): shellroom(9,6.5,OAK(),gs=W1((2.2,2.6),(7.2,2.4))+D1((4.7,1.2)),wall='#d8ccb8',out='pave'); counter(3.4,-1.6,1.2,0,top='marble_01',cab='#2c4a38'); dcase(.95,1.2,0,1.5); espresso(-2.4,1.25,0,.88); counter(4.6,-1.4,2.92,0,sink=True); [cyl(-.6+i*.18,2.95,.88,.05,.12,mat('#ecebe6',.45),24) for i in range(6)]; [(cyl(x,y,.70,.36,.03,wal(.6),48),cyl(x,y,0,.03,.7,black()),[chair(x+.66*math.cos(a),y+.66*math.sin(a),math.degrees(a)-90,oak(.4)) for a in(.3,3.4)],item_mug(x+.1,y,.73)) for x,y in((-3.2,-1.8),(-1.3,-1.8),(2.2,-1.0),(3.4,-2.4))]; sofa(1.6,CL['brown'](),2,x=3.8,y=1.7,rot=-90); S_at('f08',2.6,1.9,90); potted(4.1,2.9,.9); potted(-4.1,-2.9,.8)
@CI('r25','Hotel lobby','Inside the beach hotel',14,10)
def f(): shellroom(14,10,MRB(),gs=W1((3,4),(11,4))+D1((7,2.4)),wall='#e0d4bc',out='pave'); reception(-3.4,3.4,180,'#7a5434'); reception(-.4,3.4,180,'#7a5434'); persian(5,3.4,0,-1.2); [sofa(2.2,CL['linen'](),3,x=x,y=-1.2,rot=r) for x,r in((-3.2,90),(3.2,-90))]; S_at('f08',0,-1.2,90); [box(3.6+i*1.5,4.3,0,1.3,1.2,1.6,mat('#b8963c',.25,.9),.01) for i in range(2)]; [box(3.6+i*1.5,3.68,.05,.02,.02,1.5,black(),0) for i in range(2)]; [potted(x,y,1.3) for x,y in((-6.3,4.3),(6.4,1.8),(-6.3,-4.2),(6.3,-4.2))]; [box(-5.6+i*.5,1.2,0,.38,.26,.62,mat(('#8a3a2a','#2a4a6a')[i%2],.6),.04) for i in range(2)]; grid_piano(4.6,.9) if 0 else None
@CI('r26','Hair salon','Shopping strip',7,6)
def f(): shellroom(7,6,tex('Tiles074',1.2,rough=.15),gs=W1((2,2.6))+D1((5.4,1.2)),wall='#e0ccd0',out='pave'); [(barber(-2.4+i*1.6,1.3),box(-2.4+i*1.6,2.75,.0,1.2,.4,.85,mat('#e8e4e0',.35),.01),box(-2.4+i*1.6,2.95,1.0,.9,.03,.6,mat('#c8d4d8',.03,1),0),[cyl(-2.7+i*1.6+k*.12,2.7,.85,.03,.16,mat(PC[(i*3+k)%12],.35),14) for k in range(4)]) for i in range(4)]; waiting(-2.0,-2.6,180,3,'#8a2f3a'); reception(1.9,-1.6,180,'#8a2f3a'); [spot(-2+i*1.5,.6,.25,'#3a2a1c',.7,rough=.9) for i in range(3)]
@CI('r27','Bookstore','Shopping strip',8,6.5)
def f(): shellroom(8,6.5,OAK(),gs=W1((2,2.6))+D1((6.2,1.2)),wall='#d0d4c4',out='pave'); [bookshelf(-3.3+i*1.12,3.05,0) for i in range(7)]; [bookshelf(-3.8,1.8-i*1.12,90) for i in range(3)]; [(bookshelf(x,.9,0),bookshelf(x,.55,180)) for x in(-1.6,-.45,.9,2.05)]; checkout(2.9,-1.2); S_at('f06',-2.6,-2.2,150); S_at('f28',-3.4,-2.6); box(-.4,-1.6,0,1.3,.8,.7,wal(.7),.02); [box(-.85+(i%5)*.23,-1.75+(i//5)*.3,.7,.17,.24,.03+.03*(i%3),mat(PC[i%12],.6),.003,rot=R.uniform(-8,8)) for i in range(10)]
@CI('r28','Bakery','Shopping strip',7,6)
def f(): shellroom(7,6,tex('interior_tiles',1.2,bright=1.1),gs=W1((2,2.6))+D1((5.4,1.2)),wall='#ead8b8',out='pave'); dcase(-1.6,.2,0,2.4); dcase(.9,.2,0,2.0); counter(2.2,-2.2,2.6,0,top='marble_01'); [box(x,2.55,0,1.1,.8,1.8,steel(),.02) for x in(0,1.2)]; [soft(-2.9+i*.35,2.5,.88,.3,.13,.09,mat('#b8742e',.75,noise=.25,nscale=12,bump=.3,bscale=40),.8,rot=80) for i in range(5)]; box(3.0,1.0,0,.6,2.0,1.6,wal(.7),.01); [soft(3.0,.2+i*.3,1.6,.2,.26,.1,mat('#a86a2a',.75,noise=.2,nscale=12),.9) for i in range(6)]; [(cyl(x,-1.8,.7,.34,.03,oak(.5),48),[chair(x+s*.62,-1.8,-s*90 if 0 else (90 if s<0 else -90),oak(.4)) for s in(-1,1)]) for x in(-2.2,.1)]
@CI('r29','Game arcade','Shopping strip',8,6.5)
def f(): shellroom(8,6.5,CPT('#241c3a'),gs=W1((2,2.6))+D1((6.2,1.2)),wall='#4a3a6a',out='pave'); [arcade(-3.4+i*.95,2.7,0,('#7a2ac0','#2a8ac0','#c02a6a','#c08a2a')[i%4]) for i in range(8)]; [arcade(-3.5,1.2-i*.95,90,('#2ac08a','#c02a6a','#2a5ac0')[i]) for i in range(3)]; m=mat('#12151c',.2,0,.6); box(.2,-.2,.0,1.3,2.5,.78,m,.03); box(.2,-.2,.78,1.1,2.3,.01,mat('#d8e4ec',.1,emit=.25),0); [ring(.2,-.2,.79,.28,.012,mat('#c02a3a',.3)),box(.2,-.2,.79,1.1,.02,.002,mat('#c02a3a',.3),0),cyl(.35,.3,.79,.04,.015,mat('#c02a3a',.3))]; reception(2.4,-.9,-90 if 0 else 180,'#5a3a7a'); S_at('p42',3.5,1.2,-90)
@CI('r30','Gym','Shopping strip',10,7.5)
def f(): shellroom(10,7.5,mat('#2a2c30',.8,noise=.2,nscale=80,bump=.2,bscale=200),gs=W1((2.6,3),(7.0,2.2))+D1((9,1.2)),wall='#c8d0d4',out='pave'); [treadmill(-4.1+i*1.15,2.5) for i in range(5)]; [wbench(-3.4+i*2.5,-.2) for i in range(2)]; box(2.6,3.3,0,2.6,.5,.8,steel(),.02); [(tube([[1.5+i*.28,3.2,.86],[1.5+i*.28,3.45,.86]],.05,rubber(),14)) for i in range(9)]; box(2.9,.2,.0,2.4,2.4,.03,mat('#2a5a9a',.7),.01); [cyl(3.8,-2.4+i*.0,0,.3,.28,mat('#c84a2a',.4),40)]; lockers(4.7,.2,-90,6); [soft(-4.2+i*.7,-2.6,0,.55,.55,.55,mat(PC[(i*3)%12],.35,0,.2),1) for i in range(3)]; box(.4,-2.6,0,.02,1.6,.02,steel(),0) if 0 else None
@CI('r31','Church','Inside',9,16)
def f(): shellroom(9,16,tex('oak_wood_planks',1.4),gw=W1((3,1),(6,1),(9,1),(12,1)),ge=W1((3,1),(6,1),(9,1),(12,1)),gs=D1((4.5,2)),wall='#e4dccc'); [pew(s*2.3,-5.6+i*1.15) for s in(-1,1) for i in range(9)]; rug(1.5,12.5,CL['red'](),0,-1.3,0,False); box(0,6.4,0,8.6,3.0,.2,tex('marble_01',1.2,bright=1.1),.01); box(0,6.5,.2,2.0,.8,.85,tex('marble_01',.8,bright=1.15),.02); box(0,6.5,1.05,2.05,.5,.012,mat('#f0ece2',.9),0); [cyl(s*.8,6.5,1.06,.025,.25,mat('#f0e8d0',.6)) for s in(-1,1)]; box(-2.6,5.6,.2,.6,.5,1.0,wal(.5),.02); [vase(s*3.4,6.8,.2,'#d8b050') for s in(-1,1)]
@CI('r32','Moving depot office','Inside EZmove',9,6.5)
def f(): shellroom(9,6.5,CNC(),gs=W1((2,2.6))+D1((5.2,1.6)),wall='#e8d0b8',out='pave'); reception(-1.8,.6,180,'#e06a18'); waiting(-3.0,-2.8,180,3,'#e06a18'); [box(1.8+(i%4)*.62,2.7-(i//4)*.62,0,.55,.5,.4+.15*(i%3),mat('#a87c4c',.85,noise=.12,nscale=14),.008,rot=R.uniform(-5,5)) for i in range(12)]; [box(1.8+(i%4)*.62,2.7-(i//4)*.62,.401+.15*(i%3),.05,.5,.001,mat('#e06a18',.35),0) for i in range(12)]; gondola(4.1,-.9,-90,2.2,.6,False); lockers(-3.3,2.95,0,6,'#e06a18'); potted(-4.1,-.2,.8)
# ---------------------------------------------------------------- empty homes: outer walls, windows and a front door, nothing inside
from plans import PLAN
def shell_home(P,fl,wall='#d8d2c4',t=.18,H=1.5,win=True):
    P=[np.array(p,float) for p in P]; A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); P=P if A>0 else P[::-1]; n=len(P)
    mk([[*p,.0] for p in P],[list(range(n))],fl); m=mat(wall,.8,noise=.03); top=mat('#3a3a3c',.8); wh=mat('#e8e8e4',.4); front=min(range(n),key=lambda i:(round((P[i][1]+P[(i+1)%n][1])/2,1),-abs(P[i][0]-P[(i+1)%n][0])) if abs(P[i][1]-P[(i+1)%n][1])<.05 and np.hypot(*(P[(i+1)%n]-P[i]))>1.6 else (99,0))
    for i in range(n):
        a,b=P[i],P[(i+1)%n]; L=float(np.hypot(*(b-a))); ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); g=[]
        if win and L>2.4:
            k=max(1,int(L/3.4)); g=[(L*(j+.5)/k,min(1.5,L/k*.5),'win') for j in range(k)]
        if i==front: g=[q for q in g if abs(q[0]-L/2)>1.3]+[(L/2,1.0,'door')]
        g.sort(); e=[0]+[v for q in g for v in(q[0]-q[1]/2,q[0]+q[1]/2)]+[L]
        with at(a[0],a[1],ang):
            for j in range(0,len(e),2): x0=e[j]-(t if j==0 else 0)*0; box((e[j]+e[j+1])/2,t/2,0,e[j+1]-e[j],t,H,m,0); box((e[j]+e[j+1])/2,t/2,H,e[j+1]-e[j],t,.01,top,0)
            for q in g:
                if q[2]=='win': box(q[0],t/2,0,q[1],t,.8,m,0); box(q[0],t/2,.8,q[1],.02,H-.8,glass('#a8c8d0',.25),0); [box(q[0]+s*(q[1]/2-.02),t/2,.8,.04,t*.7,H-.78,wh,0) for s in(-1,1)]; box(q[0],t/2,.8,q[1],t+.06,.025,wh,.004); box(q[0],t/2,H-.02,q[1],.05,.04,wh,0)
                else: box(q[0]-q[1]/2+.35,t+.36,0,.04,.92,H-.05,wal(.6),.004,rot=-38) ; box(q[0],t/2,.001,q[1],t,.02,wal(.5),0)
FL={'oak':lambda:tex('WoodFloor051',1.4),'dark':lambda:tex('Planks012',1.2),'marble':lambda:tex('marble_01',1.5,bright=1.1,sat=.4),'herr':lambda:tex('herringbone_parquet',1.2),'clay':lambda:tex('patio_tiles',1.2,tint='#e0b898'),'conc':lambda:tex('concrete_floor_worn_001',2)}
for i,(k,t,f,o) in enumerate((('h01','Old trailer','dark','dirt'),('h02','Double-wide home','oak','lawn'),('h03','Beach cottage','oak','sand'),('h04','Bungalow','oak','lawn'),('h05','Ranch house','oak','lawn'),('h06','Two-story family house','oak','lawn'),('h07','Farmhouse','dark','lawn'),('h08','Victorian house','dark','lawn'),('h09','Spanish villa','clay','lawn'),('h10','Modern house','herr','lawn'),('h12','Glass beach house','herr','sand'),('h13','Classic mansion','marble','lawn'),('h14','Modern mansion','marble','lawn'),('h16','Penthouse','herr','pave'),('v44','Northstar RV','dark','asphalt'),('v45','Pinnacle RV','dark','asphalt'),('v60','RV semi trailer','oak','concrete'))):
    P=PLAN[k]; X=[p[0] for p in P]; Y=[p[1] for p in P]; w=max(X)-min(X); h=max(Y)-min(Y)
    def fn(P=P,f=f,o=o,rv=k[0]=='v'): _plane_(0,0,-.03,90,90,G[o]()); shell_home(P,FL[f](),t=.10 if rv else .18,H=1.3 if rv else 1.5)
    reg(f'r{40+i}',t,'floorplans',w+1.4,h+1.4,None,sub='Empty: add your own inner walls and items',px=1200,el=68,sun=3.2,cx=(max(X)+min(X))/2,cy=(max(Y)+min(Y))/2,land=False)(fn)
def _plane_(*a): return plane(*a)
# ---------------------------------------------------------------- city buildings without an inside
def NB(id,t,w,h,g='pave',sub='No inside'): return C_(id,t,sub,w,h,g)
BRK=lambda **k:tex('red_brick_03',1,**k)
@NB('c27','Brick apartment block',34,22)
def f(): flat(0,0,30,15,17,BT(),wall=BRK(),par=.7,cop='#a39a8c'); flat(-9,2,4,3.4,19.6,BT(),wall=BRK(),par=.25,cop='#a39a8c'); flat(9,2,4,3.4,19.6,BT(),wall=BRK(),par=.25,cop='#a39a8c'); [ac(x,-3.4,17,1.3,1.8,2) for x in(-12,-4,3,12)]; [vent(x,y,17,.14) for x,y in((-2,4),(4.4,3),(-6,-1),(6.4,-2))]; [dish(x,5.6,17,.42,a) for x,a in((-13,20),(-12,50),(13,30))]; [box(-12+i*4.8,-8.1,z,2.8,1.1,.12,steel(),.01) for i in range(6) for z in(6,12)]; [turb(x,0,17) for x in(-3,3)]
@NB('c28','Modern condo tower',30,30)
def f():
    g=mat('#20303a',.1,.3,1); flat(0,0,24,24,6,WH(),wall=g,par=.4,cop='#e2e0da'); flat(0,1,17,17,48,WH(),wall=g,par=.9,cop='#e2e0da'); flat(0,2,7,6,51,BT(),wall=mat('#c8c6c0',.5),par=.3,cop='#e2e0da'); 
    for s in(-1,1): [box(s*9.4,1-6+i*4,40-.0*i,1.9,3.0,.15,mat('#dedcd6',.5),.03) for i in range(4)]
    solar(-5.6,-4.4,48,4,2,tilt=6); solar(4.6,-4.4,48,4,2,tilt=6); ac(-2,3.2,51.0,1.2,1.8,2); pool(0,-9.7,8,2.6) if 0 else None; [bush(x,-10.4,.7,z=6) for x in(-9,-6,-3,3,6,9)]; [bush(s*10.6,y,.6,z=6) for s in(-1,1) for y in(-6,-2,2,6)]; planks(0,-9.4,4,1.8,6.1,s=.8)
@NB('c29','Duplex house',18,17,'lawn')
def f(): m=tex('grey_roof_01',1.1,tint='#a89c98',bright=1.35); hip(0,1.5,14,9,5.4,2.2,m); [gable(s*4.4,-3.4,3.6,3.6,3.0,1.1,m,rot=90,ov=.3) for s in(-1,1)]; box(0,1.5,5,.12,9.6,2.72,mat('#d8d4c8',.7),.01) if 0 else None; [vent(x,3.4,6.8) for x in(-3,3)]; [front(s*4.4,-8.4,-5.4) for s in(-1,1)]; [bush(x,-4.2,.5) for x in(-1.4,0,1.4)]; [slab(s*7.6,-5,2.6,6.6,tex('Concrete034',1.5,bright=.8)) for s in(-1,1)]
@NB('c30','Small brick office',22,18)
def f(): flat(0,1,17,12,8,WH(),wall=BRK(),par=.6,cop='#b5ada0'); ac(-4,2.4,8,1.5,2.2,2); ac(1.4,2.4,8,1.5,2.2,2); hatch(6.4,5,8); skyl(4.4,-1.4,8,1.6,1.6); vent(-6.6,-2,8); box(0,-5.6,3,3.4,1.3,.18,mat('#3a3c40',.4),.03); [bush(x,-6.2,.5) for x in(-6.4,-5,5,6.4)]
@NB('c31','Glass office block',34,24)
def f(): g=mat('#18303c',.08,.4,1); flat(-5,0,20,18,22,WH(),wall=g,par=.7,cop='#b0b6ba'); flat(10,-1,12,14,14,GR(),wall=g,par=.6,cop='#b0b6ba'); flat(-5,2,9,6,24.6,BT(),wall=mat('#8d9295',.5,.4),par=.3,cop='#b0b6ba'); [fan(x,2,24.7,1.0) for x in(-7.4,-5,-2.6)]; duct(-12,-5,1,-5,22,.6); solar(10,-1,14,6,3,tilt=6); hatch(2.6,6.6,22)
@NB('c32','Downtown hotel tower',30,30)
def f(): st=tex('white_stucco',1,tint='#dcc8a8'); flat(0,0,26,24,8,GR(),wall=st,par=.6,cop='#cfc0a2'); flat(0,2,20,13,52,WH(),wall=st,par=1.0,cop='#cfc0a2'); flat(0,2,9,6,55,BT(),wall=st,par=.4,cop='#cfc0a2'); [ac(s*7,2,52,1.5,3,3) for s in(-1,1)]; pool(0,-8.4,0,0,pts=[[-6,-1.6],[6,-1.6],[6,1.6],[-6,1.6]]) if 0 else None; [bush(x,-9.6,.8,z=8) for x in(-10,-7,7,10)]; helipad(0,2,55,2.8) if 0 else None; dish(5.6,6.8,52,.7); tube([[-8,7,52],[-8,7,60]],.07,steel())
@NB('c33','Factory',46,32,'concrete')
def f():
    m=tex('corrugated_iron_02',1.6,bright=1.15); wl=BRK(bright=.85)
    for i in range(5): x=-14.4+i*7.2; box(x,3,0,7.2,20,8,wl,0); slope([[x-3.6,-7,8.0],[x+1.2,-7,10.6],[x+1.2,13,10.6],[x-3.6,13,8.0]][::1],m,(0,1)); slope([[x+1.2,-7,10.6],[x+3.6,-7,8.0],[x+3.6,13,8.0],[x+1.2,13,10.6]],mat('#a8c0c8',.15,0,.6),(0,1),.05); [box(x+2.4,-7+k*2.5,9.3,.0+2.9,.07,.06,mat('#5a5e60',.5,.4),0,0) for k in range(1,8)] if 0 else None
    [(lathe([(1.1,0),(.85,20),(.95,20.1),(.95,20.6),(.7,20.6),(.7,19)],x,-10.6,0,wl,40),cyl(x,-10.6,18.9,.7,.05,black(.95))) for x in(-13,-8.6)]; flat(8,-10.8,18,6,5,BT(),wall=wl,par=.4,cop='#a39a8c'); [turb(2+i*4,-10.8,5) for i in range(3)]; [cyl(20.6,y,0,1.7,6,mat('#c2c6c8',.35,.7,noise=.08),56) for y in(8,3)]; [ring(20.6,y,6,1.6,.05,steel()) for y in(8,3)]
@NB('c34','Storage units',40,28,'asphalt')
def f():
    m=tex('box_profile_metal_sheet',1.6,bright=1.5,sat=.1)
    for y in(9,0,-9): gable(0,y,34,6.4,2.9,.5,m,ov=.12,walls=mat('#d8d4c8',.6),capm=mat('#a8acae',.4,.5),gut=False); [box(-15.6+i*3.12,y+s*3.24,.1,2.5,.06,2.4,mat('#c8641c',.5),.0) for i in range(11) for s in(-1,1)]
@NB('c35','Parking garage',38,30,'pave')
def f():
    flat(0,0,34,25,12,tex('concrete_floor_worn_001',2.4),wall=tex('brushed_concrete',1.5),par=1.0,cop='#b8b4aa'); ln=smat('#d8d8d2','#77756f',.6,3,.7,lo=.45,hi=.62); [box(-13+i*2.6,s*8.9,12.0,.11,5.2,.012,ln,0) for i in range(11) for s in(-1,1)]; [box(-13+i*2.6,s*1.1,12.0,.11,4.4*.5+2,.012,ln,0) for i in range(11) for s in(0,)]
    [S_at_car(id,-11.7+i*2.6,y,r,12) for id,i,y,r in(('v16',0,8.9,0),('v29',2,8.9,180),('v17',3,8.9,0),('v35',7,8.9,0),('v22',1,-8.9,180),('v20',5,-8.9,0),('v30',6,-8.9,180),('v11',9,-8.9,0))]; flat(14.6,0,4,5,15,BT(),wall=tex('brushed_concrete',1.5),par=.3,cop='#b8b4aa'); icon('local_parking',-13.4,0,12.0,1.7,'#1d5aa6'); [cyl(x,0,12,.08,4,steel()) for x in(-6,4)]
def S_at_car(id,x,y,r,z):
    t,s,k=V[id]; k=dict(k); k.pop('rack',None); k['g']=.014
    with at(x,y,r,z): car(**k); roofkit(id)
@NB('c36','Library',30,22,'lawn')
def f(): st=tex('white_stucco',1,tint='#e0d8c4'); flat(0,1,24,14,9,WH(),wall=st,par=.8,cop='#d4c8b0',pw=.5); lathe([(0,3.4),(1.6,3.0),(3.0,1.8),(3.7,.3),(3.9,0)],0,2,9,mat('#6a9a88',.5,.35,noise=.2,nscale=1.5),64); lathe([(0,.8),(.3,.6),(.35,0)],0,2,12.3,mat('#d8b050',.25,1)); gable(0,-7,9,3,7.6,1.4,mat('#d4c8b0',.7,noise=.1),ov=.2,gut=False); [cyl(x,-8.8,0,.34,7,st) for x in(-3.6,-1.2,1.2,3.6)]; icon('local_library',-8,2,9,1.7,'#3a6a5a'); ac(8,4,9,1.4,2,2); front(0,-11,-9.0,3); [hedge(s*8,-8,8,.8,.8) for s in(-1,1)]
@NB('c37','City hall',44,32,'lawn')
def f(): st=tex('white_stucco',1,tint='#e8e0cc'); hip(0,4,34,13,10,2.6,tex('roof_slates_02',1.2,bright=1.05),walls=st,capm=mat('#7a7d80',.5,.6)); [flat(s*14,1,8,18,10.6,WH(),wall=st,par=.8,cop='#d8ceb8') for s in(-1,1)]; box(0,4,10,7,7,5,st,.05); lathe([(0,4),(1.4,3.6),(2.5,2.4),(3.0,.6),(3.1,0)],0,4,15,mat('#c8a040',.3,.9,noise=.1,nscale=2),64); cyl(0,4,18.9,.3,1.4,st); tube([[0,4,20],[0,4,23]],.05,steel()); gable(0,-4.2,12,5,9,1.8,mat('#d8ceb8',.7,noise=.1),ov=.3,gut=False); [cyl(x,-6.9,0,.4,8.6,st) for x in np.linspace(-5,5,6)]; [box(0,-7.6-i*.45,0,14,.47,.8-i*.2,tex('brushed_concrete',1,bright=1.2),.01) for i in range(4)]; icon('account_balance',-14,1,10.6,2.0,'#4a5a78'); front(0,-15.6,-9.4,4); fountain(-9.4,-11.6,1.8); fountain(9.4,-11.6,1.8)
@NB('c38','Cinema',32,28)
def f(): flat(0,3,26,18,11,WH(),wall=mat('#5a1c2c',.6),par=.7,cop='#7a2a3a'); box(0,-7,4.6,16,3,.7,mat('#1c1c20',.4),.05); [cyl(-7.6+i*.8,-8.3,5.3,.07,.05,lamp('#ffe0a0',1.5),12) for i in range(20)]; [cyl(s*7.8,-8.3+i*.8,5.3,.07,.05,lamp('#ffe0a0',1.5),12) for s in(-1,1) for i in range(4)]; roofstuff(0,5,20,10,11,4); icon('movie',0,-2.6,11,2.0,'#8a2438')
@NB('c39','Museum',40,30)
def f(): c=tex('brushed_concrete',1.6,bright=1.25); flat(-6,2,20,18,10,WH(),wall=c,par=.5,cop='#dcd8ce'); flat(9,-2,14,14,14,WH(),wall=c,par=.5,cop='#dcd8ce'); [box(-14.4+i*2.4,2,10.0,.9,15,.35,mat('#9fb8c0',.06,0,1),.03) for i in range(8)]; box(9,-2,14.05,6,6,1.4,mat('#8fb0ba',.05,.1,1),.05); [box(6.2+i*1.4,-2,15.45,.08,6,.04,mat('#e0e2e2',.4),0) for i in range(5)]; icon('museum',9,3.0,14,1.3,'#4a4a58'); [soft(-13+i*4,-10.6,0,1.2,.8,1.1,mat('#8a5a3a',.4,.9),1,nz=.12) for i in range(3)]
@NB('c40','Corner shop with flats',18,18)
def f(): w=tex('white_stucco',1,tint='#d8a888'); flat(0,1,13,12,11,BT(),wall=w,par=.7,cop='#c8b8a0'); ac(-3.4,3,11,1.2,1.2,1); hatch(3.8,4.4,11); [vent(x,1,11) for x in(0,1.6)]; [quad([[-6.5+i,-5.05,3.4],[-5.5+i,-5.05,3.4],[-5.5+i,-6.5,2.7],[-6.5+i,-6.5,2.7]],mat('#2a5a7a' if i%2 else '#eae4d6',.85)) for i in range(13)]; dish(-5,5.4,11,.4); [bush(x,6,.28,z=11.1) for x in(1,2,3)]
@NB('c41','Small white house',13,14,'lawn')
def f(): m=tex('roof_slates_02',1.1,tint='#a8a8b4',bright=1.3); gable(0,1.2,9,8,3,2.2,m); gable(-2.0,-3.0,3.0,3.4,2.8,1.1,m,rot=90,ov=.3); chimney(3,2.4,4.4,1); front(-2,-7,-4.8); [bush(x,-3.4,.45,flowers='#e8e0ea') for x in(1,2.1,3.2)]
@NB('c42','Small green house',14,14,'lawn')
def f(): m=tex('grey_roof_01',1.1,tint='#8a7a70',bright=1.25); hip(0,1.2,10,8,3,2.0,m); slope([[-3,-4.8,2.6],[2,-4.8,2.6],[2,-3,3.0],[-3,-3,3.0]],m,(1,0)); planks(-.5,-4,5,1.8,.4,s=.8); vent(2,3.2,4.1); front(-.5,-7,-5); hedge(-5.6,-6,2,.6,.8); hedge(4.4,-6,4,.6,.8); ac(5.8,2,0,.9,.9,1)
@NB('c43','Small brown house',14,15,'lawn')
def f(): m=tex('roof_slates_02',1.1,tint='#b89878',bright=1.35); gable(0,1.4,8.4,9,3.2,2.6,m,rot=90); gable(3.6,-1.4,5.2,4.6,2.9,1.4,m,rot=90,ov=.3) ; chimney(-3.2,3,4.4,1.4); slab(3.6,-5.8,3,3.4,tex('Concrete034',1.5,bright=.8)); front(-1.4,-7.5,-3.4); [bush(x,-4,.45) for x in(-3.6,-2.6)]
@NB('c44','Row of old townhomes',30,16,'pave')
def f():
    for i,(c,h) in enumerate((('#c87a5a',10),('#d8c8a0',11),('#7a9aa8',10.4),('#b85a4a',11.4),('#d8b878',10.2),('#8aa88a',10.8))): x=-12.5+i*5; flat(x,1,5,11,h,(BT,WH,GR)[i%3](),wall=tex('white_stucco',1,tint=c),par=.7,cop=c); skyl(x+.8,2.8,h,.9,1.2); chimney(x-1.8,4.2,h,1.2,.8,.6); vent(x,-1.4,h,.1); [box(x-1.1,-4.8-j*.32,0,1.4,.34,.9-j*.22,tex('brushed_concrete',.8),.01) for j in range(4)]; bush(x+1.4,-5.4,.4)
@NB('c45','Water tower',12,12,'grass')
def f(): m=mat('#b8ccd0',.35,.2,noise=.05); [tube([[4.4*math.cos(a),4.4*math.sin(a),0],[3.0*math.cos(a),3.0*math.sin(a),24]],.16,m,14) for a in np.arange(6)*1.047]; lathe([(0,8.2),(1.2,7.8),(3.4,5.8),(4.2,3.4),(4.2,1.6),(3.2,.2),(0,-.6)],0,0,23,m,72); ring(0,0,25.2,4.5,.05,steel()); ring(0,0,24.3,4.5,.09,m); cyl(0,0,31.0,.4,.5,m); cyl(0,0,0,.6,23,m)
@NB('c46','Gas utility building',14,12,'gravel')
def f(): flat(-1,1,8,6,4,BT(),wall=tex('concrete_wall_008',1),par=.4,cop='#a8a49a'); ac(-2.4,1.4,4,1.2,1.6,1); [tube([[4.6,y,.5],[4.6,y,1.0],[6,y,1.0]],.12,mat('#d8a818',.45),16) for y in(-2,0,2)]; tube([[4.6,-3.4,.5],[4.6,3.4,.5]],.18,mat('#d8a818',.45),18)
PLAN.update({k:__import__('plans').u(*v) for k,v in dict(c27=[(0,0,30,15)],c28=[(0,0,24,24)],c29=[(0,1.5,14,9)],c30=[(0,1,17,12)],c31=[(-5,0,20,18),(10,-1,12,14)],c32=[(0,0,26,24)],c35=[(0,0,34,25)],c36=[(0,1,24,14)],c37=[(0,4,34,13),(-14,1,8,18),(14,1,8,18)],c38=[(0,3,26,18)],c39=[(-6,2,20,18),(9,-2,14,14)],c40=[(0,1,13,12)],c41=[(0,1.2,9,8)],c42=[(0,1.2,10,8)],c43=[(0,1.4,9,8.4)],c44=[(0,1,30,11)]).items()})
if __name__=='__main__': main()
