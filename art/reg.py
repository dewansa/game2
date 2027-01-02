import sys,os,time,json
from lib import *
import lib
S={}
def reg(id,title,cat,w,h,ground=None,land=False,px=1000,**k):
    def d(fn): S[id]=dict(fn=fn,title=title,cat=cat,w=w,h=h,ground=ground,land=land,px=px,**k); return fn
    return d
def water(c='#0b3a44',c2='#0d5560',s=1,rough=.04,strength=.35,deep=True):
    key=('w',c,c2,s,strength)
    if key in lib._m: return lib._m[key]
    m,nt,b=lib._new(key);N=nt.nodes;L=nt.links; g=N.new('ShaderNodeNewGeometry'); h=[]
    q=N.new('ShaderNodeMapping'); q.inputs['Scale'].default_value=(1,1.7,1); q.inputs['Rotation'].default_value[2]=.6; L.new(g.outputs['Position'],q.inputs[0])
    for sc,det in((.55*s,4),(2.6*s,6)):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=.6; L.new(q.outputs[0],n.inputs['Vector']); h.append(n)
    a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.35; L.new(h[1].outputs[0],a.inputs[0]); L.new(h[0].outputs[0],a.inputs[2])
    u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=strength; u.inputs['Distance'].default_value=.6/s; L.new(a.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*hexc(c),1); x.inputs[7].default_value=(*hexc(c2),1)
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.65; L.new(h[0].outputs[0],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(x.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; return m
G={'lot':lambda:blend('asphalt_04','asphalt_02',1.6,1.6,.12,.42,.75,ba=.62),'asphalt':lambda:tex('asphalt_02'),'newroad':lambda:tex('clean_asphalt',bright=.8),'concrete':lambda:tex('concrete_floor_worn_001',2),'pave':lambda:tex('concrete_pavement'),
 'grass':lambda:blend('Grass004','Grass001',1,1,.3),'lawn':lambda:blend('Grass001','Grass004',1.2,1.2,.22,.42,.62,ba=1.25,bb=.95),'dirt':lambda:tex('dirt_floor',1.5),'sand':lambda:blend('Ground080','Ground054',1.4,1.4,.3),'gravel':lambda:tex('gravel_floor'),
 'drygrass':lambda:blend('withered_grass','Grass004',1.2,1.2,.3,.45,.7,ta='#d8c890',tb='#e8d890'),'wood':lambda:tex('laminate_floor_02',1),'oak':lambda:tex('oak_wood_planks',1),'tile':lambda:tex('Tiles074',.8,bright=1.0),'kitchen':lambda:tex('interior_tiles',.8,bright=1.1),
 'water':lambda:water(),'garage':lambda:tex('concrete_floor_worn_001',1),'counter':lambda:tex('granite_tile',.6,rough=.2),'plain':lambda:tex('Concrete034',1.4,bright=.6),'table':lambda:tex('oak_veneer_01',.8,tint='#c08a60',bright=.95)}
def go(ids,tag='',out='out/r',px=None):
    os.makedirs(HERE+'/'+out,exist_ok=True)
    for i in ids:
        d=S[i]; t=time.time(); reset(); setup(d.get('samples',12),exposure=d.get('exposure',.12),night=d.get('night',False))
        if not d.get('nosun'): sun(az=225 if d['land'] else 135,el=d.get('el',57),e=d.get('sun',3.8))
        try: 
            d['fn']()
            if d['ground']: plane(0,0,0,max(400 if d['ground']=='water' else 0,d['w']*3),max(400 if d['ground']=='water' else 0,d['h']*3),G[d['ground']]())
            p=f'{HERE}/{out}/{i}.jpg'; P=px or round(d['px']*.88); shoot(p,d['w'],d['h'],P,d.get('cx',.0),d.get('cy',0))
            if d['land']:
                from PIL import Image
                Image.open(p).transpose(Image.ROTATE_270).save(p,quality=93)
            print('OK',i,round(time.time()-t,1),flush=True)
        except Exception as e:
            import traceback; print('FAIL',i,traceback.format_exc()[-700:],flush=True)
def main():
    a=sys.argv[1:]; px=None; sh=None; force=False; L=[]
    import fnmatch
    for x in a:
        if x.startswith('px='): px=int(x[3:])
        elif x.startswith('sh='): sh=[int(v) for v in x[3:].split('/')]
        elif x=='-f': force=True
        else: L.append(x)
    out='out/p' if px else 'out/r'
    ids=[i for i in S if not L or any(fnmatch.fnmatch(i,p) for p in L)]
    if sh: ids=ids[sh[0]::sh[1]]
    if not force and not px: ids=[i for i in ids if not os.path.exists(f'{HERE}/{out}/{i}.jpg')]
    bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(os.environ.get('TH',2)) if sh else 4
    go(ids,px=px,out=out)
def sheet(ids,out,cols=6,cell=330,src='out/p'):
    from PIL import Image,ImageDraw
    ims=[]
    for i in ids:
        p=f'{HERE}/{src}/{i}.jpg'
        if os.path.exists(p): im=Image.open(p); im.thumbnail((cell,cell)); ims.append((i,im))
    rows=-(-len(ims)//cols); s=Image.new('RGB',(cols*cell,rows*cell),'#fff'); dr=ImageDraw.Draw(s)
    for k,(i,im) in enumerate(ims): s.paste(im,((k%cols)*cell+(cell-im.width)//2,(k//cols)*cell+(cell-im.height)//2)); dr.text(((k%cols)*cell+4,(k//cols)*cell+2),i,fill='#f0f',stroke_width=2,stroke_fill='#fff')
    s.save(out,quality=90)
