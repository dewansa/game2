"""Pack the art for the map creator.

  python3 build_assets.py [ART_DIR]      (default /mnt/project-files)

Reads   ART_DIR/art/sprites/manifest.json   cut-outs, shadows and tiles from the art thread
        ART_DIR/art/pictures/ID.jpg         used as a stand-in until an id has a cut-out
        ART_DIR/spec/vehicles.json          vehicle names and years
Writes  ../web/p/*.json   packs of base64 WebP pictures, about 25 files instead of 1300
        ../web/catalog.json                 one entry per id: name, size in meters, pack
"""
import sys,os,json,io,base64
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../web'; R=sys.argv[1] if len(sys.argv)>1 else '/mnt/project-files'
SP=R+'/art/sprites/'; PIC=R+'/art/pictures/'
man=json.load(open(SP+'manifest.json')) if os.path.exists(SP+'manifest.json') else {}
veh=json.load(open(R+'/spec/vehicles.json')); old=json.load(open(H+'/standins.json'))
CAT={'v':'vehicles','b':'boats','h':'homes','c':'commercial','p':'street','f':'furniture','i':'items','n':'people','k':'pets','g':'plants','t':'textures','w':'water'}
SKIP={'n10','n11','n12','n13','w01','w06','w07','t10','t11','t09'} # customize-character strips and scenes, not things to place
MAXPX={'h':900,'c':900,'v':560,'b':640,'g':420,'f':300,'p':300,'n':200,'k':180,'i':150}
STAND_H={'v':1.5,'b':1.5,'h':5,'c':6,'p':1,'f':.7,'i':.1,'n':1.7,'k':.5,'g':3}
def b64(im,q=80):
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=5,alpha_quality=88); return base64.b64encode(b.getvalue()).decode()
def fit(im,m): im=im.copy(); im.thumbnail((m,m),Image.LANCZOS); return im
def seamless(im):
    # cross-fade with a half-shifted copy, so a stand-in repeats without a hard line
    a=np.asarray(im.convert('RGB')).astype(float); n,m=a.shape[:2]; b=np.roll(a,(n//2,m//2),(0,1))
    y=np.abs(np.linspace(-1,1,n))[:,None]; x=np.abs(np.linspace(-1,1,m))[None]; d=np.maximum(x,y); k=np.clip((d-.55)/.35,0,1)[...,None]
    return Image.fromarray((a*(1-k)+b*k).astype('uint8'))
def feather(im):
    n=im.size; m=Image.new('L',n,0); e=max(4,int(min(n)*.07)); m.paste(255,(e,e,n[0]-e,n[1]-e)); m=m.filter(ImageFilter.GaussianBlur(e*.45)); im=im.convert('RGBA'); im.putalpha(m); return im
def outline(im,w,h):
    """Footprint of a cut-out in meters, as a simple polygon from its alpha: used as the bare floor plan."""
    a=np.asarray(im.split()[-1])>128; hh,ww=a.shape
    if a.mean()>.93 or a.mean()<.05: return None
    ys,xs=np.where(a); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    return [round((x0/ww-.5)*w,2),round((y0/hh-.5)*h,2),round((x1/ww-.5)*w,2),round((y1/hh-.5)*h,2)]
ids=sorted(set(old)|set(man)); obj=[]; tiles=[]; packs=defaultdict(dict); th={}
def one(i):
    k=i[0]; m=man.get(i,{}); o=old.get(i,{})
    if k not in CAT or i in SKIP and i not in man: return
    if m.get('kind') in ('scene','ui'): return
    v=veh.get(i,{}); name=v.get('label') or m.get('title') or m.get('name') or o.get('title') or i
    ret=bool(m.get('retired') or v.get('retired')); f=SP+(m.get('file') or i+'.webp'); real=bool(m) and os.path.exists(f)
    if ret and not real and not os.path.exists(PIC+i+'.jpg'): return
    w=m.get('w') or o['w']; h=m.get('h') or o['h']; tile=m.get('kind')=='tile' or m.get('tile') or (not m and k in 'tw' and i!='w08')
    e=dict(id=i,t=name,c=CAT[k],w=round(w,3),h=round(h,3)); sub=m.get('sub') or o.get('sub')
    if sub: e['s']=sub
    if ret: e['x']=1
    if v.get('year'): e['y']=v['year']
    if not real: e['z']=1
    im=Image.open(f if real else PIC+i+'.jpg')
    if tile:
        im=im.convert('RGB')
        if not real:
            if i in('t05','t06','t07','t08'): im=im.crop((int(im.width*.14),0,int(im.width*.45),int(im.width*.31))); e['w']=e['h']=round(w*.31,2)
            if i=='w04': im=im.crop((int(im.width*.36),int(im.height*.3),int(im.width*.66),int(im.height*.6))); e['w']=e['h']=6
            im=seamless(im)
        n=512; im=im.resize((n,n),Image.LANCZOS); a=np.asarray(im).reshape(-1,3).mean(0); e['a']='#%02x%02x%02x'%tuple(int(q) for q in a)
        return e,dict(i=b64(im,82)),b64(fit(im,96),70),True
    if o.get('land') and not real: im=im.transpose(Image.ROTATE_90) # gallery shows long ones sideways
    im=im.convert('RGBA') if real else feather(im)
    e['ht']=round(m.get('height') or STAND_H.get(k,1),2)
    if m.get('front'): e['f']=m['front'][0]
    if k in 'hcv':
        q=outline(im,w,h)
        if q: e['o']=q
    if m.get('plan'): e['pl']=[[round(x,2),round(y,2)] for x,y in m['plan']] # outer walls, for the bare floor plan
    p=dict(i=b64(fit(im,MAXPX.get(k,300)))); a=np.asarray(im.resize((32,32))).astype(float); al=a[...,3:]; c=(a[...,:3]*al).sum((0,1))/max(1,al.sum()); e['a']='#%02x%02x%02x'%tuple(int(q) for q in c)
    s=SP+(m.get('shadow') or i+'.shadow.webp')
    if real and os.path.exists(s):
        q=Image.open(s).convert('RGBA'); q=q.resize((640,max(8,round(q.height*640/q.width))),Image.LANCZOS) if q.width>640 else q; p['s']=b64(q,60); e['sw']=m.get('sw') or w; e['sh']=m.get('sh') or h
    return e,p,b64(fit(im,112),72),False
with ThreadPoolExecutor(4) as ex: L=[x for x in ex.map(one,ids) if x]
size=defaultdict(int); num=defaultdict(int)
for e,p,t,isT in L:
    k='tiles' if isT else e['c']; n=len(p['i'])+len(p.get('s',''))
    if size[k]+n>1_600_000: num[k]+=1; size[k]=0
    size[k]+=n; e['p']=f'{k}-{num[k]+1}'; packs[e['p']][e['id']]=p; th[e['id']]=t; (tiles if isT else obj).append(e)
os.makedirs(W+'/p',exist_ok=True)
for f in os.listdir(W+'/p'): os.remove(W+'/p/'+f)
dump=lambda p,d: open(W+'/'+p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
for k,d in packs.items(): dump(f'p/{k}.json',d)
dump('p/thumbs.json',th)
open(W+'/catalog.json','w').write('{"objs":[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in obj)+'\n],"tiles":[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':')) for e in tiles)+'\n]}\n')
print(len(obj),'objects',len(tiles),'tiles',sum(1 for e in obj+tiles if e.get('z')),'stand-ins',len(packs)+1,'packs',round(sum(os.path.getsize(W+'/p/'+f) for f in os.listdir(W+'/p'))/1e6,1),'MB')
