import sys,os,json,html; A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; sys.path.insert(0,A); os.chdir(A)
from ppl import *
import fx
from reg import S
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
UI=json.load(open(A+'ui/ui.json')); os.makedirs(A+'page/img',exist_ok=True)
C=[('cars','Cars'),('trucks','Trucks, buses, trailers'),('boats','Boats'),('homes','Homes'),('commercial','Commercial'),('street','Street and yard'),('furniture','Furniture'),('rooms','Rooms'),('items','Items'),('people','People'),('pets','Pets'),('plants','Plants'),('water','Water'),('textures','Textures'),('effects','Weather and effects'),('scene','Your page 1'),('screen','Phone and display')]
D=[]; miss=[]
def one(a):
    i,p=a; q=f'{A}page/img/{i}.webp'; im=Image.open(p).convert('RGB')
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(p):
        m=1600 if i=='s01' else 1100; g=im.copy(); g.thumbnail((m,m),Image.LANCZOS); g.save(q,quality=88 if i=='s01' else 80,method=5)
    t=im.copy(); t=t.resize((max(1,round(t.width*330/t.height)),330),Image.LANCZOS) if t.width/t.height<2.6 else t.resize((860,max(1,round(t.height*860/t.width))),Image.LANCZOS); return i,im.size,t
for k,n in C:
    L=[(i,d['title'],d.get('sub',''),f'{A}out/r/{i}.jpg') for i,d in S.items() if d['cat']==k and k!='scene']
    if k=='scene': L=[('s01',UI[-1][1],'',A+'out/U/s01.jpg'),('s02','The same scene without the display','',A+'out/r/s01.jpg')]
    if k=='screen': L=[(i,t,s,f'{A}out/U/{i}.jpg') for i,t,s,w,h in UI[:-1]]
    for x in L:
        if not os.path.exists(x[3]): miss.append(x[0])
    L=[x for x in L if os.path.exists(x[3])]
    if not L: continue
    with ThreadPoolExecutor(3) as ex: R_=list(ex.map(one,[(x[0],x[3]) for x in L]))
    x=y=0; rowh=0; pos=[]; W=0
    for i,sz,t in R_:
        if x+t.width>3200: x=0; y+=rowh+4; rowh=0
        pos.append((x,y)); x+=t.width+4; rowh=max(rowh,t.height); W=max(W,x-4)
    H=y+rowh; sh=Image.new('RGB',(W,H))
    for (i,sz,t),p in zip(R_,pos): sh.paste(t,p)
    sh.save(f'{A}page/img/sheet-{k}.webp',quality=78,method=5)
    e=lambda s:html.escape(s)
    D.append(dict(k=k,name=n,W=W,H=H,items=[[l[0],e(l[1]),e(l[2]),sz[0],sz[1],p[0],p[1],t.width,t.height] for l,(i,sz,t),p in zip(L,R_,pos)]))
open(A+'page/data.js','w').write('// one entry per category: name, thumbnail sheet size, items [id,title,subtitle,width,height,sheet x,y,w,h]\nconst DATA=[\n'+',\n'.join(json.dumps(c,ensure_ascii=False,separators=(',',':')).replace('],["','],\n["') for c in D)+'];\n')
open(A+'page/index.html','w').write(open(A+'page/index.src.html').read()); print('missing',len(miss),miss[:400]); print(sum(len(c['items']) for c in D),'items')
