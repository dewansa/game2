"""Pack the art for the game: python3 pack.py   (reads /mnt/project-files/art, writes ../a and ../art.json)

Every picture keeps its place relative to the model's own origin (cx,cy, y down), so a new render never moves anything on the map.
Ids without a cut-out yet use the gallery picture, trimmed to the building outline or feathered.
"""
import json,os,sys,io,hashlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); OUT=H+'/../a/'; R='/mnt/project-files/'; SP=R+'art/sprites/'; PIC=R+'art/pictures/'
man=json.load(open(SP+'manifest.json')); cat=json.load(open(H+'/catalog.json')); veh=json.load(open(R+'spec/vehicles.json')); PL=json.load(open(H+'/plans.json'))
C={x['id']:x for x in cat['objs']+cat['tiles']}
PPM=dict(v=112,b=60,h=46,c=44,p=110,f=120,i=260,n=200,k=200,g=64,r=60,w=60); MAXP=dict(v=900,b=1000,h=1500,c=1500,p=420,f=400,i=200,n=400,k=300,g=520,r=1000,w=600)
SKIP={'n10','n11','n12','n13','w01','t10','t11','s01'}
def flat(im,amt=.85):
    "even out blotches: remove slow brightness and color changes, keep the grain"
    a=np.asarray(im.convert('RGB')).astype(np.float32); n=a.shape[0]; b=np.tile(a,(3,3,1)); s=n//10
    lo=np.asarray(Image.fromarray(b.astype('uint8')).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)[n:2*n,n:2*n]
    return Image.fromarray(np.clip(a-(lo-a.mean((0,1)))*amt,0,255).astype('uint8'))
