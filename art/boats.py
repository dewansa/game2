from veh2 import *
def outline(L,W,sb=.45,p=2.0,st=.92,n=40,ox=0,oy=0,k=1.0):
    s=np.linspace(0,1,n); w=np.where(s<sb,st+(1-st)*np.sin(np.clip(s/sb,0,1)*np.pi/2),(1-np.clip((s-sb)/(1-sb),0,1)**p)**.82)*W/2
    y=(s-.5)*L; R_=np.c_[w,y]; Lf=np.c_[-w,y][::-1]; return np.vstack([R_,Lf[1:]])*k+[ox,oy]
def inset(P,d):
    P=np.array(P); T=np.roll(P,-1,0)-np.roll(P,1,0); N=np.c_[-T[:,1],T[:,0]]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; Q=P+N*d; Q[:,0]=np.where(P[:,0]>=0,np.maximum(Q[:,0],0),np.minimum(Q[:,0],0)); return Q
def shell(O,I,zg,zf,m,mf,zb=-.1):
    n=len(O); V=np.vstack([np.c_[O*[.93,.985],np.full(n,zb)],np.c_[O,np.full(n,zg-.05)],np.c_[inset(O,.03),np.full(n,zg)],np.c_[inset(I,-.03),np.full(n,zg)],np.c_[I,np.full(n,zg-.05)],np.c_[I,np.full(n,zf)]])
    F=np.concatenate([np.stack([k*n+np.arange(n),k*n+(np.arange(n)+1)%n,(k+1)*n+(np.arange(n)+1)%n,(k+1)*n+np.arange(n)],-1) for k in range(5)]); o=mk(V,F,m,smooth=True); o.modifiers.new('e','EDGE_SPLIT').split_angle=.9
    mk(np.c_[I,np.full(n,zf)],[list(range(n))],mf); return o
def gel(c='#eeeeea',r=.22): return mat(c,r,0,.8)
teak=lambda:tex('Planks012',.7,tint='#d8a878',bright=1.9,rough=.55)
def seat(x,y,z,w=.55,d=.5,c='#e4ddd0',back=-1,h=.4):
    m=mat(c,.55,bump=.08); soft(x,y,z,w,d,.22,m,.25); 
    if back: soft(x,y+back*d*.48,z+.1,w,.17,h,m,.3)
def outboard(x,y,z=.55,c='#15161a',s=1): soft(x,y,z,.42*s,.68*s,.5*s,mat(c,.2,0,1),.45); box(x,y+.34*s,z-.1,.3*s,.16,.25,black(),.03); box(x,y-.1*s,z+.49*s,.2*s,.3*s,.012,mat('#c8ccd0',.3,.6),.004)
def wheel(x,y,z,r=.18): ring(x,y,z,r,.014,black(.4)); [box(x,y,z-.01,2*r,.025,.02,steel(),.004,rot=a) for a in(0,60,120)]
def shield(L_pts,z0,h,tilt=.25,c='#22333a'):
    P=np.array(L_pts,float); n=len(P); c0=P.mean(0); Q=P-np.array([0,tilt]); V=np.vstack([np.c_[P,np.full(n,z0)],np.c_[Q,np.full(n,z0+h)]]); mk(V,[[i,i+1,n+i+1,n+i] for i in range(n-1)],glass(c,.55),smooth=True); tube(np.c_[Q,np.full(n,z0+h)],.012,steel(),8)
def rail(P,z,m=None): 
    m=m or steel(); tube(np.c_[P,np.full(len(P),z)],.018,m,8); [tube([[*q,z-.35],[*q,z]],.012,m,6) for q in np.array(P)[::5]]
def hs(O,d,z,w,c,ymin=-9):
    P=inset(O,d); P=P[P[:,1]>ymin]; h=len(P)//2; [tube(np.c_[q,np.full(len(q),z)],w,paint(c),8) for q in(P[:h],P[h+1:])]
