import sys,io,base64,numpy as np,cv2
from PIL import Image
from playwright.sync_api import sync_playwright
from scipy import ndimage as nd
W,H=900,600
def dec(u): return cv2.resize(np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'),np.float32)/255,(W,H),interpolation=cv2.INTER_AREA)
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def kuw(a,r):
    k=r+1;best=None;bv=None;g=a.mean(-1)
    for dy,dx in((0,0),(0,-r),(-r,0),(-r,-r)):
        an=(min(k-1,-dx),min(k-1,-dy));m=cv2.blur(a,(k,k),anchor=an);v=cv2.blur(g*g,(k,k),anchor=an)-cv2.blur(g,(k,k),anchor=an)**2
        if best is None: best,bv=m,v
        else: w=(v<bv)[...,None];best=np.where(w,m,best);bv=np.minimum(v,bv)
    return best
yy,xx=np.mgrid[0:H,0:W];VIG=1-.42*np.clip(np.hypot((xx-W/2)/(W*.62),(yy-H*.45)/(H*.72))-.45,0,1)[...,None]
GR=np.random.default_rng(2).normal(0,1,(H,W,1)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.8)[...,None]*1.6
def finish(o,hz=None,n=''):
    base,li=dec(o[0])**2.0,dec(o[1])**1.7
    if n=='bulbs': li=li*.75+bl(li,2.2)*.4
    glow=bl(li,2.2)*.42+bl(li,7)*.4+bl(li,22)*.38+bl(li,64)*.4
    c=base+li*1.55+glow
    if hz:
        r=None
        if o[2].startswith('data'):
            r=dec(o[2])**1.7;r=r*1.2+bl(r,8)*.8
        elif o[2]=='mirror':
            r=np.zeros_like(c);h=H-hz;src=c[max(0,hz-h):hz][::-1];r[hz:hz+src.shape[0]]=src
        if r is not None:
            m=np.clip((yy-hz)/6,0,1)[...,None];d=np.clip((yy-hz)/(H-hz),0,1)
            ph=np.sin(yy*.55+3*np.sin(xx*.021+yy*.11))+np.sin(xx*.05+yy*.9)*.6;mx=(xx+ph*(1+d*7)).astype(np.float32)
            r=cv2.remap(r.astype(np.float32),mx,yy.astype(np.float32),cv2.INTER_LINEAR);r=cv2.GaussianBlur(r,(0,0),1.2,sigmaY=9)
            c=c+r*m*(.5 if o[2]!='mirror' else .62)*(1.05-.5*d[...,None])
    c=c*VIG;l=c.max(-1,keepdims=True)+1e-5;k=1-np.exp(-l*1.15);sat=c/l;hot=np.clip((l-1.2)/2.8,0,1)*.62;red=np.clip(sat[...,:1]-sat[...,1:2]-.35,0,1);hot=hot*(1-red*1.1).clip(0,1);c=k*(sat*(1-hot)+hot*np.array([1,.95,.84]))
    c=c**(1/1.75);g=c.mean(-1,keepdims=True);c=np.clip(g+(c-g)*1.16,0,1)
    c=kuw(c.astype(np.float32),3)*.72+c*.28
    c=np.clip((c-.02)*1.04+GR*.011,0,1);return Image.fromarray(np.uint8(c*255))
HZ={'fremont':375,'fountains':352}
if __name__=='__main__':
    names=sys.argv[1].split(',');N=int(sys.argv[2]) if len(sys.argv)>2 else 1
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///PATH/TO/tools/vegas/eng.html');g.evaluate("Promise.all(['B','L','P'].map(f=>document.fonts.load('40px '+f)))")
        for n in names:
            F=[finish(g.evaluate('([n,t])=>go(n,t)',[n,i/N]),HZ.get(n),n) for i in range(N)];F=[f.resize((780,520),Image.LANCZOS) for f in F];F[0].save(f'/PATH/TO/tools/vegas/{n}.png')
            if N>1:
                F[0].save(f'/PATH/TO/tools/vegas/{n}.webp',save_all=True,append_images=F[1:],duration={'desert':190,'casino':150,'underpass':75}.get(n,110),loop=0,quality=80,method=6)
                import os;print(n,os.path.getsize(f'/PATH/TO/tools/vegas/{n}.webp')//1000,'KB')
