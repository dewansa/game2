import sys
from PIL import Image
a=[Image.open(f'/tmp/{sys.argv[1]}{i}.png') for i in map(int,sys.argv[2])]; w,h=a[0].size; c=int(sys.argv[3]); s=Image.new('RGB',(c*(w+8),-(-len(a)//c)*(h+8)))
for k,i in enumerate(a): s.paste(i,(k%c*(w+8),k//c*(h+8)))
s.save(f'/tmp/{sys.argv[1]}.png')
