from lib import *
import lib
from scipy.interpolate import PchipInterpolator
def interp(t,pts):
    p=np.array(pts,float); return PchipInterpolator(p[:,0],p[:,1],extrapolate=False)(np.clip(t,p[0,0],p[-1,0]))
def rmin(a,b,r):
    u=np.maximum(r-a,0);v=np.maximum(r-b,0); return np.where((u>0)&(v>0),r-np.hypot(u,v),np.minimum(a,b))
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def polysd(X,T,pts):
    "positive inside"
    P=np.array(pts,float); d=np.full(X.shape,1e9); ins=np.zeros(X.shape,bool); n=len(P)
    for i in range(n):
        a=P[i];b=P[(i+1)%n]; e=b-a; wx=X-a[0];wy=T-a[1]; h=np.clip((wx*e[0]+wy*e[1])/(e@e+1e-12),0,1); d=np.minimum(d,np.hypot(wx-e[0]*h,wy-e[1]*h))
        c=((a[1]<=T)!=(b[1]<=T)); 
        with np.errstate(divide='ignore',invalid='ignore'): ins^= c&(X<(b[0]-a[0])*(T-a[1])/(b[1]-a[1]+1e-15)+a[0])
    return np.where(ins,d,-d)
def seg(X,T,a,b):
    e=np.array(b,float)-a; h=np.clip(((X-a[0])*e[0]+(T-a[1])*e[1])/(e@e+1e-12),0,1); return np.hypot(X-a[0]-e[0]*h,T-a[1]-e[1]*h)
def pline(X,T,pts): 
    d=seg(X,T,pts[0],pts[1])
    for i in range(1,len(pts)-1): d=np.minimum(d,seg(X,T,pts[i],pts[i+1]))
    return d
aa=lambda d,w=.006: np.clip(d/w+.5,0,1)
class Body:
    def __init__(s,L,W,g=.006,pad=.02):
        x=np.arange(-W/2-pad,W/2+pad+g,g); t=np.arange(-pad,L+pad+g,g); s.X,s.T=np.meshgrid(x,t); s.A=np.abs(s.X); s.L=L;s.W=W
        sh=s.X.shape; s.F=dict(col=np.zeros(sh+(3,)),coat=np.zeros(sh),rough=np.full(sh,.5),metal=np.zeros(sh),glass=np.zeros(sh),emit=np.zeros(sh+(3,))); s.Z=np.zeros(sh)
    def put(s,m,col=None,rough=None,metal=0,coat=0,glass=0,emit=0):
        m=np.clip(m,0,1); F=s.F; k=m[...,None]
        if col is not None: c=np.array(hexc(col)) if not isinstance(col,np.ndarray) else col; F['col']=F['col']*(1-k)+c*k; F['emit']=F['emit']*(1-k)+c*emit*k
        if rough is not None:
            for n,v in(('rough',rough),('metal',metal),('coat',coat),('glass',glass)): F[n]=F[n]*(1-m)+v*m
    def line(s,d,w=.0045,depth=.006,dark=.93):
        m=np.clip(1-(d-w/2)/.005,0,1); s.F['col']*=(1-dark*m)[...,None]; s.F['coat']*=1-m; s.F['glass']*=1; s.Z-=depth*m
ERA=[2000]
def sheen_():
    "large soft reflectors high above, seen only by shiny surfaces: gives new paint its crisp highlights"
    if any(o.name.startswith('sheen') for o in bpy.data.objects): return
    m,nt,b=lib._new(('sheen',)); N=nt.nodes; e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.98,.95,1); e.inputs[1].default_value=2.0; nt.links.new(e.outputs[0],N['Material Output'].inputs[0])
    for x0,x1,z in((-60,-24,60),(30,40,60)):
        o=mk([[x0,-80,z],[x1,-80,z],[x1,80,z],[x0,80,z]],[[0,1,2,3]],m,name='sheen'); o.visible_camera=o.visible_diffuse=o.visible_shadow=o.visible_transmission=False
