"cut-outs for the map creator: python3 sprites.py [sh=i/4] [-f] [-t] patterns...   -> spr/ID.webp, spr/ID.shadow.webp, spr/ID.json"
import sys,os,json,fnmatch,time,types
from ppl import *
import lib,reg as _r,nat,com,props,home,ppl
from reg import S
import new,fx,fun
from PIL import Image
OUT=HERE+'/spr'; TMP=OUT+'/tmp'; os.makedirs(TMP,exist_ok=True)
MODS=[m for n,m in sys.modules.items() if isinstance(m,types.ModuleType) and getattr(m,'__file__',None) and os.path.dirname(os.path.abspath(m.__file__))==HERE]+[sys.modules['__main__']]
def patch_all(name,fn):
    for m in MODS:
        if hasattr(m,name): setattr(m,name,fn)
_plane=lib.plane; nop=lambda *a,**k:None
def plane(x,y,z,sx,sy,m):
    if max(sx,sy)>=30 or (min(sx,sy)<.21 and z<.05): return None
    return _plane(x,y,z,sx,sy,m)
SKIP={'s01','n10','n11','n12','n13','t10','t11','w01'}
PPM=dict(homes=(46,1900),commercial=(44,1900),cars=(130,1000),trucks=(90,1800),boats=(90,1900),street=(170,1000),furniture=(170,1000),items=(520,640),people=(320,640),pets=(320,640),plants=(130,1000),rooms=(100,1700),floorplans=(80,1700),water=(110,1000),textures=(0,0))
UP={'cars','trucks','boats','people','pets'}
def bounds(d):
    dg=bpy.context.evaluated_depsgraph_get(); lo=np.full(3,1e9); hi=-lo
    for o in bpy.context.scene.objects:
        if o.type not in('MESH','FONT','CURVE') or o.name.startswith('sheen'): continue
        e=o.evaluated_get(dg); b=np.array([e.matrix_world@Vector(c) for c in e.bound_box]); lo=np.minimum(lo,b.min(0)); hi=np.maximum(hi,b.max(0))
    return lo,hi
def ground(cam=False,catch=False,size=900):
    o=_plane(0,0,-.004,size,size,mat('#8a8780',.9)); o.visible_camera=cam; o.is_shadow_catcher=catch; return o
SKY=(.39,.457,.672,1)
def plainsky(sc):
    "even sky light, about as strong as the photographed sky: five times faster for shadows"
    nt=sc.world.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputWorld'); b=nt.nodes.new('ShaderNodeBackground'); nt.links.new(b.outputs[0],o.inputs[0]); b.inputs[0].default_value=SKY; b.inputs[1].default_value=.75
import cars as _cars, paint
LITE,DARK='#d2d4d6','#2a2b2c'; _hex=lib.hexc; _car=_cars.car; CAP={}
_person=ppl.person
def recolor(P,to):
    "draw everything that has the paint color P in another color"
    patch_all('hexc',(lambda h:_hex(to if isinstance(h,str) and P and h.lower()==P.lower() else h)))
def spycar(**k):
    if not CAP: CAP.update(k)
    if 'color' in k and CAP.get('_p')=='find': raise LookupError(k['color'])
    return _car(**k)
def own_color(i):
    "the paint color the model was drawn with"
    if i not in paint.COL: return None
    if i in('v51','v62'): return {'v51':'#a8431f','v62':'#c8202b'}[i]
    CAP.clear(); CAP['_p']='find'; patch_all('car',spycar)
    try: reset(); S[i]['fn']()
    except LookupError as e: return e.args[0]
    finally: CAP.clear()
