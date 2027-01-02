"""Add or renew a few pictures without packing everything again: python3 add.py v64 v65 ..."""
import json,sys
import numpy as np
from PIL import Image
import pack
A=pack.H+'/../art.json'; art=json.load(open(A)); at=Image.open(pack.OUT+'atlas.webp').convert('RGBA'); N=at.width
for i in sys.argv[1:]:
    e,t=pack.one(i); old=art.get(i,{}).get('l')
    if old and t.width<=old[2]+2 and t.height<=old[3]+2: x,y=old[:2]
    else: # the first free place from the bottom up
        boxes=[q['l'] for q in art.values() if 'l' in q]; w,h=t.width+4,t.height+4
        x,y=next((x,y) for y in range(0,N-h,2) for x in range(2,N-w,6) if not any(x<b[0]+b[2]+2 and x+w>b[0]-2 and y<b[1]+b[3]+2 and y+h>b[1]-2 for b in boxes))
    at.paste(Image.new('RGBA',(t.width,t.height)),(x,y)); at.paste(t,(x,y)); e['l']=[x,y,t.width,t.height]; art[i]=e; print(i,e['t'],e['l'],e['w'],e['h'])
at.save(pack.OUT+'atlas.webp','WEBP',quality=80,method=5,alpha_quality=90); json.dump(dict(sorted(art.items())),open(A,'w'),separators=(',',':'),ensure_ascii=False)