def fender(x,y): soft(x,y,.25,.2,.5,.2,mat('#e9e9e6',.4),.7)
def cleat(x,y,z): tube([[x,y-.09,z+.04],[x,y+.09,z+.04]],.014,chrome(),8)
def boat(id,t,sub,L,W,**k): return reg(id,t,'boats',max(W+2.0,(L+1.6)*.5),L+1.6,k.pop('gnd','water'),land=k.pop('land',False),sub=sub,cx=.1,cy=-.05,**k)
def jet(col,c2,L,W,sport):
    O=outline(L,W,.35,2.2,.82); prism(O*[.96,.98],-.1,.32,mat('#1a1b1e',.35,0,.6),.05); prism(O*[.80,.93]+[0,.02],.3,.46,paint(col),.12)
    soft(0,L*.24,.42,W*.66,L*.46,.42,paint(col),.75); soft(0,L*.16,.62,W*.42,L*.28,.30,paint(c2),.7); 
    for sx in(-1,1): box(sx*W*.33,-L*.13,.33,W*.17,L*.52,.05,mat('#26272a',.9,bump=.6,bscale=60),.02); soft(sx*W*.26,L*.17,.55,W*.10,L*.2,.16,paint(c2),.6,rot=sx*10)
    s=mat('#1c1d20',.6,bump=.1); soft(0,-L*.13,.48,W*.32,L*(.36 if sport else .46),.34,s,.45); soft(0,-L*.06,.66,W*.30,L*.2,.24,mat(c2 if sport else '#3a3c40',.6),.5)
    tube([[-.40,L*.055,.98],[-.17,L*.09,1.0],[.17,L*.09,1.0],[.40,L*.055,.98]],.018,black()); [tube([[sx*.28,L*.068,.98],[sx*.42,L*.052,.98]],.026,rubber()) for sx in(-1,1)]; box(0,L*.10,.93,.2,.16,.06,black(.2),.03)
    for sx in(-1,1): soft(sx*W*.40,L*.13,.72,.17,.08,.1,black(),.6,rot=-sx*15)
    box(0,-L*.44,.30,W*.7,.22,.06,mat('#26272a',.9,bump=.6,bscale=60),.02)
@boat('b01','Jet ski','',3.3,1.2)
def f(): jet('#e8e8e4','#1c6f9c',3.3,1.2,False)
@boat('b02','Sport jet ski','',3.1,1.12)
def f(): jet('#17181b','#d8e010',3.1,1.12,True)
@boat('b03','Fishing boat','',6.8,2.45)
def f():
    O=outline(6.8,2.45,.42,2.1,.9); shell(O,inset(O,.2),.95,.45,gel('#e9e9e5'),mat('#c9cdca',.7,bump=.15,bscale=80)); prism(inset(O,.2)[(inset(O,.2)[:,1]>1.55)],.45,.72,gel('#dfe2df'),.03)
    box(0,-.35,.45,.85,.95,.95,gel('#e6e6e2'),.08); wheel(-.12,-.75,1.45); box(.1,-.35,1.4,.5,.3,.05,black(.15),.02)
    for sx in(-1,1):
        for y in(-1.1,.25): tube([[sx*.62,y,.5],[sx*.58,y,2.3]],.025,steel())
    box(0,-.42,2.3,1.45,1.75,.05,mat('#e8e6dc',.6),.03); [tube([[sx*.3,-.8+i*.0,2.4],[sx*2.0,-2.9,3.2]],.014,black(),6) for sx in(-1,1) for i in(0,)]
    for i in range(4): tube([[-.45+i*.3,-1.25,2.2],[-.5+i*.33,-2.6,3.0]],.011,black(),6); cyl(-.45+i*.3,-1.3,2.25,.05,.06,mat('#c8a040',.3,.8))
    seat(0,-1.35,.45,.95,.45); box(-.6,-2.55,.45,.7,.5,.4,gel('#f0f0ee'),.06); box(.55,2.25,.72,.6,.45,.02,gel('#cfd4d2'),.01); box(.7,-2.5,.45,.5,.4,.35,mat('#2360a0',.4),.04)
    outboard(-.38,-3.55); outboard(.38,-3.55); rail(O[(O[:,1]>.6)][::1],1.25); cyl(0,2.95,.9,.09,.14,steel()); [cleat(sx*1.08,y,.95) for sx in(-1,1) for y in(-2.8,.2)]
    lathe([(.0,.0),(.25,0),(.28,.38),(.26,.38),(.23,.05),(0,.05)],.72,1.1,.45,mat('#e8e8e8',.4)); ring(-.7,1.0,.5,.17,.035,mat('#d8b060',.9)); ring(-.7,1.0,.55,.12,.035,mat('#d8b060',.9))
