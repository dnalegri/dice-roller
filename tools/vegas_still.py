# turn the three keepers into a still painting plus light layers (tubes and bulbs at two moments)
import sys;sys.path.insert(0,'/home/claude/vtm/vegas')
from render import *
from itertools import combinations
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///PATH/TO/tools/vegas.html');g.evaluate("Promise.all(['B','L','P'].map(f=>document.fonts.load('40px '+f)))")
    for n in('fremont','bulbs','casino'):
        F=np.stack([np.asarray(finish(g.evaluate('([n,t])=>go(n,t)',[n,i/16]),HZ.get(n),n),np.float32)/255 for i in range(16)])
        lo=np.sort(F,0)[:6].mean(0)
        k=max(combinations(range(16),2),key=lambda q:np.abs(F[q[0]]-F[q[1]]).mean())
        Image.fromarray(np.uint8(lo.clip(0,1)*255)).save(f'vegas/{n}_s.webp',quality=88,method=6);out=lo
        for q,c in zip(k,'ab'):
            d=np.clip(1-(1-np.maximum(F[q],lo))/np.maximum(1-lo,.03),0,1);d=np.clip(d-.035,0,1)*1.04
            Image.fromarray(np.uint8(d*255)).resize((750,500),Image.LANCZOS).save(f'vegas/{n}_{c}.webp',quality=76,method=6);out=1-(1-out)*(1-d*.75)
        Image.fromarray(np.uint8(out.clip(0,1)*255)).save(f'vegas/{n}_f.png');print(n,k)