def lamps(i,W,H):
    "lamp centers, meters from the picture center, x to the right and y down"
    k=CAP; L=k.get('L',H); hw=k.get('W',W)/2; b=k.get('bumpd',(.1,.1)); top=-H/2+(b[0] if b else 0)*.8; bot=H/2-(b[1] if b else 0)*.8
    def c(q,fb):
        try: p=np.array(q[0][0],float); p=p[p[:,0]>.3]; return abs(p[:,0].mean())*hw,abs(p[:,1].mean())
        except Exception: return fb
    x,y=c(k.get('lights'),(.72*hw,.15)); u,v=c(k.get('tails'),(.8*hw,.12))
    if i in('v49','v50','v51','v52','v53','v60') or not k: head=[]; u,v=1.0,.05
    else: head=[[-round(x,3),round(top+y,3)],[round(x,3),round(top+y,3)]]
    return dict(head=head,tail=[[-round(u,3),round(bot-v,3)],[round(u,3),round(bot-v,3)]])
def obj(i):
    P=own_color(i) if S[i]['cat'] in('cars','trucks') else None
    try: _obj(i,P)
    finally: patch_all('hexc',_hex); patch_all('car',_car)
def _obj(i,P=None):
    d=S[i]; cat=d['cat']; t=time.time(); reset(); setup(d.get('samples',12),exposure=.12); sun(el=57,e=3.8); patch_all('plane',plane); patch_all('fill',nop); CAP.clear(); patch_all('car',spycar); recolor(P,LITE)
    sv=None
    if cat in('homes','commercial'):
        for n in('car_at','lines','walk','wheelstop','container','cars'): patch_all(n,nop)
        sv={k:v['fn'] for k,v in S.items() if k[0] in 'vb'}
        for k in sv: S[k]['fn']=nop
    if i[0]=='n' and int(i[1:])>=20: ppl.person=(lambda pose='stand',**k:_person('stand' if pose in('walk','run','phone') else pose,**k))
    try: d['fn']()
    finally:
        ppl.person=_person
        if sv:
            for k,f in sv.items(): S[k]['fn']=f
    lo,hi=bounds(d); lim=np.array([d['w'],d['h']])*(.5 if cat in('rooms','floorplans') else .85); a=np.maximum(lo[:2],-lim+[d.get('cx',0),d.get('cy',0)]); b=np.minimum(hi[:2],lim+[d.get('cx',0),d.get('cy',0)])
    pad=.02*max(b-a)+.01; a-=pad;b+=pad; w,h=b-a; c=(a+b)/2; ppm,mx=PPM[cat]; ppm=1000 if i in('p107','p112','p113','k14','k15') else 420 if i in('p110','p111','p114','k16','k17') else ppm; ppm=min(ppm,mx/max(w,h)); g=ground()
    p=f'{TMP}/{i}.png'; shoot(p,w,h,round(max(w,h)*ppm),c[0],c[1],transparent=True,top=200)
    im=Image.open(p).convert('RGBA'); A=np.array(im); ppm=im.width/w; ys,xs=np.where(A[...,3]>6); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; edge=bool(A[2:-2,[1,-2],3].max()>200 or A[[1,-2],2:-2,3].max()>200)
    im=im.crop((x0,y0,x1,y1)); cx=c[0]+((x0+x1)/2-im.width*0-A.shape[1]/2)/ppm; cy=c[1]-((y0+y1)/2-A.shape[0]/2)/ppm; w,h=im.width/ppm,im.height/ppm
    im.save(f'{OUT}/{i}.webp',quality=88,method=5,alpha_quality=95)
    # shadows, eight sun directions, seen in the object's own frame
    sc=bpy.context.scene; bpy.data.objects.remove(g,do_unlink=True); ht=float(hi[2])
    for o in sc.objects:
        if o.type in('MESH','FONT','CURVE'): o.visible_camera=False
        if o.type=='LIGHT' and o.data.type!='SUN': o.hide_render=True
    ground(True,True); side=max(w,h)+2*.68*max(ht,.02)+.1*max(w,h); cell=224 if cat in('homes','commercial','trucks','boats') else 160; sh=Image.new('RGBA',(4*cell,2*cell))
    sc.cycles.samples=20; sc.render.use_persistent_data=True; s0=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'); plainsky(sc)
    for k in range(8):
        az=math.radians(135+45*k); el=math.radians(57); v=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); s0.rotation_euler=v.to_track_quat('Z','Y').to_euler()
        q=f'{TMP}/{i}.s.png'; shoot(q,side,side,cell,cx,cy,transparent=True,top=200); al=np.array(Image.open(q).convert('RGBA'))[...,3].astype(float); al=np.clip((al-6)*1.03,0,255); B=np.zeros((cell,cell,4),np.uint8); B[...,3]=al; sh.paste(Image.fromarray(B),((k%4)*cell,(k//4)*cell))
    sh.save(f'{OUT}/{i}.shadow.webp',quality=80,method=5,alpha_quality=80); os.remove(p); os.remove(q)
    title,sub=NAMES.get(i,(d['title'],d.get('sub','')))
    meta(i,title=title,cat=cat,sub=sub,kind='object',front='up' if cat in UP else 'down',file=i+'.webp',w=round(w,3),h=round(h,3),ppm=round(ppm,2),height=round(ht,2),shadow=i+'.shadow.webp',sw=round(side,3),sh=round(side,3),ox=round(cx,4),oy=round(cy,4))
    if cat in('cars','trucks'):
        al=np.asarray(im)[...,3]>128; wd=al.sum(1); wd=wd[wd>0]; J=json.load(open(f'{OUT}/{i}.json')); J.update(body=[round(h,3),round(float(np.median(wd))/ppm,3)],**lamps(i,w,h))
        if P:
            reset(); setup(d.get('samples',12),exposure=.12); sun(el=57,e=3.8); recolor(P,DARK); d['fn'](); ground(); q=f'{TMP}/{i}.d.png'; shoot(q,A.shape[1]/ppm,A.shape[0]/ppm,max(A.shape[:2]),c[0],c[1],transparent=True,top=200)
            B=np.array(Image.open(q).convert('RGBA'))[y0:y1,x0:x1]; os.remove(q); a_=(A[y0:y1,x0:x1,:3]/255.)**2.2; b_=(B[...,:3]/255.)**2.2; ca,cd=(np.mean(_hex(v)) for v in(LITE,DARK)); m=np.clip((a_-b_).mean(-1)*ca/(ca-cd)/np.maximum(a_.mean(-1),.004),0,1); m=np.where(m<.10,0,np.clip(m*1.12,0,1))
            M=np.zeros(B.shape,np.uint8); M[...,:3]=255; M[...,3]=m*A[y0:y1,x0:x1,3]; Image.fromarray(M).save(f'{OUT}/{i}.mask.webp',quality=90,method=5,alpha_quality=95)
            cl=[P.lower()]+[x for x in paint.COL[i]]; J.update(mask=f'{i}.mask.webp',colors=list(dict.fromkeys(cl))[:10])
        json.dump(J,open(f'{OUT}/{i}.json','w'))
    print('OK',i,round(time.time()-t,1),'EDGE' if edge else '',f'{w:.1f}x{h:.1f}',flush=True)
def meta(i,**k): json.dump(k,open(f'{OUT}/{i}.json','w'))
try: NAMES={k:(v['label'],S[k].get('sub','') if k in S else '') for k,v in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/vehicles.json')).items() if 'label' in v}
except Exception: NAMES={}
for k,v in NAMES.items():
    if k in S: S[k]['title']=v[0]
# ---- ground that repeats without seams
def per(f,P):
    "draw f nine times so that it wraps"
    lib_s=lib.R.bit_generator.state
    for a in(0,1,-1):
        for b in(0,1,-1):
            lib.R.bit_generator.state=lib_s
            with at(a*P,b*P): f()
def crk(n,P,l=2.5,w=.02,seed=2): return lambda:cracks(n,P,l,w,seed=seed)
F_ill=nat.fill; rec=[]
def fillrec(m,s=30,z=0):
    rec.append(next((k for k,v in lib._m.items() if v==m),None)); return F_ill(m,s,z)
TILE={'t05':(lambda:F_ill(tex('clean_asphalt',1.2,bright=.62)),None),'t06':(lambda:(F_ill(blend('asphalt_02','asphalt_04',1.3,1.3,.35,.45,.7,bb=.75)),per(crk(14,8),8)),8),
 't07':(lambda:(F_ill(tex('Concrete034',1.6,bright=.72,tint='#e8e2d6',stain=.35,stcol='#5b554c')),[box(0,y,-.02,40,.035,.026,mat('#25231f',.9),0) for y in(-8,-4,0,4,8)],[box(x,0,-.02,.035,40,.026,mat('#25231f',.9),0) for x in(-8,-4,0,4,8)]),8),
 't08':(lambda:nat.patched(8,per),8),'t09':(lambda:F_ill(tex('asphalt_04',1.4,bright=.6)),None),'t12':(lambda:F_ill(tex('dirt_floor',1.5,bright=.72,sat=.85)),None),
 'w02':(None,14),'w03':(None,10),'w04':(lambda:F_ill(water('#2a4a3c','#3f6a58',1.6,.03,.3),200),10),'w06':(None,14)}
def tile(i):
    d=S[i]; t=time.time(); reset(); setup(d.get('samples',12),exposure=.12); sun(el=57,e=3.8); patch_all('plane',_plane); patch_all('fill',fillrec); rec.clear(); fn,P=TILE.get(i,(None,None)); (fn or d['fn'])()
    key=rec[0] if rec else next((k for k in lib._m if k[0]=='t'),None)
    if P is None:
        if key and key[0]=='t': q=DIM.get(key[1],2)*key[2]; P=q*max(1,math.ceil(2.9/q))
        else: P=6
    grassy=i in('t01','t02','t03','t04'); b=.4 if grassy else (P*.25 if (key is None or key[0]!='t') else .12*P if fn is None and i[0]=='t' and 0 else .1); px=1024 if P<=8 else 1400; 
    if grassy: P=min(P,2.8)
    N=int(px*(P+b)/P); q=f'{TMP}/{i}.jpg'; shoot(q,P+b,P+b,N,0,0,transparent=False,top=120)
    A=np.array(Image.open(q).convert('RGB')).astype(float); n=N-px; w=np.linspace(0,1,n); w=w*w*(3-2*w)
    B=A[:px].copy(); B[:n]=A[px:]*(1-w)[:,None,None]+A[:n]*w[:,None,None]; C=B[:,:px].copy(); C[:,:n]=B[:,px:]*(1-w)[None,:,None]+B[:,:n]*w[None,:,None]
    Image.fromarray(C.clip(0,255).astype(np.uint8)).save(f'{OUT}/{i}.webp',quality=88,method=5); os.remove(q)
    meta(i,title=d['title'],cat=d['cat'],sub=d.get('sub',''),kind='tile',tile=True,front='up',file=i+'.webp',w=round(P,4),h=round(P,4),ppm=round(px/P,2),height=0); print('OK',i,round(time.time()-t,1),'tile',round(P,2),key and key[0],flush=True)
def is_tile(i): return S[i]['cat']=='textures' or i in('w02','w03','w04','w06')
if __name__=='__main__':
    a=sys.argv[1:]; L=[x for x in a if not x.startswith('sh=') and x!='-f']; sh=next((x[3:].split('/') for x in a if x.startswith('sh=')),None)
    ids=[i for p in(L or ['*']) for i in S if fnmatch.fnmatch(i,p) and i not in SKIP and S[i]['cat']!='effects']; ids=list(dict.fromkeys(ids))
    if '-f' not in a: ids=[i for i in ids if not os.path.exists(f'{OUT}/{i}.json')]
    if sh: ids=ids[int(sh[0])::int(sh[1])]
    bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(os.environ.get('TH',1 if sh else 4))
    KEEP={n:getattr(m,n) for m in MODS for n in('car_at','lines','walk','wheelstop','container','cars') if hasattr(m,n)}
    for i in ids:
        for n,f in KEEP.items(): patch_all(n,f)
        try: tile(i) if is_tile(i) else obj(i)
        except Exception:
            import traceback; print('FAIL',i,traceback.format_exc()[-900:],flush=True)