@boat('b04','Small boat','',4.0,1.6)
def f():
    O=outline(4.0,1.6,.45,2.0,.86); w=tex('rough_wood',.8,tint='#c8b8a0'); shell(O,inset(O,.09),.6,.18,smat('#3f6f63','#d8d2c0',.55,2.5,.6),tex('weathered_planks',.6))
    for y in(-1.35,-.2,.85): 
        ww=1.42 if y<.5 else 1.15; box(0,y,.45,ww,.27,.05,w,.012)
    for sx in(-1,1): tube([[sx*.42,-1.5,.54],[sx*.36,1.05,.58]],.022,tex('oak_veneer_01',.5)); box(sx*.35,1.28,.56,.13,.5,.02,tex('oak_veneer_01',.5),.01); ring(sx*.75,-.1,.63,.05,.012,steel())
    outboard(0,-2.12,.45,'#8a1a18',.75); ring(.0,1.35,.25,.16,.03,mat('#c8b890',.9)); box(.35,-.9,.2,.25,.35,.25,mat('#a81818',.4),.03)
@boat('b05','Small sports boat','',5.6,2.2)
def f():
    O=outline(5.6,2.2,.35,2.2,.9); shell(O,outline(3.2,1.7,.75,3.0,.95,oy=-.75),.85,.35,gel('#e8e8e4'),mat('#8d8a84',.95,bump=.3,bscale=90)); 
    hs(O,.10,.86,.045,'#b01218')
    shield([[-.92,.1],[-.72,.62],[-.35,.9],[0,.98],[.35,.9],[.72,.62],[.92,.1]],.85,.42,.35); wheel(-.42,.32,.98); box(-.42,.55,.75,.6,.25,.18,black(),.04)
    c='#e2dccd'; seat(-.42,-.25,.4,.5,.5,c); seat(.42,-.25,.4,.5,.5,c); seat(0,-1.75,.4,1.5,.55,c); soft(0,-2.38,.78,1.5,.42,.14,mat(c,.5),.15); soft(0,1.75,.84,.7,1.0,.08,mat('#ddd9cf',.5),.4)
    outboard(0,-3.0,.6); [cleat(sx*1.0,y,.85) for sx in(-1,1) for y in(-2.2,.6)]; cyl(0,2.6,.83,.05,.08,chrome())
@boat('b06','Mid-size long sports boat','',11.5,2.7,land=True)
def f():
    O=outline(11.5,2.7,.35,1.9,.92); shell(O,outline(4.2,2.0,.8,3,.96,oy=-2.2),1.15,.55,gel('#e9e9e6'),teak())
    hs(O,.13,1.14,.07,'#12305f'); hs(O,.30,1.15,.035,'#d08a10',.4)
    shield([[-1.05,-.6],[-.8,.05],[-.4,.4],[0,.5],[.4,.4],[.8,.05],[1.05,-.6]],1.15,.45,.4); wheel(-.5,-.4,1.35); box(-.45,-.1,1.0,.8,.35,.25,black(),.05)
    c='#ddd5c4'; [seat(x,-1.1,.65,.6,.55,c) for x in(-.55,.55)]; seat(0,-3.7,.65,1.8,.6,c); prism(outline(1.6,2.1,.9,3,.98,oy=-4.95),1.1,1.32,gel('#dcdcd8'),.08); 
    for i in range(8): box(0,-4.4-i*.13,1.32,1.5,.05,.012,black(.5),.004)
    soft(0,2.6,1.13,.9,1.7,.09,mat(c,.5),.3); box(0,1.35,1.13,.5,.5,.05,glass('#0c1216',.95),.03); box(0,-5.85,.5,2.0,.5,.05,teak(),.02); rail(O[(O[:,1]>2.8)],1.5); [cleat(sx*1.2,y,1.15) for sx in(-1,1) for y in(-4.5,0)]
