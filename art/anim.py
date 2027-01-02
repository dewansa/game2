"moving people and pets for the game: python3 anim.py [sh=i/3] ids...  -> spr/ID.walk.webp ... , 8 frames in one row, and ID.anim.json"
from sprites import *
import ppl,fun
CELL=dict(walk=1.3,run=1.7,carry=1.3,swim=2.5,sit=1.7)
PLAYER=dict(skin='#d9d2cc',hr=('bald','black'),hood=True)
def player(pose,**k): 
    global PARTS
    tm=cloth('#d2d2d0'); pm=cloth('#d2d2d1',700,.5); p=dict(PLAYER,topm=tm,pm=pm,shoe='#e4e2de'); p.update(k)
    if pose=='swim': p.update(hood=False,shirtless=True,sleeve='none',short=True,topm=None,shoe=PLAYER['skin'])
    ppl.person(pose,**p); PARTS=(skinm(PLAYER['skin']),tm,pm)
def light(): setup(12,exposure=.12); sun(el=57,e=3.8)
def one(px,c,f,mask=False,dy=0,cell2=None):
    reset(); light(); f(); p=f'{TMP}/{os.getpid()}.png'
    g=ground(); shoot(p,c,c,px,0,dy,transparent=True,top=200); im=Image.open(p).convert('RGBA'); mk_=None
    if mask:
        # skin red, top green, pants blue
        sc=bpy.context.scene; bpy.data.objects.remove(g,do_unlink=True)
        for o in sc.objects:
            if o.type=='LIGHT': o.hide_render=True
        for m in bpy.data.materials:
            if not m.node_tree: continue
            nt=m.node_tree; out=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None)
            if not out: continue
            e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=tuple(float(m==q) for q in PARTS)+(1,); nt.links.new(e.outputs[0],out.inputs[0])
        nt=sc.world.node_tree; nt.nodes.clear(); vt=sc.view_settings.view_transform,sc.view_settings.look,sc.view_settings.exposure; sc.view_settings.look='None'; sc.view_settings.view_transform='Raw'; sc.view_settings.exposure=0
        shoot(p,c,c,px,0,dy,transparent=True,top=200); mk_=Image.open(p).convert('RGBA'); sc.view_settings.view_transform='AgX'
    os.remove(p); return im,mk_
def strip(i,name,fs,ppm=230,mask=False,c=None,dy=0,A=None):
    c=c or CELL[name]; px=round(c*ppm/2)*2; W=Image.new('RGBA',(px*len(fs),px)); M=W.copy()
    for k,f in enumerate(fs):
        im,mm=one(px,c,f,mask,dy); W.paste(im,(k*px,0))
        if mask: M.paste(mm,(k*px,0))
    W.save(f'{OUT}/{i}.{name}.webp',quality=88,method=5,alpha_quality=95); r=dict(file=f'{i}.{name}.webp',frames=len(fs),cell=c)
    if mask: M.save(f'{OUT}/{i}.{name}.mask.webp',lossless=True,method=5); r['mask']=f'{i}.{name}.mask.webp'
    if dy: r['oy']=dy
    A[name]=r
def pose(d,fn): 
    def f(): ppl.POSE['gait']=d; fn()
    return f
def swimmer(ph):
    def f():
        a=set(bpy.data.objects); s=[math.sin(2*math.pi*(ph+q)) for q in(0,.5)]; c=[math.cos(2*math.pi*(ph+q)) for q in(0,.5)]
        # lying on the front: up in the pose is forward in the water, back is up in the air
        ppl.POSE['gait']=dict(e=[(x*.31,-.10*max(s[i],0)+.05,1.40+.24*c[i]) for i,x in enumerate((-1,1))],w=[(x*(.25+.05*s[i]),-.10*max(s[i],0)+.10,1.38+.50*c[i]) for i,x in enumerate((-1,1))],k=[(x*.09,.03*math.sin(4*math.pi*ph+i*math.pi),.5) for i,x in enumerate((-1,1))],a=[(x*.10,-.09*math.sin(4*math.pi*ph+i*math.pi),.10) for i,x in enumerate((-1,1))],fr=(8,-8))
        player('gait',hood=False,shirtless=True,sleeve='none',short=True,topm=None,shoe=PLAYER['skin'],hr=('short','black'))
        M_=Matrix.Translation((0,-1.0,.30))@Matrix.Rotation(math.radians(-88),4,'X'); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o not in a: o.matrix_world=M_@o.matrix_basis
    return f
