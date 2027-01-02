"evens out a tile: removes the large light and dark patches, keeps the grain, so that a big area shows no repeat"
import numpy as np
from PIL import Image
def gaussian_filter(a,s,mode=None):
    H,W=a.shape; g=np.exp(-2*np.pi**2*(np.fft.fftfreq(H)[:,None]**2*s[0]**2+np.fft.rfftfreq(W)[None]**2*s[1]**2)); return np.fft.irfft2(np.fft.rfft2(a)*g,s=(H,W)).astype(np.float32)
SKIP={'t01','t08','t34'}; SIG=dict(t14=.012,t21=.016,t19=.018,t15=.02,t06=.025,t09=.02,t24=.07,t27=.05,t30=.05,t31=.05,t32=.02,t07=.12,t33=.05,t35=.1,t39=.1,t16=.08)
def even(src,dst,i,m):
    if i in SKIP: return False
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)/255; H,W=im.shape[:2]; L=im**2.2; s=SIG.get(i,.035)*W
    M=np.median(L.reshape(-1,3),0) if i in('t03','t14','t17','t38') else L.mean((0,1))
    for sg in(s*3,s): # large patches first, then the smaller ones
        b=np.stack([gaussian_filter(L[...,c],(sg,sg),mode='wrap') for c in range(3)],-1); L=L*(M/np.maximum(b,1e-3))**.93
    # very bright or dark single spots catch the eye once per tile
    g=L.mean(-1); lo,hi=np.percentile(g,[.6,99.6]); L*=(np.clip(g,lo,hi)/np.maximum(g,1e-4))[...,None]
    Image.fromarray((np.clip(L,0,1)**(1/2.2)*255+.5).astype(np.uint8)).save(dst,quality=88,method=5); return True
if __name__=='__main__':
    import json,glob
    from PIL import ImageDraw
    T=sorted(glob.glob('spr/t*.json')); o=Image.new('RGB',(8*235,940))
    for k,p in enumerate(T):
        i=p[4:7]; d='/tmp/e.webp'; q=Image.open(d if even(f'spr/{i}.webp',d,i,0) else f'spr/{i}.webp').convert('RGB'); q=q.resize((78,round(78*q.height/q.width)),Image.LANCZOS)
        for x in range(3):
            for y in range(3): o.paste(q,((k%8)*235+x*78,k//8*235+y*78))
    o.save('/tmp/o.jpg')
