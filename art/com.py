from bld import *
from boats import cleat,wheel
def C_(id,t,sub,w,h,g='lot',**k): return reg(id,t,'commercial',w,h,g,sub=sub,px=1100,**k)
def icon(name,x,y,z,r,col='#1d5aa6',rim='#f4f4f1'):
    "simple modern roof badge: colored disc, thin light rim, white pictogram (Material Icons, Apache 2.0)"
    k=('icon',name)
    if k not in lib._m:
        m,nt,b=lib._new(k); N=nt.nodes; t=N.new('ShaderNodeTexImage'); p=f'{HERE}/icons/{name}.png'; t.image=next((i for i in bpy.data.images if i.filepath==p),None) or bpy.data.images.load(p); u=N.new('ShaderNodeUVMap'); nt.links.new(u.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Alpha']); b.inputs['Base Color'].default_value=(.9,.9,.88,1); b.inputs['Roughness'].default_value=.45
    cyl(x,y,z,r,.10,mat(rim,.4),72,.02); cyl(x,y,z+.02,r*.93,.10,mat(col,.38,noise=.05,nscale=1),72,.01); s=r*.62; h=z+.128
    mk([[x-s,y-s,h],[x+s,y-s,h],[x+s,y+s,h],[x-s,y+s,h]],[[0,1,2,3]],lib._m[k],uv=np.array([[0,0],[1,0],[1,1],[0,1]]))
ICON={'ValueMart':('shopping_cart','#1d5aa6'),'EMERGENCY':('local_hospital','#c01818'),'POLICE':('local_police','#1c3a72'),'FIRE STATION':('local_fire_department','#b01a14'),'EL CAPITAN BANK':('account_balance','#2f6a58'),'DINER':('restaurant','#c4242a'),'PIZZA':('local_pizza','#b8201c'),'ELITE AUTOS':('directions_car','#2a2c30'),'Furnitri':('chair','#45604f'),'PETGO':('pets','#2f6a4a'),
 'MOTEL':('hotel','#a8325a'),'FERRY':('directions_boat','#1c4a78'),'AUTO REPAIR':('car_repair','#a03020'),'MARKET':('storefront','#2f6f5a'),'SALON':('content_cut','#8a2f3a'),'BOOKS':('menu_book','#2f4f8a'),'BAKERY':('bakery_dining','#a8702a'),'GAMES':('sports_esports','#5a3a7a'),'GYM':('fitness_center','#2a7a8a'),'EZmove':('local_shipping','#e06a18'),'PAINT':('format_paint','#d09a10')}
def sign(s,x,y,z,size,c='#1b1b1d',rot=0,bg=None,w=None,d=None):
    "roofs show an icon, never words; places like schools and homes show nothing"
    if s in ICON: icon(ICON[s][0],x,y,z,max(1.0,size*1.15),ICON[s][1])
def walk(x,y,w,d): slab(x,y,w,d,tex('concrete_pavement',1.5),.12,.03)
def wheelstop(x,y,rot=0): box(x,y,0,1.7,.15,.12,mat('#b5b2a8',.8,noise=.2),.03,rot)
def cars(sp,scale=1):
    for id,x,y,r,*c in sp: car_at(id,x,y,r,*c)
def roofstuff(x,y,w,d,h,n=2,seed=1):
    r=np.random.default_rng(seed); X=np.linspace(-w/2+2.2,w/2-2.2,n)
    for i,xx in enumerate(X): ac(x+xx,y+r.uniform(-.15,.25)*d,h,1.5,2.4 if i%2 else 1.4,2 if i%2 else 1,rot=90*(i%2))
    for k in range(max(2,n)): vent(x+r.uniform(-.42,.42)*w,y+r.uniform(-.4,.4)*d,h,.13)
    hatch(x+w/2-1.6,y+d/2-1.6,h)
@C_('c01','Gas station','',26,24)
def f():
    walk(0,7.6,19,7.4); flat(0,8,14,6,3.8,WH(),par=.35,cop='#c9c6bd'); roofstuff(1,8,11,5,3.8,2)
    m=smat('#dcdcd6','#8d8a80',.6,.5,.45); w,d=15,8.6; box(0,-3.6,4.9,w,d,.75,mat('#b3161c',.35,0,.6),.05); box(0,-3.6,5.62,w-.5,d-.5,.05,m,.01)
    for x in(-5.6,5.6):
        for y in(-6.2,-1.0): cyl(x,y,5.66,.16,.03,mat('#8f918f',.5,.5)); cyl(x,y,0,.17,4.9,steel())
    icon('local_gas_station',0,-3.6,5.68,1.75,'#b3161c')
    for x in(-3.6,0,3.6): slab(x,-3.6,1.1,6.2,tex('concrete_pavement',1),.15)
    cars([('v16',9.4,-3.2,180),('v20',10.2,8.6,0)]); [cyl(-9.6+i*1.3,-9.9,0,.45,.03,mat('#3c4a58',.5,.6)) for i in range(3)]; 
    for y in(5,8,11): plane(8.6 if 0 else 11.6,y,.012,3,.11,mat('#d8d8d2',.7))
def lot(n,y,x=0,occ=(),rot=0):
    lines(x,y,n)
    for i,id,r,*c in occ: car_at(id,x+(i-(n-1)/2)*2.6,y+R.uniform(-.2,.2),r,*c); 
@C_('c02','ValueMart supermarket','',46,42)
def f():
    walk(0,7,38,22); flat(0,8,36,19,6.5,WH(),par=.6,cop='#c4c2ba'); roofstuff(-2,9.5,30,12,6.5,5); [skyl(-12+i*6,5.4,6.5,1.4,2.4) for i in range(5)]; duct(-9,11,3,11,6.5,.6)
    box(0,-2.6,4.2,13,3,.5,mat('#1d5aa6',.4),.05); sign('ValueMart',0,1.6,6.5,1.9,'#f2f2ee'); lot(16,-9.5,0,[(1,'v29',0),(3,'v20',180),(6,'v17',0),(9,'v28',0),(10,'v23',180),(13,'v04',0)]); lot(16,-16.8,0,[(0,'v16',0),(4,'v34',0),(8,'v14',180),(12,'v31',0)]); [box(-20,-8-i*.35,0,.6,.9,.9,steel(),.02) for i in range(0)]
@C_('c03','Paint shop','Repaint your vehicles here',24,22)
def f():
    m=tex('box_profile_metal_sheet',1.6,tint='#7f8b96',bright=1.4,sat=.2); gable(0,3.5,17,11,4.6,1.2,m,ov=.25,capm=mat('#8b949c',.4,.5),walls=tex('corrugated_iron_02',1)); [turb(x,3.5,5.8) for x in(-5,0,5)]; [cyl(x,6.2,4.8,.32,1.4,steel()) for x in(-3,3)]
    with at(0,.3,0): 
        pass
    cs=['#c01818','#e07a10','#e2c414','#2c9a3c','#1c62b4','#6a2a94']
    slab(0,-4.4,17,5,tex('concrete_floor_worn_001',2),.03); [soft(-6.6+i*2.6+R.uniform(-.3,.3),-3.4+R.uniform(-1.2,.4),-.06,R.uniform(.7,1.3),R.uniform(.5,1),.1+.004,mat(c,.35),.95,nz=.12,rot=R.uniform(0,90)) for i,c in enumerate(cs)]
    [cyl(9.5+(i%2)*.7,-1+i*.36,0,.28,.85,mat(c,.4,.2)) for i,c in enumerate(cs)]; box(-3.6,1.0,4.55,2.7,2.7,.85,mat('#4a4f55',.6),.03); sign('PAINT',-3.6,1.0,5.42,1.05); car_at('v06',-4,-7,0); car_at('v17',4.2,-7,180)
def helipad(x,y,z,r=6):
    cyl(x,y,z,r,.25,mat('#5d6266',.8,noise=.12,nscale=1)); ring(x,y,z+.25,r-.7,.09,mat('#e2e2dc',.6)); text('H',r*.95,x,y,z+.26,mat('#e2e2dc',.6),.004); [cyl(x+(r-.2)*math.cos(a),y+(r-.2)*math.sin(a),z+.24,.1,.08,lamp('#30d060',.4)) for a in np.arange(12)*np.pi/6]
@C_('c04','Hospital','You wake up here at zero health',50,42)
def f():
    walk(0,3,46,30); flat(-8,8,26,16,18,WH(),par=.7,cop='#cfcfca'); flat(12,4,16,24,12,WH(),par=.7,cop='#cfcfca'); flat(-8,-5,20,10,5,GR(),par=.4,cop='#cfcfca'); helipad(-12,8,18,6); roofstuff(-1,8,8,12,18,2); roofstuff(12,6,14,16,12,3,4); 
    icon('local_hospital',12,-3.6,12,2.6,'#1a7a4c')
    box(-8,-11,3.6,8,4,.5,mat('#c01818',.4),.05); lines(8,-16.5,11); 
    with at(-3,-16,0): S['v58']['fn']()
    cars([('v16',4,-16.4,0),('v30',14.5,-16.6,0),('v21',9.2,-16.4,180)])
@C_('c05','Police station','',36,34)
def f():
    walk(0,5,30,20); flat(0,6,26,14,7.5,WH(),wall=tex('red_brick_03',1),par=.6,cop='#a8a59c'); flat(-7,-3,10,5,4.2,BT(),wall=tex('red_brick_03',1),par=.4,cop='#a8a59c'); roofstuff(3,8,18,8,7.5,3); tube([[-10,10,7.5],[-10,10,16]],.08,steel()); [tube([[-10.8,10,12+i],[-9.2,10,12+i]],.03,steel()) for i in range(3)]; sign('POLICE',4,2.2,7.5,2.1,'#1c3a72'); lines(0,-11,11)
    for i,p in enumerate(('v37','v41','v40')): 
        with at(-10.4+i*2.6,-11): S[p]['fn']()
    with at(7.8,-11): S['v39']['fn']()
@C_('c06','Fire station','',34,32)
def f():
    walk(0,5,30,18); b=tex('red_brick_03',1); flat(-3,5,18,15,7,BT(),wall=b,par=.6,cop='#b0aca2'); flat(10,5,8,12,4.4,WH(),wall=b,par=.4,cop='#b0aca2'); box(-10,10.5,7,4,4,6,b,.02); plane(-10,10.5,13.01,4,4,BT()); roofstuff(-1,7,12,8,7,2); ac(10,7,4.4,1.4,2); sign('FIRE STATION',-3,.3,7,1.35,'#f0e8dc'); slab(-3,-8.5,17,12,tex('concrete_floor_worn_001',2.5),.03)
    with at(-6.4,-9,180): S['v59']['fn']()
    [plane(x,-4.2,.04,.2,3,mat('#d8b020',.7)) for x in(-11,-3,5)]
@C_('c07','El Capitan Bank','',26,26,'pave')
def f():
    st=tex('white_stucco',1,tint='#e6dcc8'); flat(0,2,18,15,8,WH(),wall=st,par=.9,cop='#d6cbb4',pw=.6); hip(0,3,6,6,8.6,1.6,mat('#5b8a78',.55,.3,noise=.25,nscale=2),ov=0,capm=mat('#4c7a68',.5,.3),gut=False); gable(0,-7,9,3.6,7.4,1.3,mat('#d6cbb4',.7,noise=.1),ov=.2,rot=90 if 0 else 0,gut=False); [cyl(x,-8.7,0,.38,7,st) for x in(-4,-2,2,4)]; [box(0,-9.6-i*.4,0,9.6,.42,.6-i*.17,tex('brushed_concrete',1,bright=1.2),.01) for i in range(3)]; ac(-6,6,8,1.4,1.4,1); ac(6,6,8,1.4,1.4,1); sign('EL CAPITAN BANK',0,-1.7,8,1.15,'#6a5320'); [bush(x,-10,.7) for x in(-8,-6.6,6.6,8)]
@C_('c08','Diner','',24,20)
def f():
    walk(0,2,20,12); box(0,2.6,0,17,7,3.6,mat('#c6cacd',.25,.9),1.2,seg=8); box(0,2.6,3.55,15.4,5.4,.14,smat('#d9d5c8','#8b8470',.7,.7),.5); [box(0,2.6+s*3.0,3.3,14.6,.14,.3,mat('#c4242a',.3,0,1),.05) for s in(-1,1)]; ac(-4,3.4,3.7,1.4,2,2,90); cyl(3,4,3.7,.4,.7,steel()); vent(5.4,2,3.7); sign('DINER',.6,1.7,3.7,1.7,'#c4242a'); lot(8,-6.4,0,[(1,'v14',0),(3,'v18',0),(6,'v12',180)])
@C_('c09','Pizza place','',18,18,'pave')
def f():
    b=tex('red_brick_03',1); flat(0,2.4,12,10,4.4,BT(),wall=b,par=.5,cop='#b0a898'); chimney(3.8,5,4.4,1.8,1,1); ac(-3.6,4.6,4.4,1.4,1.4,1); cyl(.4,5.4,4.4,.35,.9,steel())
    n=12
    for i in range(n): quad([[-6+i,-2.7,3.4],[-5+i,-2.7,3.4],[-5+i,-4.3,2.6],[-6+i,-4.3,2.6]],mat('#1f7a3a' if i%3==0 else '#eceae0' if i%3==1 else '#b8201c',.85))
    sign('PIZZA',-1,.4,4.4,1.7,'#b8201c'); [(parasol(x,-6.6,1.1,'#b8201c','#ece6d8'),[cyl(x+.9*math.cos(a),-6.6+.9*math.sin(a),.4,.2,.05,tex('oak_veneer_01',.5)) for a in(.7,2.3,3.9,5.5)]) for x in(-4,0,4)]
@C_('c10','Elite Autos showroom','',36,30,'pave')
def f():
    flat(0,5,28,13,6,WH(),wall=mat('#18242c',.1,.2,1),par=.4,cop='#1c1e21'); box(0,-2.8,5.4,28,3,.3,mat('#1c1e21',.3,0,.8),.04); [skyl(-9+i*6,6,6,4,2.4) for i in range(4)]; ac(-11,9.6,6,1.4,2,2,90); ac(11,9.6,6,1.4,2,2,90); sign('ELITE AUTOS',0,1.2,6,1.7,'#2a2c30'); [cyl(x,-9,0,2.9,.18,mat('#2a2c30',.2,0,1),64) for x in(-10.5,0,10.5)]
    with at(0,0,0,.18): cars([('v05',-10.5,-9,25),('v08',0,-9,0),('v09',10.5,-9,-25)])
@C_('c11','Furnitri furniture store','',40,30)
def f():
    walk(0,4,36,20); flat(0,5,34,17,9,WH(),wall=mat('#55705f',.5),par=.7,cop='#55705f'); roofstuff(4,7,22,10,9,4,3); [skyl(-12+i*4,0,9,1.2,1.8) for i in range(3)]; box(-9,-4.6,5,10,3,.5,mat('#45604f',.4),.05); sign('Furnitri',-9,3.6,9,1.7,'#f0ece0'); lot(13,-10.6,0,[(2,'v33',0),(5,'v28',0),(9,'v24',180)])
@C_('c12','PetGo shelter','',26,24,'lawn')
def f():
    m=tex('grey_roof_01',1,tint='#a8b8a8',bright=1.4); hip(-2,3,15,9,3.4,2,m); gable(3.4,-1.8,4.4,5,3.3,1.3,m,rot=90); [skyl(x,.6,4.2,1,.8) for x in(-7.4,1.6)]; front(3.4,-11,-4.6,1.8); 
    for i in range(5):
        x=-8.4+i*2.1; slab(x,9.2,2.0,3,tex('concrete_floor_worn_001',2),.05); [tube([[x+s*1.03,7.7,1.6],[x+s*1.03,10.7,1.6]],.025,steel()) for s in(-1,1)]; tube([[x-1,10.7,1.6],[x+1,10.7,1.6]],.025,steel()); box(x-.4,8.5,0,.8,.8,.6,tex('oak_veneer_01',.6),.02); cyl(x+.5,10,.05,.14,.07,steel())
    sign('PETGO',-2.6,-.9,4.9,1.2,'#f2f0e6',bg='#2f6a4a',w=5.4,d=1.7); [bush(x,-2.6,.5,flowers='#e0a020') for x in(-8,-6.6,-5.2,-3.8)]; slab(9.6,-4,5,14,tex('asphalt_02',1),.03)
@C_('c13','Warehouse','',42,30,'concrete')
def f():
    m=tex('corrugated_iron_02',1.6,bright=1.2); gable(0,5,34,17,8,1.8,m,ov=.2,capm=mat('#9aa0a2',.4,.6),walls=m); [turb(-13+i*5.2,5,9.75) for i in range(6)]; 
    for i in range(6): slope([[-14+i*5.2,-1.6,8.55],[-12.8+i*5.2,-1.6,8.55],[-12.8+i*5.2,3.4,9.62],[-14+i*5.2,3.4,9.62]],mat('#c8d2d0',.35,alpha=.9),(1,0),.02)
    for x in(-10,-3,4): box(x,-4.4,1.2,3.6,1.8,.12,mat('#3a3d40',.7),.03)
    with at(-10,-11,180): S['v43']['fn']()
    container(6,-9,0,6.06,'#1f5a8c',90); container(13.4,-9,0,6.06,'#9a2a1c',90); container(8,-12,0,6.06,'#2e6e4a',84)
@C_('c14','Office tower','',34,34,'pave')
def f():
    g=mat('#14222c',.08,.4,1); flat(0,0,28,28,9,GR(),wall=g,par=.5,cop='#b8bcbe'); flat(0,0,22,22,60,WH(),wall=g,par=1.2,cop='#a9aeb1',pw=.5); flat(0,2,12,10,64,BT(),wall=mat('#8d9295',.5,.4),par=.5,cop='#a9aeb1'); [fan(x,y,64.4,1.3) for x in(-3.6,0,3.6) for y in(.2,3.8)]; duct(-8,-6,8,-6,60,.7); ac(-8,2,60,1.6,4,3); ac(8,2,60,1.6,4,3); tube([[8.6,8.6,60],[8.6,8.6,74]],.1,steel()); dish(-8.6,8.4,60,.9)
    [bush(x,y,.7,z=9) for x in(-12.4,12.4) for y in(-9,-4,1,6,10)]
@C_('c15','School','',46,36,'lawn')
def f():
    b=tex('red_brick_03',1); flat(0,9,38,10,7.5,WH(),wall=b,par=.5,cop='#b5b0a5'); flat(-14,-3,10,14,7.5,WH(),wall=b,par=.5,cop='#b5b0a5'); flat(12,-2,14,12,9.5,WH(),wall=b,par=.5,cop='#b5b0a5'); roofstuff(0,9,30,6,7.5,4); roofstuff(-14,-4,6,10,7.5,2); roofstuff(12,-2,10,8,9.5,2,5); slab(-1.4,-2.5,14,12,tex('brick_pavement_02',1.3),.05); slab(-1.4,-13,3,9,tex('concrete_pavement',1.4)); slab(12,-13.4,13,7.2,tex('asphalt_02',1.4),.03); 
    w=mat('#dcdcd6',.7); [tube([[5.8,y,.05],[18.2,y,.05]],.03,w) for y in(-16.6,-10.2)]; [tube([[x,-16.6,.05],[x,-10.2,.05]],.03,w) for x in(5.8,12,18.2)]; ring(12,-13.4,.05,1.3,.03,w); [bush(x,-4.4 if i%2 else -1,.8) for i,x in enumerate((-6,3.4))]; sign('EL CAPITAN SCHOOL',-1,6.0,7.5,1.5,'#6a3024')
@C_('c16','Motel','',38,30)
def f():
    m=tex('grey_roof_01',1,tint='#a88878',bright=1.4); k=dict(capm=mat('#5a4a42',.8)); hip(0,9.5,34,7.4,5.6,1.4,m,**k); hip(-13.4,-.5,7.4,18,5.6,1.4,m,**k); pool(2,1,8,4.4); [lounger(-1+i*1.2,-3,180) for i in range(6)]; slab(9.4,1,.1,.1,mat('#fff')) if 0 else None; box(12.6,-7,0,5,5,3.6,tex('white_stucco',1),.02); plane(12.6,-7,3.61,5.2,5.2,BT()); sign('MOTEL',12.6,-7,3.62,1.15,'#d83a5a'); lines(-3.6,-11,8); cars([('v25',-7.4,-11,0),('v31',.4,-11,0)])
@C_('c17','Marina office and ferry terminal','',38,30,'water')
def f():
    planks(0,8,36,13,1.2,s=1.4); m=tex('box_profile_metal_sheet',1.5,tint='#3f6f8c',bright=1.7,sat=.2); hip(-6,9,14,7,4.6,1.7,m,capm=mat('#4a7690',.4,.4)); planks(9,-5.4,3,14,1.2,s=1.4,rot=90); planks(-6,-4.4,2.4,12,1.0,s=1.4,rot=90); [cyl(x,y,0,.2,1.9,tex('bark_brown_02',.5)) for x in(-7.3,-4.7) for y in(-10,-6,-2)]; [cyl(x,y,0,.2,1.9,tex('bark_brown_02',.5)) for x in(7.4,10.6) for y in(-12,-8,-4)]
    slope([[4,3,4.4],[14,3,4.4],[14,8,4.6],[4,8,4.6]],mat('#e2e0d8',.6,noise=.08),(1,0)); sign('FERRY',9,5.4,4.6,1.4,'#1c4a78')
    with at(-10,-7.4,0): S['b05']['fn']()
    with at(-1.8,-7,0): S['b03']['fn']()
@C_('c18','Bus depot','',44,34)
def f():
    m=tex('box_profile_metal_sheet',1.8,bright=1.4,sat=.1); gable(-3,9,34,12,7,1.2,m,ov=.2,capm=mat('#a4aaac',.4,.6)); flat(17.4,9,6,10,4.4,WH(),par=.4,cop='#b8b6ae'); [skyl(-15+i*4.8,6,7.5,1.3,2.6) for i in range(6)]; 
    for i,b in enumerate(('v55','v54','v56','v55')): 
        with at(-14+i*5,-7,0): S[b]['fn']()
    icon('directions_bus',17.4,9,4.4,1.7,'#2a5a8a')
    lines(-6.5,-7,5,5,13)
@C_('c19','Auto repair shop','',26,24)
def f():
    flat(0,4,19,10,4.8,BT(),wall=tex('concrete_wall_008',1),par=.5,cop='#a03020'); roofstuff(3,5,12,6,4.8,2); sign('AUTO REPAIR',0,1.1,4.8,1.3,'#d8d4c8'); slab(0,-4,19,5.6,tex('concrete_floor_worn_001',2),.03); [tire(9.9 + (i%2)*.75,-2-(i//2)*.75) for i in range(6)]; cars([('v01',-6,-6.6,0),('v19',0,-6.6,180),('v33',6,-6.8,0)])
def tire(x,y,n=3): [ring(x,y,.12+.21*i,.24,.1,rubber(),32) for i in range(n)]
@C_('c20','Barn and silos','',34,28,'drygrass')
def f():
    m=tex('corrugated_iron_02',1.6,tint='#a08070',bright=1.3,stain=.5,stcol='#6a3a24'); gable(-5,2,18,11,6,3.6,m,ov=.5,walls=mat('#7a2018',.8)); 
    for y in(6,-1): 
        st=mat('#c2c8ca',.3,.9); lathe([(0,2.0),(.4,1.9),(3.0,.1),(3.05,0),(3.0,-6)],9.6,y,7,st,48); [tube([[9.6+.4*math.cos(a),y+.4*math.sin(a),8.95],[9.6+3*math.cos(a),y+3*math.sin(a),7.12]],.035,st,6) for a in np.arange(20)*np.pi/10]; lathe([(0,.3),(.45,.2),(.45,0)],9.6,y,8.9,st)
    slab(2,-9,28,3.4,tex('dirt_floor',1.5),.01,0); [cyl(-10+i*1.7,-5.8,0,.75,1.2,mat('#c2a050',.95,noise=.3,nscale=30,bump=.6,bscale=60)) for i in range(5)]
@C_('c21','Coffee shop','',16,16,'pave')
def f():
    flat(0,2,10,8,4,BT(),wall=tex('Planks012',1),par=.4,cop='#3f2c20'); ac(2.8,4,4,1.2,1.2,1); [quad([[-5+i,-2.1,3.1],[-4+i,-2.1,3.1],[-4+i,-3.4,2.5],[-5+i,-3.4,2.5]],mat('#2c4a38' if i%2 else '#e6dfce',.85)) for i in range(10)]; icon('local_cafe',-1.8,2.2,4,1.4,'#2c4a38'); [(cyl(x,-5.3,.0,.4,.72,tex('oak_veneer_01',.5)),[box(x+s*.75,-5.3,0,.4,.42,.46,black(),.03) for s in(-1,1)]) for x in(-3,0,3)]; [bush(x,-6.9,.4) for x in(-4.6,4.6)]
@C_('c22','Beach hotel','',46,38,'lawn')
def f():
    st=dict(par=.8,cop='#d8d0bc'); flat(0,10,40,10,22,WH(),**st); flat(-15,-2,10,14,22,WH(),**st); roofstuff(3,10,28,6,22,5,8); roofstuff(-15,-3,6,10,22,2,3); hip(12,0,9,8,4,1.6,CLAY(),capm=mat('#9a5636',.85)); 
    a=np.linspace(0,2*np.pi,60,endpoint=False); slab(3,-9,24,14,tex('patio_tiles',1.5,tint='#e6d8c0',bright=1.1),.04); pool(0,0,0,0,pts=np.c_[3+(7+1.4*np.cos(2*a+1))*np.cos(a),-8.6+(3.8+.8*np.sin(3*a))*np.sin(a)]); cyl(3.4,-8.4,0,1.2,.3,tex('rock_face',.7)); bush(3.4,-8.4,.9,z=.25); [lounger(-6+i*1.35,-14.6,180) for i in range(13)]; [parasol(-5.3+i*2.7,-13.6,1.05,'#d8a030' if i%2 else '#2f8fa8') for i in range(7)]
@C_('c23','Shopping strip','',44,26)
def f():
    walk(0,4,42,14); cs=['#2f6f5a','#8a2f3a','#2f4f8a','#a8702a','#5a3a7a','#2a7a8a']; nm=['MARKET','SALON','BOOKS','BAKERY','GAMES','GYM']
    flat(0,5.6,40,10,5,WH(),par=.6,cop='#c6bfae'); 
    for i in range(6): 
        x=-16.6+i*6.65; slope([[x-3,.5,3.8],[x+3,.5,3.8],[x+3,-1.5,3.1],[x-3,-1.5,3.1]],mat(cs[i],.85,noise=.08),(1,0),.03); sign(nm[i],x,2.1,5,1.05,cs[i]); ac(x,7,5,1.3,1.3,1); vent(x+2,8.8,5)
    lot(15,-6.6,0,[(1,'v15',0),(4,'v29',180),(7,'v26',0),(11,'v36',0),(13,'v11',0)])
@C_('c24','Church','',24,28,'lawn')
def f():
    m=tex('roof_slates_02',1.2,bright=.95); st=tex('white_stucco',1,tint='#ddd6c8'); gable(0,1,17,8.6,7,4.2,m,rot=90,walls=st); gable(0,4.6,14,6,6.4,3,m,walls=st); box(0,-8.6,0,4,4,13,st,.03); 
    for a,b in(((-2.2,-10.8),(2.2,-10.8)),((2.2,-10.8),(2.2,-6.4)),((2.2,-6.4),(-2.2,-6.4)),((-2.2,-6.4),(-2.2,-10.8))): slope([[*a,13],[*b,13],[0,-8.6,20]],m,(b[0]-a[0],b[1]-a[1]))
    tube([[0,-8.6,20],[0,-8.6,21.4]],.05,mat('#b08d3a',.3,1)); tube([[-.4,-8.6,20.9],[.4,-8.6,20.9]],.05,mat('#b08d3a',.3,1)); front(0,-14,-10.6,1.8); [bush(x,y,.6) for x in(-6,6) for y in(-8,-4)]
@C_('c25','Lighthouse','',18,18,'grass')
def f():
    w=mat('#e2e0d8',.5,noise=.06); lathe([(3.0,0),(2.2,14),(2.9,14.2),(2.9,14.4),(0,14.4)],0,0,0,w,64); ring(0,0,15.4,2.8,.04,black()); [tube([[2.8*math.cos(a),2.8*math.sin(a),14.4],[2.8*math.cos(a),2.8*math.sin(a),15.4]],.025,black(),6) for a in np.arange(24)*np.pi/12]; cyl(0,0,14.4,1.3,2.2,glass('#fff0c0',.6)); lathe([(0,1.5),(.16,1.3),(.3,1.1),(1.6,.1),(1.65,0)],0,0,16.6,mat('#a81c1c',.35,0,.6,noise=.1)); ring(0,0,16.65,1.63,.05,mat('#7a1414',.4)); hip(4.6,-4.2,5,4,2.8,1.3,mat('#a03028',.6,noise=.2,nscale=6)); path([[0,-3],[0,-5],[1,-7],[2,-9.5]],1.2,tex('gravel_floor',1),.02)
@C_('c26','EZmove depot','',30,26)
def f():
    flat(0,5.5,24,11,6,WH(),wall=mat('#e06a18',.5),par=.6,cop='#e06a18'); roofstuff(5,7,12,6,6,2,6); sign('EZmove',-5,5.4,6,2.3,'#e06a18'); [box(x,-.6,1.1,3.4,1.6,.12,mat('#3a3d40',.7),.03) for x in(-7,0,7)]; 
    for i,b in enumerate(('v43','v42')):
        with at(-7+i*7,-6.6,180): S[b]['fn']()
    with at(7,-6.2,180): S['v35']['fn']()
if __name__=='__main__': main()