STY=['buzz','short','mess','side','afro','curly','long','bob','pony','bun']
def overlay(i,name,f,O,c=.62,ppm=430):
    im,_=one(round(c*ppm/2)*2,c,f); im.save(f'{OUT}/{i}.{name}.webp',quality=90,method=5,alpha_quality=95); O[name]=dict(file=f'{i}.{name}.webp',cell=c)
def hatonly(**k):
    def f():
        a=set(bpy.data.objects); player('stand',hood=False,**k); bpy.context.view_layer.update()
        for o in list(bpy.data.objects):
            if o in a or o.type!='MESH': continue
            b=[o.matrix_world@Vector(c) for c in o.bound_box]; z=min(v.z for v in b); mats=[m.name for m in o.data.materials if m]
            if z<1.55 or any(m==q for q in PARTS for m in o.data.materials): bpy.data.objects.remove(o,do_unlink=True)
        for o in bpy.data.objects:
            if o not in a and o.type=='MESH': o.location.y-=.022
    return f
def go1(i):
    t=time.time(); A={}; extra={}
    if i=='n01':
        P=lambda **k:(lambda:player('gait',**k))
        strip(i,'stand',[lambda:player('stand')],mask=True,c=1.3,A=A)
        for n in('walk','run','carry'): strip(i,n,[pose(ppl.gait(k/8,n),P()) for k in range(8)],mask=True,A=A)
        strip(i,'sit',[lambda:player('sit')],mask=True,A=A); strip(i,'swim',[swimmer(k/8) for k in range(8)],mask=True,A=A)
        O={}; h=np.array([0,0,1.6])
        for s in STY: 
            def f(s=s): ppl.hair(s,'#a8a6a2','#e6e4e0',h)
            overlay(i,'hair-'+s,f,O)
        for n,k in dict(cap=dict(hat=('cap','#d2d2d0')),beanie=dict(hat=('beanie','#d2d2d0')),straw=dict(hat=('straw','#d8bc80')),glasses=dict(glasses=True)).items(): overlay(i,'wear-'+n,hatonly(**k),O)
        extra=dict(overlays=O,head={n:[0,-round(.022+(.09*1.35 if n=='run' else 0),3)] for n in('stand','walk','run','carry','sit')},skinColors=SK,hairColors=dict(black='#2a211c',brown='#5c3c22',blond='#d2b478',red='#a04a22',grey='#b4b0aa'))
    elif i[0]=='n':
        if int(i[1:])<20: return
        k=dict(ppl.NPF()[int(i[1:])-20][2]); 
        def fr(ph,kind='walk'):
            def f(): 
                q=dict(ppl.NPF()[int(i[1:])-20][2]); q.pop('pose',0); ppl.POSE['gait']=ppl.gait(ph,kind); ppl.person('gait',**q)
            return f
        strip(i,'walk',[fr(j/8) for j in range(8)],A=A)
        if i in('n32','n20','n37','n38'): strip(i,'run',[fr(j/8,'run') for j in range(8)],A=A)
    elif i in fun.STEP:
        c=1.3 if i=='k12' else .45 if i=='k14' else .65; strip(i,'walk',[(lambda j=j:fun.STEP[i](ph=j/8)) for j in range(8)],ppm=260 if i=='k12' else 560,c=c,A=A)
    elif i in('k13','k15','k17','k19'): return
    else:
        P0=ppl.pet; d=S[i]; c=d['h']
        def fr(ph):
            def f(): 
                ppl.pet=lambda **k:P0(**{**k,'ph':ph,'n':70000}); d['fn'](); ppl.pet=P0
            return f
        strip(i,'walk',[fr(j/8) for j in range(8)],ppm=230 if i<'k07' else 340,c=c,A=A)
    json.dump(dict(anim=A,**extra),open(f'{OUT}/{i}.anim','w')); print('ANIM',i,round(time.time()-t),flush=True)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:3]!='sh=']; sh=next((x[3:].split('/') for x in sys.argv if x[:3]=='sh='),None); bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(os.environ.get('TH',4))
    L=[i for i in S if S[i]['cat'] in('people','pets') and any(fnmatch.fnmatch(i,p) for p in a)]; L=[i for i in L if '-f' in sys.argv or not os.path.exists(f'{OUT}/{i}.anim')]
    if sh: L=L[int(sh[0])::int(sh[1])]
    for i in L:
        try: go1(i)
        except Exception: import traceback; print('FAIL',i); traceback.print_exc()