@boat('b07','Tourist ferry','Business',22,6.6,land=True)
def f():
    O=outline(22,6.6,.6,2.2,.9); shell(O,inset(O,.22),2.0,1.4,gel('#dfe2e2'),mat('#3e6a5c',.8,noise=.12,nscale=2)); prism(outline(15,5.4,.8,2.6,.98,oy=-1.5),1.4,3.9,gel('#e8e8e4'),.1); 
    dk=tex('Planks012',.9,bright=1.6); prism(outline(14.6,5.0,.8,2.6,.98,oy=-1.5),3.9,3.93,dk)
    rail(np.vstack([outline(14.7,5.15,.8,2.6,.98,oy=-1.5)]),4.9); 
    for i in range(9):
        for sx in(-1,1): box(sx*1.35,-8.0+i*.95,3.95,1.7,.42,.42,mat('#1d5f9a',.45),.05); box(sx*1.35,-8.2+i*.95,4.1,1.7,.08,.6,mat('#17507f',.45),.03)
    prism(outline(3.6,3.4,.6,2.4,.95,oy=3.2),3.9,6.1,gel('#e6e6e2'),.12); shield([[-1.5,3.6],[-1.2,4.4],[-.6,4.85],[0,4.95],[.6,4.85],[1.2,4.4],[1.5,3.6]],5.0,.9,.15,'#10181c')
    cv=mat('#e8e6dc',.7,noise=.05); box(0,-7.2,6.2,4.9,3.6,.08,cv,.03); [tube([[sx*2.4,y,3.9],[sx*2.4,y,6.2]],.04,steel()) for sx in(-1,1) for y in(-8.9,-5.5)]
    box(0,3.0,6.1,1.5,.2,.2,gel(),.05); box(0,3.0,6.35,1.7,.16,.12,mat('#e8e8e6',.3),.04,rot=20); tube([[0,2.4,6.1],[0,2.4,8.5]],.05,steel())
    for sx in(-1,1):
        for y in(5.6,): [ring(sx*1.6,y,2.0,.32,.09,mat('#d8541a',.5))]
        for y in(-6,-2,2): fender(sx*3.35,y)
    lr=mat('#e07020',.6); [soft(sx*1.6,1.0,3.95,.9,1.5,.7,mat('#e8e8e4',.4),.4) for sx in(-1,1)]; cyl(0,8.6,1.4,.3,.35,steel()); box(0,7.2,1.4,1.0,.8,.3,gel(),.05); text('EL CAPITAN FERRY',.36,0,-7.2,6.285,mat('#14406e',.5),.002,rot=90) 
@boat('b08','Small ambulance boat','Business',7.4,2.8)
def f():
    O=outline(7.4,2.8,.42,2.1,.92); og=mat('#e0581a',.55); shell(O,inset(O,.3),.95,.5,og,mat('#b9bebf',.8,bump=.3,bscale=70)); tube(np.c_[inset(O,.12),np.full(len(O),.92)],.17,og,14,True)
    prism(outline(3.3,1.8,.7,2.5,.97,oy=.15),.5,2.3,gel('#ecece8'),.1); shield([[-.85,.7],[-.7,1.3],[-.35,1.62],[0,1.7],[.35,1.62],[.7,1.3],[.85,.7]],1.6,.6,.2,'#10181c'); redblue(.75,2.3,1.3); star(0,-.45,2.305,.95)
    m=mat('#e8e8e4',.6); box(0,-2.35,.85,.6,1.7,.1,mat('#d87a10',.6),.04); [tube([[sx*.32,-3.2,.93],[sx*.32,-1.5,.93]],.02,steel()) for sx in(-1,1)]; soft(0,-1.75,.93,.42,.3,.1,m,.4); box(.78,-1.9,.5,.36,.5,.3,mat('#b01212',.4),.04); star(.78,-1.9,.81,.24,'#ffffff')
    outboard(-.45,-3.85); outboard(.45,-3.85); ring(-.85,-1.8,.8,.3,.08,mat('#e8e8e4',.5)); box(0,2.3,.5,.7,.6,.35,gel(),.05)
def yacht(L,W,hull,decks,old):
    O=outline(L,W,.5,2.1 if old else 2.6,.9); g=gel('#e8e6df' if old else '#e6e8ea'); shell(O,inset(O,.28),3.0,2.5,gel(hull),teak(),); rail(inset(O,.14)[::2],3.6); 
    z=2.5
    for (l,w,oy,h,gl) in decks:
        P=outline(l,w,.55,2.6,.95,oy=oy); prism(P,z,z+h*.35,g,.05); prism(outline(l*.985,w*.97,.55,2.6,.95,oy=oy),z+h*.35,z+h*.85,mat('#0b1014',.04,0,1),.02); prism(P,z+h*.85,z+h,g,.12); z+=h; prism(outline(l*.93,w*.86,.55,2.6,.95,oy=oy),z,z+.02,teak())
    return z,g