def seam(im):
    a=np.asarray(im.convert('RGB')).astype(float); n,m=a.shape[:2]; b=np.roll(a,(n//2,m//2),(0,1)); y=np.abs(np.linspace(-1,1,n))[:,None]; x=np.abs(np.linspace(-1,1,m))[None]; k=np.clip((np.maximum(x,y)-.55)/.35,0,1)[...,None]
    return Image.fromarray((a*(1-k)+b*k).astype('uint8'))
def save(im,name,q=82):
    im.save(OUT+name,'WEBP',quality=q,method=5,alpha_quality=90)
def one(i):
    k=i[0]; m=man.get(i,{}); c=C.get(i,{}); v=veh.get(i,{})
    if i in SKIP or m.get('retired') or v.get('retired'): return
    f=SP+(m.get('file') or i+'.webp'); real=bool(m.get('file')) and os.path.exists(f); src=f if real else PIC+i+'.jpg'
    if not os.path.exists(src): return
    w=m.get('w') or c.get('w'); h=m.get('h') or c.get('h')
    if not w: return
    e=dict(id=i,t=v.get('label') or m.get('title') or c.get('t') or i,w=round(w,3),h=round(h,3)); im=Image.open(src)
    if m.get('kind')=='tile' or m.get('tile') or (k in 'tw' and i not in('w05','w07','w08')):
        im=im.convert('RGB')
        if not real: im=seam(im.crop((0,0,min(im.size),min(im.size))))
        im=flat(im.resize((512,512),Image.LANCZOS),.55 if i in('t24','t34','t35','t27','t30','t31','t32') else .9)
        if i=='t38': a=np.asarray(im).astype(float); im=Image.fromarray(np.clip((a-a.mean((0,1)))*.22+np.array([134,133,130]),0,255).astype('uint8'))  # polished concrete, not blotchy
        save(im,i+'.webp',86); e['tile']=1; e['a']=[int(x) for x in np.asarray(im).reshape(-1,3).mean(0)]
        return e,None
    im=im.convert('RGBA'); e['cx']=round(m.get('ox',0),3); e['cy']=round(-m.get('oy',0),3); pl=PL.get(i)
    if not pl and k=='c' and int(i[1:])>26: # neighborhood buildings: outline from the art, or its box
        pl=[[x,-y] for x,y in m['plan']] if m.get('plan') else [[a*w*.475+m.get('ox',0),b*h*.475+m.get('oy',0)] for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    if pl: e['pl']=[[x,-y] for x,y in pl]
    if not real:
        e['z']=1; M=Image.new('L',im.size,0); d=ImageDraw.Draw(M)
        if pl: s=im.width/w; d.polygon([((x+w/2)*s,(h/2-y)*s) for x,y in pl],fill=255); M=M.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1))
        elif k=='v': 
            bw,bh=im.width*.31,im.height*.445; d.rounded_rectangle((im.width/2-bw,im.height/2-bh,im.width/2+bw,im.height/2+bh),bw*.45,fill=255); M=M.filter(ImageFilter.GaussianBlur(1.5))
        elif k in 'nk': r=im.width*.3; d.ellipse((im.width/2-r,im.height/2-r*.75,im.width/2+r,im.height/2+r*.75),fill=255); M=M.filter(ImageFilter.GaussianBlur(4))
        else: z=min(im.size)*.05; d.rounded_rectangle((z,z,im.width-z,im.height-z),z*2,fill=255); M=M.filter(ImageFilter.GaussianBlur(z*.4))
        im.putalpha(M)
    e['ht']=round(m.get('height') or {'v':1.5,'b':1.5,'h':5,'c':6,'p':1,'f':.7,'i':.1,'n':1.7,'k':.5,'g':3}.get(k,1),2)
    for q in ('colors','head','tail','body','door','frames','walk'): 
        if q in m: e[q]=m[q]
    if v.get('year'): e['y']=v['year']
    s=min(1,PPM.get(k,60)*w/im.width,MAXP.get(k,500)/max(im.size)); T=(max(4,round(im.width*s)),max(4,round(im.height*s)))
    small=im.resize(T,Image.LANCZOS); save(small,i+'.webp')
    mk=SP+i+'.mask.webp'
    if os.path.exists(mk): q=Image.open(mk).convert('RGBA').split()[-1].resize(T,Image.LANCZOS); save(Image.merge('RGB',(q,q,q)),i+'.m.webp',80); e['m']=1
    for ex,q in (m.get('anim') or {}).items():
        p=SP+q['file']
        if not os.path.exists(p): continue
        fr=q.get('frames',1); im2=Image.open(p).convert('RGBA'); fh=min(im2.height,round(q['cell']*(230 if i=='n01' else 190))); S2=(fh*fr,fh); save(im2.resize(S2,Image.LANCZOS),f'{i}.{ex}.webp'); r=dict(n=fr,c=q['cell'])
        if q.get('mask') and os.path.exists(SP+q['mask']): save(Image.open(SP+q['mask']).convert('RGB').resize(S2,Image.LANCZOS),f'{i}.{ex}.m.webp',82); r['m']=1
        e.setdefault('an',{})[ex]=r
    if m.get('overlays'):
        e['ov']={}
        for nm,q in m['overlays'].items():
            q=q if isinstance(q,dict) else dict(file=q); p=SP+q['file']
            if os.path.exists(p): im2=Image.open(p).convert('RGBA'); im2.thumbnail((160,160),Image.LANCZOS); save(im2,f'{i}.{nm}.webp'); e['ov'][nm]=[q.get('w') or q.get('cell'),q.get('h') or q.get('cell')]
        e['headAt']=m.get('head'); e['hairColors']=m.get('hairColors')
    sh=SP+(m.get('shadow') or i+'.shadow.webp')
    if real and os.path.exists(sh):
        q=Image.open(sh).convert('RGBA').split()[-1]; W=1024 if k in 'hc' else 640 if k in 'gvb' else 384; q=q.resize((min(W,q.width),min(W,q.width)//2),Image.LANCZOS); save(Image.merge('RGB',(q,q,q)),i+'.s.webp',60); e['sw']=round(m.get('sw') or w,3)
    a=np.asarray(im.resize((24,24))).astype(float); al=a[...,3:]; e['a']=[int(x) for x in (a[...,:3]*al).sum((0,1))/max(1,al.sum())]
    im.thumbnail((124,124) if k in 'hcvbg' else (60,60),Image.LANCZOS); return e,im
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); ids=sorted(set(man)|set(C)); L=[]
    with ProcessPoolExecutor(4) as ex: L=[x for x in ex.map(one,ids,chunksize=4) if x]
    # small atlas: used while the full picture loads and when zoomed far out
    N=2048; at=Image.new('RGBA',(N,N),(0,0,0,0)); x=y=rh=0; art={}
    for e,t in sorted(L,key=lambda q:-(q[1].height if q[1] else 0)):
        if t:
            if x+t.width+4>N: x=0; y+=rh+4; rh=0
            if y+t.height>N: print('atlas full at',e['id']); art[e['id']]=e; continue
            at.paste(t,(x+2,y+2)); e['l']=[x+2,y+2,t.width,t.height]; x+=t.width+4; rh=max(rh,t.height)
        art[e['id']]=e
    save(at,'atlas.webp',80); json.dump(dict(sorted(art.items())),open(H+'/../art.json','w'),separators=(',',':'),ensure_ascii=False)
    print(len(art),'pictures,',sum(1 for e in art.values() if e.get('z')),'stand-ins,',round(sum(os.path.getsize(OUT+f) for f in os.listdir(OUT))/1e6,1),'MB; atlas used to',y+rh)
