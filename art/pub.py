import json,glob,os,shutil,sys
sys.argv=['x','zz']; A=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,A)
from new import PLAN,S as REG
D=os.environ.get('SPRITES',A+'out/sprites/'); os.makedirs(D,exist_ok=True); S=A+'spr/'; M={}
for p in sorted(glob.glob(S+'*.json')):
    i=os.path.basename(p)[:-5]; m=json.load(open(p)); m['state']='final'; M[i]=m
    if i in PLAN and 'ox' in m: m['plan']=[[round(x-m['ox'],3),round(m['oy']-y,3)] for x,y in PLAN[i]]
    for f in(m['file'],m.get('shadow')):
        if f and (not os.path.exists(D+f) or os.path.getmtime(D+f)<os.path.getmtime(S+f)): shutil.copy(S+f,D+f)
for i,w in(('v27','no sporty coupe'),('v38','no police version of the 2000s sedan')): M[i]=dict(retired=True,why=w)
json.dump(M,open(D+'manifest.tmp','w'),indent=0); os.replace(D+'manifest.tmp',D+'manifest.json'); print(len(M),'in manifest',sum(os.path.getsize(D+f) for f in os.listdir(D))//2**20,'MB')