@boat('b09','20s luxury yacht','',34,7.8,land=True,px=1200)
def f():
    z,g=yacht(34,7.8,'#1d232b',[(20,6.4,-2,2.6,1),(13.5,5.2,-1.6,2.4,1)],False)
    s=mat('#e6dfd2',.6)
    P=[[-1.3,-12.6],[1.3,-12.6],[1.3,-15.2],[-1.3,-15.2]]; prism(P,2.4,2.62,gel('#dfe2e4'),.03); plane(0,-13.9,2.64,2.2,2.2,water('#1f8fa8','#38b2c4',4,.03,.2))
    for sx in(-1,1):
        for y in(-13.4,-14.5): soft(sx*2.3,y,2.55,.75,1.0,.22,s,.2)
    cyl(0,10.6,2.52,2.3,.03,mat('#4a4f55',.6)); ring(0,10.6,2.56,2.0,.05,mat('#e8e8e4',.5)); text('H',2.0,0,10.6,2.56,mat('#e8e8e4',.5),.002)
    for sx in(-1,1): soft(sx*1.1,-9.6,5.12,1.5,2.0,.25,s,.2); box(sx*1.9,-7.2,5.1,.5,2.2,.4,s,.1)
    prism(outline(5,3.2,.6,2.5,.95,oy=-.5),z,z+1.9,g,.2); soft(0,-5.2,z,2.4,1.6,.3,s,.2); [soft(sx*1.2,3.3,z,.8,1.6,.2,s,.2) for sx in(-1,1)]; cyl(0,-3.7,z,.75,.5,gel()); cyl(0,-3.7,z+.42,.62,.1,water('#1f8fa8','#38b2c4',8,.03,.2))
    lathe([(0,.8),(.35,.65),(.5,.3),(.45,0)],.9,-1.2,z+1.9,gel()); lathe([(0,.8),(.35,.65),(.5,.3),(.45,0)],-.9,-1.2,z+1.9,gel()); box(0,-.4,z+2.2,2.2,.22,.15,gel(),.05,rot=15); jx=mat('#d8dcd8',.3); 
@boat('b10','90s luxury yacht','',28,6.8,land=True,px=1200)
def f():
    z,g=yacht(28,6.8,'#e4e0d4',[(17,5.7,-1.8,2.4,1),(9.5,4.6,-2.6,2.0,1)],True)
    s=mat('#2c4a74',.7); c=mat('#ddd5c0',.7,noise=.06); box(0,-4.6,z+1.9,4.0,3.2,.08,c,.03); [tube([[sx*1.9,y,z],[sx*1.9,y,z+1.9]],.04,steel()) for sx in(-1,1) for y in(-6.1,-3.1)]
    shield([[-1.8,-1.0],[-1.4,.2],[-.7,.75],[0,.85],[.7,.75],[1.4,.2],[1.8,-1.0]],z,.6,.4); wheel(-.5,-.5,z+.9,.25); [seat(x,-1.5,z+.1,.6,.55,'#ddd5c4') for x in(-.55,.55)]
    [soft(sx*.95,7.8,2.62,1.4,2.0,.2,s,.2) for sx in(-1,1)]; box(0,5.3,2.5,.9,.9,.12,glass('#0c1216',.95),.05); cyl(0,12.0,2.55,.25,.4,steel()); 
    box(0,-12.2,2.5,3.2,.7,.45,s,.1); cyl(0,-10.9,2.5,.55,.7,tex('walnut_veneer',.5,coat=1,rough=.2)); [seat(x,-10.9,2.5,.5,.5,'#ddd5c4',0) for x in(-1.2,1.2)]
    O=outline(3.3,1.5,.45,2,.88,ox=.6,oy=4.6); 
    box(0,-3.0,z+2.0,.3,.3,1.0,gel(),.05); box(0,-3.0,z+3.0,1.9,.2,.14,gel(),.05,rot=-20); lathe([(0,.7),(.3,.55),(.42,.2),(.38,0)],1.0,-5.4,z+1.98,gel()); box(0,-14.15,.7,5.2,.9,.08,teak(),.03)
if __name__=='__main__': main()