def person_seats(rows,W,t0,z,col,m2=None): pass
def car(L=4.7,W=1.82,H=1.45,color='#7a1f1f',cowl=1.45,wt=2.15,rt=3.3,rb=3.95,prof=None,sill=None,bow=(.22,.12),cr=(.35,.3),wpts=None,gb=.86,gr=.68,shoulder=.16,crown=.05,
        pillar=.05,bp=None,doors=(1.55,2.6,3.45),hoodcut=None,lights=None,tails=None,bump=('body','body'),bumpd=(.13,.12),creases=(),stripes=None,seat='#4a4643',dash='#2a2a2c',rows=2,vents=(),
        mirrors=True,wheels=(.85,3.55),flare=0,wr=.33,bed=None,rails=False,sunroof=None,antenna=None,spoiler=None,wscurve=.16,rcurve=.12,roofcol=None,rust=0,dirt=0,wipers=True,trunkcut=None,noglassrear=False,
        era=None,sheen=None,extra=None,grille=None,rearglass=True,midglass=None,rough=.28,metal=0.,oy=0,roofribs=0,rack=None,sideglass=True,ht=None,cut=None,seatrows=None,g=.005,interior=True,tank=True,edgetrim=None):
    B=Body(L,W,g); X,T,A=B.X,B.T,B.A; hw=W/2
    w=interp(T,wpts)*hw if wpts else np.full_like(X,hw)
    if flare:
        for wy in wheels: w=w-flare*(1-np.exp(-((T-wy)/.42)**4)) if False else w
        fl=np.zeros_like(X)
        for wy in wheels: fl=np.maximum(fl,np.exp(-((T-wy)/.46)**6))
        w=w-flare*(1-fl)
    un=np.clip(A/hw,0,1); df=T-bow[0]*un**2.2; dr=(L-T)-bow[1]*un**2.2; ds=w-A
    d=rmin(ds,df,cr[0]); d=rmin(d,np.where(T>L/2,dr,9),cr[1]); B.d=d
    prof=prof or [(0,.58),(.12,.68),(.5,.78),(cowl,.94),(rb,.98),(L-.12,.95),(L,.78)]
    tt=T-.6*bow[0]*un**2.2*np.clip(1-T/1.2,0,1)
    zb=interp(np.clip(tt,0,L),prof)-crown*un**2.5
    r=shoulder; dd=np.clip(d,0,r); zb=zb-r*1.15*(1-np.sqrt(np.clip(1-(1-dd/r)**2,0,1)))
    # greenhouse
    belt=interp(np.clip(np.full(1,(cowl+rb)/2),0,L),prof)[0]-.02
    tc=cowl+wscurve*(A/(hw*gb))**2; s1=(H-belt)/(wt-cowl); ws=belt+(T-tc)*s1
    tr=rb-rcurve*(A/(hw*gb))**2; s2=(H-belt)/max(rb-rt,.03); rw=belt+(tr-T)*s2
    gbw=gb*hw*(w/hw) if wpts else gb*hw; s3=(H-belt)/((gb-gr)*hw); sd=belt+(gbw-A)*s3
    rf=H-.035*(A/(gr*hw))**2-.03*((T-(wt+rt)/2)/max((rt-wt)/2+.25,.3))**2
    k=.045; zg=smin(smin(smin(ws,rw,k),sd,k),rf,k); isg=zg>zb
    era=era or ERA[0]
    if era>=2000 and rough==.28: rough=.15
    base=np.array(hexc(color)); B.put(np.ones_like(X),color,rough,metal,1)
    # greenhouse zones: metres in plan from each edge
    gm=np.clip((zg-zb)/.03,0,1); npx=lambda a,sl:a/sl
    di_ws=np.minimum(rf,99)-ws; pl=pillar
    cond=lambda me,o1,o2,m1=pl,m2=pl:(np.minimum((o1-me)/np.maximum(np.abs(s1),1)-m1*.6,(o2-me)/s3-m2))
    if roofcol: B.put(gm*aa(np.minimum(np.minimum(ws,rw),sd)-rf+.02,.02),roofcol,.3 if roofcol!='vinyl' else .65,0,1 if roofcol!='vinyl' else 0)
    # windshield
    mws=np.minimum(np.minimum((rf-ws)/s1-.035,(sd-ws)/s3-pl),np.minimum(T-tc-.03,rw-ws)); B.gl_ws=mws
    gB=lambda m:(B.put(aa(m+.018),'#050506',.25,0,.6),B.put(aa(m),'#0a0f12',.05,0,0,1))
    gB(np.where(isg,mws,-1))
    if rearglass:
        mrw=np.minimum(np.minimum((rf-rw)/s2-.03,(sd-rw)/s3-pl*1.3),tr-T-.03); gB(np.where(isg&(rw<ws),mrw,-1))
    if sideglass:
        msd=np.minimum(np.minimum((rf-sd)/s3-.02,(gbw-A)-.02),np.minimum((ws-sd)/s1-.03,(rw-sd)/s2-.05 if rearglass else rt-T-.0)); 
        if bp:
            for b in bp: msd=np.minimum(msd,np.abs(T-b)-.035)
        gB(np.where(isg,msd,-1))
    if roofribs:
        pass
    B.Z=np.where(isg,zg,zb)
    # wiper cowl
    cw=np.where(~isg,np.minimum(T-(tc-.09),(gbw-.03)-A),-1); cw=np.where(T<tc+.02,cw,-1); B.put(aa(cw,.01),'#0b0b0c',.6)
    ln=B.line; out=d>.012
    hc=hoodcut or (.2,cowl-.1,.80)   # t front, t back, halfwidth frac
    if hc:
        q=np.minimum(np.minimum(T-hc[0]-bow[0]*un**2.2*.8,(hc[1]+wscurve*un**2)-T),hc[2]*w-.0-A); ln(np.where(~isg|(np.abs(q)<.01),np.abs(q),9))
    if trunkcut:
        q=np.minimum(np.minimum(T-trunkcut[0]+rcurve*un**2,trunkcut[1]-bow[1]*un**2-T),trunkcut[2]*w-A); ln(np.where(~isg,np.abs(q),9))
    for y in doors: ln(np.where((A>gbw-.01)&(~isg)&out,np.abs(T-y),9))
    if len(doors)>1:
        for a_,b_ in zip(doors[:-1],doors[1:]):
            q=np.minimum(np.minimum(T-(b_-.26),(b_-.09)-T),.012-np.abs(A-(w-.03))); B.put(aa(q),base*.8 if not edgetrim else '#cfcfd2',.2,1 if edgetrim else 0,1); B.Z+=.014*aa(q,.01)
    for (x0,t0,x1,t1,wd,ht_) in creases:
        e2=np.array([(x1-x0)*hw,t1-t0]); hh=np.clip(((A-x0*hw)*e2[0]+(T-t0)*e2[1])/(e2@e2),-.25,1.25); q=((A-x0*hw)*e2[1]-(T-t0)*e2[0])/np.hypot(*e2); tp=np.clip((hh+.12)/.4,0,1)*np.clip((1.12-hh)/.4,0,1); tp=tp*tp*(3-2*tp)
        if era>=1988: B.Z+=np.where(isg,0,.8*ht_*tp*np.where(q>0,np.exp(-(q/(wd*2.6))**2),np.exp(-(q/(wd*.75))**2)))
        else: B.Z+=np.where(isg,0,ht_*np.exp(-(seg(A,T,(x0*hw,t0),(x1*hw,t1))/wd)**2))
    for poly,kind in vents:
        q=polysd(A,T,[(a*hw,b) for a,b in poly]); q=np.where(isg&(kind!='roof'),-1,q)
        if kind=='black': B.put(aa(q),'#0a0a0b',.55); B.Z-=.03*aa(q-.01,.02)
        elif kind=='louver':
            B.put(aa(q),'#09090a',.5); st=aa(np.sin(T*2*np.pi/.07)*.012+.002,.006); B.put(aa(q)*st,color,rough,metal,1); B.Z-=.02*aa(q)*(1-st)
        elif kind=='scoop': B.Z+=.06*np.clip(q/.05,0,1); B.put(aa(.03-np.abs(T-min(b for a,b in poly)-.03))*aa(q),'#070708',.6)
        elif kind=='glass': B.put(aa(q+.015),'#050506',.3); B.put(aa(q),'#0a0f12',.05,0,0,1)
        elif kind=='bulge': B.Z+=.035*np.clip(q/.12,0,1)**.7
        elif kind=='carbon': B.put(aa(q),'#0f1012',.3,0,1)
        elif kind=='seam': ln(np.where(isg,9,np.abs(q)))
        else: B.put(aa(q),kind,.35,0,.8)
    if stripes:
        c,a0,a1=stripes; m=aa(np.minimum(A-a0,a1-A)); m=m*(1-B.F['glass'])*(B.F['col'].sum(-1)>.03 if sum(hexc(color))>.05 else 1); B.put(m,c,rough,0,1)
    # bumpers
    for i,(kind,bd) in enumerate(zip(bump,bumpd)):
        u=(T-bow[0]*un**2.2) if i==0 else (L-T-bow[1]*un**2.2); q=np.minimum(bd-u,9)
        if kind=='body': ln(np.abs(u-bd),.004,.004,.8)
        else:
            m=aa(q); 
            B.Z=np.where(q>0,np.minimum(B.Z,.60 if i==0 else .62)-.0+.0*q,B.Z); rr=np.clip(1-((u-bd/2)/(bd/2))**2,0,1); B.Z=np.where(q>0,.50+.09*np.sqrt(rr),B.Z)
            if kind=='chrome': B.put(m,'#d0d0d4',.09,1,0)
            elif kind=='black': B.put(m,'#141415',.55)
            else: B.put(m,kind,.35,0,.6)
            ln(np.abs(u-bd),.012,.02)
    def lt(polys,rear):
        P0=np.array(hexc('#ffffff'))
        for poly,c,em in polys:
            P_=np.array([(a*hw,b if b>=0 else L+b) for a,b in poly],float); P_[:,0]=np.maximum(P_[:,0],-.02)
            q=np.minimum(polysd(A,T,P_),d-.004); c0=P_.mean(0); D=P_-c0; e_=np.linalg.svd(D,full_matrices=False)[2][0]; e_=e_*(1 if e_[0]*1+e_[1]*(1 if not rear else -1)*.4>0 else -1); f_=np.array([-e_[1],e_[0]]); f_=f_ if f_[1]>0 else -f_
            al=(A-c0[0])*e_[0]+(T-c0[1])*e_[1]; ac_=(A-c0[0])*f_[0]+(T-c0[1])*f_[1]; pa=D@e_; lo_,hi_=pa.min(),pa.max(); un_=np.clip((al-lo_)/(hi_-lo_),0,1); m=aa(q); G=lambda k:B.put(m*k[0],*k[1:])
            sty='old' if era<1988 else 'hal' if era<2009 else 'led'; big=(D@f_).max()-(D@f_).min()
            B.put(aa(q+.007),'#08080a',.4,0,.6)
            # ridge of the lens: how far inside, normalised
            deep=max(q.max(),.01); qq=np.clip(q/deep,0,1)
            if not rear:
                if sty=='led':
                    B.put(m,'#15181c',.05,0,1); fc=.5+.5*np.sin(al*2*np.pi/.045+np.sin(ac_*30)); B.put(m*np.clip((qq-.25)*2.2,0,1)*(.25+.35*fc),'#8d979f',.12,.6,1)
                    n=3 if hi_-lo_>.62 else 2; rr=min(.047,deep*.62)
                    for j in range(n):
                        # projectors sit where the lens is widest near evenly spaced stations
                        u0=lo_+(hi_-lo_)*(.24+.52*j/max(n-1,1)); w_=np.where(np.abs(al-u0)<.03,q,-1); k=np.unravel_index(np.argmax(w_),w_.shape); cx,ct=A[k],T[k]; rj=min(rr,max(w_.max()*.8,.012)); rd=np.hypot(A-cx,T-ct)
                        B.put(aa(rj-rd,.005)*m,'#dfe4e8',.08,.7,1); B.put(aa(rj*.80-rd,.005)*m,'#0b0f14',.04,0,1); B.put(np.clip(1-rd/(rj*.62),0,1)*m,'#7fa6c4',.03,0,1,0,.12); B.put(aa(rj*.2-np.hypot(np.where(X<0,X+cx,X-cx)+rj*.25,T-ct+rj*.25),.004)*m,'#ffffff',.05,0,1,0,.7)
                    dr=aa(np.minimum(.0045-np.abs(q-.015),-ac_-big*.02),.004)*m; B.put(dr,'#ffffff',.1,0,1,0,.7)
                    B.put(aa(np.minimum(q-.008,un_-.90),.01),'#c8741a',.15,0,1)
                elif sty=='hal':
                    B.put(m,'#a9b0b4',.12,.55,1); fl=.5+.5*np.sin(al*2*np.pi/.026); B.put(m*fl*.35,'#eef2f3',.1,.4,1); n=2 if hi_-lo_>.3 else 1; rr=min(.075,deep*.85)
                    for j in range(n):
                        u0=lo_+(hi_-lo_)*(.26+.36*j if n>1 else .40); w_=np.where(np.abs(al-u0)<.03,q,-1); k=np.unravel_index(np.argmax(w_),w_.shape); cx,ct=A[k],T[k]; rj=min(rr,max(w_.max()*.92,.015)); rd=np.hypot(A-cx,T-ct)/rj
                        B.put(aa((1-rd)*rj,.006)*m,'#e9edee',.07,.8,1); B.put(np.clip(1-rd/.75,0,1)*m*.75,'#59626a',.07,.8,1); B.put(aa((.2-rd)*rj,.006)*m,'#fff8e4',.1,0,1,0,.5); B.put(aa((.05-np.abs(rd-1))*rj,.004)*m,'#5f676c',.2,.3,1)
                    B.put(aa(np.minimum(q-.006,un_-.80),.008),'#d07a1c',.12,0,1); B.put(aa(np.minimum(q-.006,un_-.80),.008)*fl*.4,'#f0a850',.12,0,1)
                else:
                    B.put(m,'#d6d7d9',.1,1,0); fl=.5+.5*np.sin(A*2*np.pi/.022); i_=aa(q-.013,.006); B.put(i_,'#c4ccca',.08,.1,1); B.put(i_*fl*.5,'#f1f4f2',.08,.1,1); B.put(i_*np.clip((qq-.45)*1.6,0,1)*.6,'#8e9899',.08,.2,1)
                B.Z+=.010*np.clip(q/.03,0,1)**.5
            else:
                if sty=='led':
                    B.put(m,'#3d0507',.06,0,1); B.put(m*np.clip(qq*1.3-.2,0,1)*.7,'#8c0a10',.06,0,1); th=.0052 if deep>.03 else deep*.3
                    B.put(aa(th-np.abs(q-max(.020,deep*.42)) if deep>.034 else th-np.abs(q-deep*.55),.004)*m,'#ff1712',.1,0,1,0,.8)
                    if deep>.055: B.put(aa(np.minimum(q-.034,.05-np.abs(un_-.30)*(hi_-lo_)),.006),'#d5d9dc',.08,.2,1)
                elif sty=='hal':
                    B.put(m,'#a30c11',.07,0,1); B.put(m*np.clip(1-q/.03,0,1)*.6,'#4a0407',.07,0,1); fl=.5+.5*np.sin(ac_*2*np.pi/.020); B.put(m*fl*.28,'#d8242a',.07,0,1)
                    for u0,cc,h_ in((.22,'#dfe3e4',.075),(.80,'#c96a18',.075)):
                        if deep>.04: B.put(aa(np.minimum(q-.012,(h_-np.abs(un_-u0))*(hi_-lo_)),.006),cc,.08,.1,1); B.put(aa(np.minimum(q-.012,(h_-np.abs(un_-u0))*(hi_-lo_)),.006)*fl*.3,'#ffffff',.08,.1,1)
                else:
                    B.put(m,'#d0d1d4',.1,1,0); i_=aa(q-.010,.006); fl=.5+.5*np.sin(A*2*np.pi/.030); B.put(i_,'#8f0c0e',.09,0,1); B.put(i_*fl*.35,'#d0302a',.09,0,1)
                    if deep>.025: B.put(aa(np.minimum(q-.012,(.09-np.abs(un_-.2))*(hi_-lo_)),.006),'#d9dcda',.09,0,1)
                B.Z+=.008*np.clip(q/.03,0,1)**.5
    if lights: lt(lights,False)
    if tails: lt(tails,True)
    if sunroof: q=np.minimum(np.minimum(T-sunroof[0],sunroof[1]-T),sunroof[2]*hw-A); B.put(aa(q+.012),'#060607',.3,0,.5); B.put(aa(q),'#0b0e11',.04,0,1); 
    if roofribs:
        m=np.clip((rf-np.minimum(np.minimum(ws,rw),sd)<-.05)*1.,0,1); B.Z+=m*.012*np.clip(np.sin(X*2*np.pi/roofribs)*2,-1,1)
    if bed:
        b0,b1,bw,depth=bed; q=np.minimum(np.minimum(T-b0,b1-T),bw*hw-A); m=q>0
        B.Z=np.where(m,np.maximum(B.Z-depth*np.clip(q/.015,0,1),.5)+.008*np.clip(np.sin(X*2*np.pi/.14)*3,-1,1),B.Z)
        yw=wheels[1]; qw=np.minimum(.42-np.abs(T-yw),A-(bw*hw-.2)); B.Z=np.where(m&(qw>0),B.Z+.24*np.clip(qw/.05,0,1)**.5,B.Z)
        if extra!='paintbed': B.put(aa(q),'#1b1b1c',.75)
        else:
            nn=fbm(X,T,6,3); B.F['coat']*=1-aa(q); B.F['rough']=np.where(m,.6,B.F['rough']); B.put(aa(q)*np.clip((nn-.52)*9,0,1),'#5b3a26',.9); B.put(aa(q)*np.clip((.42-nn)*9,0,.8),'#9b9a96',.45,.8)
        ln(np.where(T>b1-.02,np.abs(b1+.035-T),9)); ln(np.where(A<gbw,np.abs(T-(b0-.05)),9),.02,.05)
    if rust:
        n=fbm(X,T,3.1,11,7); e=np.exp(-d/.09)+.35*np.exp(-np.abs(T-hc[0])/.1); q=np.clip((n+.16*e-(.76-.14*rust))*14,0,1)*(1-B.F['glass'])*(B.F['metal']<.5); nn=fbm(X,T,20,5)
        rc=np.array(hexc('#5a2f1a'))*(1-nn[...,None])+np.array(hexc('#8a5a34'))*nn[...,None]*1.1; B.put(q,rc,.9)
        fade=np.clip((fbm(X,T,1.3,21,5)-.48)*5,0,1)*(1-B.F['glass'])*.55*(1-q); g3=np.array([.55,.42,.32]); B.F['col']=B.F['col']*(1-fade[...,None]*.55)+g3*fade[...,None]*.38; B.F['coat']*=1-.7*fade; B.F['rough']+=fade*.35
        sc=np.clip((fbm(X*.25,T*4,5,8,4)-.70)*20,0,1)*.22; B.put(sc*(1-B.F['glass']),'#b9b2a6',.6)
    if dirt:
        n=fbm(X,T,2.2,31,6); q=np.clip(np.exp(-d/.12)*.7+(n-.5)*1.6,0,1)*dirt; B.F['col']=B.F['col']*(1-q[...,None]*.6)+np.array(hexc('#8c7a62'))*q[...,None]*.6; B.F['coat']*=1-q*.8; B.F['rough']=np.clip(B.F['rough']+q*.4,0,1)
    if cut: cut(B)
    hf(X,L/2-T+oy,B.Z,d,B.F)
    Y=lambda t:L/2-t+oy
    if era>=1990 if sheen is None else sheen: sheen_()
    # interior
    if interior:
        y0_=cowl; y1_=min(rb,L-.25); box(0,Y((y0_+y1_)/2),.28,2*.93*float(w[(T[:,0]>y0_)&(T[:,0]<y1_)].min()),y1_-y0_,.06,mat('#0d0d0e',.9),.0)
        sm=mat(seat,.6,bump=.1); dm=mat(dash,.55)
        soft(0,Y(cowl+.33),belt-.28,W*.8,.56,.26,dm,.25); 
        box(0,Y(cowl+1.35),.4,.2,1.1,.28,dm,.04)
        ys=wt+.32 if rows>1 or bed else min(wt+.32,rb-.60)
        ring(-W*.2,Y(wt-.02),belt-.0,.18,.016,mat('#0a0a0a',.5)); cyl(-W*.2,Y(wt-.04),belt-.05,.055,.05,dm)
        R_=seatrows or [ys+i*.88 for i in range(rows)]
        for i,y in enumerate(R_):
            if i==len(R_)-1 and i and not bed: y=min(y,rb-.42)
            if i==0:
                for sx in(-1,1): 
                    soft(sx*W*.2,Y(y),.35,.5,.52,.24,sm,.3); soft(sx*W*.2,Y(y+.33),.45 if H>1.25 else .34,.5,.2,.66 if H>1.25 else H-.66,sm,.35,tilt=(-14,0)); soft(sx*W*.2,Y(y+.42),min(H-.32,1.08) if H>1.25 else H-.50,.24,.1,.17,sm,.4)
            else:
                soft(0,Y(y),.35,W*.7,.5,.24,sm,.2); soft(0,Y(y+.27),.45,W*.7,.18,max(.3,belt-.47-(.12 if y+.5>rt else -.15)),sm,.2,tilt=(-10,0))
    pm=mat(color,rough,metal,1); bk=black()
    if mirrors:
        ty=cowl+.42; mx=hw*gb+.0
        for sx in(-1,1):
            xx=sx*(hw+.07); soft(xx,Y(ty),belt-.0,.2,.11,.15,pm if mirrors is True else (chrome() if mirrors=='chrome' else bk),.55,rot=sx*-14); 
            tube([[sx*(mx-.02),Y(ty+.02),belt+.03],[xx,Y(ty),belt+.05]],.018,bk if mirrors!='chrome' else chrome())
    if wipers:
        for x0,x1 in((-.62,.05),(.0,.64)):
            x0*=hw*.95; x1*=hw*.95
            def zz(x,t): 
                tc_=cowl+wscurve*(abs(x)/(hw*gb))**2; return belt+(t-tc_)*s1+.02
            pts=[[x,Y(cowl+.055+wscurve*(abs(x)/(hw*gb))**2+.05*k),zz(x,cowl+.055+wscurve*(abs(x)/(hw*gb))**2+.05*k)] for k,x in enumerate(np.linspace(x0,x1,5))]
            tube(pts,.008,bk,6)
    if wheels:
        for wy in wheels:
            for sx in(-1,1):
                rr=wr; xs=sx*(float(np.interp(wy,T[:,0],w[:,0]))-.125)
                tube([[xs-.1,Y(wy),rr],[xs+.1,Y(wy),rr]],rr,rubber(),32)
    if rails:
        for sx in(-1,1):
            x=sx*gr*hw*.96; tube([[x,Y(t),H+(.0 if e else .035)] for t,e in((wt+.1,1),(wt+.16,0),((wt+rt)/2,0),(rt-.1,0),(rt-.02,1))],.016,black(.3) if rails=='black' else steel())
    if antenna=='fin': soft(0,Y(rt-.12),H-.03,.05,.17,.08,mat(roofcol or color,rough,metal,1),.7)
    elif antenna=='whip': tube([[hw*.8,Y(cowl-.1),.9],[hw*.8,Y(cowl-.05),1.7]],.004,chrome(),6)
    if spoiler:
        ty,h_,w_,ch,c=spoiler; mm=mat('#0f1012',.3,0,1) if c=='carbon' else pm; soft(0,Y(ty),h_,W*w_,ch,.05,mm,.12,ez=.8)
        for sx in(-1,1): box(sx*W*w_*.32,Y(ty),h_-.2,.03,ch*.5,.22,mm,.005)
    return B,Y,belt
