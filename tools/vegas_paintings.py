import sys,io,base64,os,json,numpy as np,cv2
from PIL import Image
from playwright.sync_api import sync_playwright
W,H=1200,800;O='/PATH/TO/tools/'
def rgba(u): return np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA'),np.float32)/255
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fbm(seed,sx=300,sy=170,o=5):
    r=np.random.default_rng(seed);t=np.zeros((H,W),np.float32);a=1
    for i in range(o):
        n=r.random((int(H/sy*2**i)+3,int(W/sx*2**i)+3)).astype(np.float32);t+=a*cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);a*=.52
    t-=t.min();return t/t.max()
def tone(c):
    l=c.max(-1,keepdims=True)+1e-5;k=1-np.exp(-l*1.35);s=c/l;hot=np.clip((l-1.1)/2.6,0,1)*.65;return np.clip((k*(s*(1-hot)+hot*np.array([1,.96,.86],np.float32)))**(1/1.9),0,1)
def compose(ls,seed):
    C=np.zeros((H,W,3),np.float32);L=C.copy()
    for i,l in enumerate(ls):
        a=rgba(l['a']);al=a[...,3:];b=(a[...,:3]**2.0);g=rgba(l['b'])[...,:3]**1.6
        if l.get('refl'):
            hz=l['refl'];src=(C+0);sl=L+bl(L,10)*.8;RC=np.zeros_like(C);RL=RC.copy();h=H-hz;n=min(h,hz);RC[hz:hz+n]=src[hz-n:hz][::-1];RL[hz:hz+n]=sl[hz-n:hz][::-1]
            d=np.clip((yy-hz)/(H-hz),0,1);n1=fbm(seed+40,70,9,4)-.5;n2=fbm(seed+41,220,40,4);amp=(6+40*d) if l.get('water') else (3+16*d)
            mx=xx+n1*amp*2.2
            my=yy+n1*amp*.9
            RC=cv2.remap(RC,mx,my,1,borderMode=cv2.BORDER_REPLICATE);RL=cv2.remap(RL,mx,my,1,borderMode=cv2.BORDER_REPLICATE);RC=cv2.GaussianBlur(RC,(0,0),2,sigmaY=14);RL=cv2.GaussianBlur(RL,(0,0),2.2,sigmaY=24)
            gl=(np.clip(n2*1.7-.25,.18,1.1) if not l.get('water') else .55+.7*n1)[...,None]*np.clip((yy-hz)/5,0,1)[...,None]*l['ra']
            if l.get('wet'): C=C*(1-al)+b*al;L=L*(1-al)+g
            else: C=C*(1-al)+b*al;L=L*(1-al)
            C=C+RC*gl*.7;L=L+RL*gl*.85+(0 if l.get('wet') else g)
        else: C=C*(1-al)+b*al;L=L*(1-al)+g
        if l.get('cloud'):
            n=fbm(seed+i,520,150,6);k=l['cloud'];m=np.clip((n-.38)*1.7,0,1)[...,None]*np.clip(1-yy/620,0,1)[...,None]
            C=C*(1-.55*m*min(1,k))+bl(L,70)*m*.32*k+np.array([.05,.05,.062],np.float32)*m*k
        if l['fog']:
            n=.62+.76*fbm(seed+20+i,420,120,5);f=np.clip(l['fog']*n,0,.93)[...,None]*(.55+.45*np.clip(yy/520,0,1))[...,None]
            sc=(bl(L,26)*.5+bl(L,80)*.9)*l['sc'];C=C*(1-f)+(np.array(l['col'],np.float32)**1.7)*f*.75+sc*f*1.2;L=L*(1-f*.72)+bl(L,9)*f*.35
    return C,L
def strokes(img,seed):
    r=np.random.default_rng(seed);ref=np.uint8(np.clip(img,0,1)*255);g=cv2.GaussianBlur(cv2.cvtColor(ref,cv2.COLOR_RGB2GRAY).astype(np.float32),(0,0),3.2);gx=cv2.Sobel(g,5,1,0);gy=cv2.Sobel(g,5,0,1);gx=cv2.GaussianBlur(gx,(0,0),3);gy=cv2.GaussianBlur(gy,(0,0),3)
    fl=fbm(seed+9,300,200,3)*2.2-.9;can=cv2.GaussianBlur(ref,(0,0),9)
    for w,ln_,sp,th in((26,70,17,0),(13,42,10,5),(7,26,6,7),(4,15,4,8),(2,8,3,10)):
        src=cv2.GaussianBlur(ref,(0,0),max(.6,w*.32));df=np.abs(src.astype(np.int16)-can.astype(np.int16)).sum(-1);Y,X=np.mgrid[0:H:sp,0:W:sp];X=(X+r.integers(-sp,sp+1,X.shape)).clip(0,W-1).ravel();Y=(Y+r.integers(-sp,sp+1,Y.shape)).clip(0,H-1).ravel()
        k=df[Y,X]>th*3;X,Y=X[k],Y[k];o=r.permutation(len(X));lay=can.copy()
        for x,y in zip(X[o],Y[o]):
            col=src[y,x].astype(np.float32)*(1+r.normal(0,.035))+r.normal(0,1.6);px,py=float(x),float(y);pts=[(px,py)];st=ln_/4
            for _ in range(4):
                ix,iy=int(min(max(px,0),W-1)),int(min(max(py,0),H-1));a,b=gx[iy,ix],gy[iy,ix];m=np.hypot(a,b)
                if m>5: dx,dy=-b/m,a/m
                else: dx,dy=np.cos(fl[iy,ix]),np.sin(fl[iy,ix])
                if len(pts)>1 and dx*(px-pts[-2][0])+dy*(py-pts[-2][1])<0: dx,dy=-dx,-dy
                px+=dx*st;py+=dy*st;pts.append((px,py))
            cv2.polylines(lay,[np.int32(np.array(pts)*8)],False,tuple(float(q) for q in col.clip(0,255)),w,cv2.LINE_AA,3)
        can=cv2.addWeighted(lay,.88,can,.12,0)
    return can.astype(np.float32)/255
def bloom(L): return bl(L,2.2)*.35+bl(L,8)*.4+bl(L,26)*.42+bl(L,75)*.5
VIG=(1-.5*np.clip(np.hypot((xx-W/2)/(W*.6),(yy-H*.42)/(H*.75))-.5,0,1))[...,None]
def grade(c):
    g=c.mean(-1,keepdims=True);c=np.clip(g+(c-g)*1.14,0,1);return np.clip(c**1.32*1.04-.008,0,1)
def scr(S,F): return np.clip(1-(1-F)/np.maximum(1-S,.02),0,1)
def save(a,n,w,q): Image.fromarray(np.uint8(np.clip(a,0,1)*255)).resize((w,w*2//3),Image.LANCZOS).save(O+n,quality=q,method=6)
def make(n,ls,seed):
    C,L=compose(ls,seed);M=fbm(seed+77,60,60,2);M=np.clip((M-.5)*3.4+.5,0,1)[...,None]
    core=grade(tone((C*1.35+L*.55+bloom(L)*.3)*VIG));P=strokes(core,seed);tx=(fbm(seed+5,5,60,2)-.5)[...,None]*.03;S=np.clip(P*.86+core*.14+tx*(.3+P.mean(-1,keepdims=True)),0,1)
    M2=.35+.3*fbm(seed+78,700,500,2)[...,None];lay=[]
    for m,m2 in((M,M2),(1-M,1-M2)): F=grade(tone((C*1.35+L*1.15*(.25+1.1*m)+bloom(L)*(.3+1.1*m2))*VIG));lay.append(scr(core,np.maximum(F,core))*.95)
    save(S,n+'_s.webp',1100,90);[save(l,n+'_%s.webp'%k,600,72) for l,k in zip(lay,'ab')]
    full=1-(1-S)*(1-lay[0]*.75)*(1-lay[1]*.75);Image.fromarray(np.uint8(full.clip(0,1)*255)).save(O+n+'_f.png')
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+O+'vegas_paintings.html');g.evaluate("Promise.all(['B','P'].map(f=>document.fonts.load('40px '+f)))")
        for i,n in enumerate(sys.argv[1].split(',')): make(n,g.evaluate('n=>go(n)',n),sum(map(ord,n)));print(n,[os.path.getsize(O+n+x)//1000 for x in('_s.webp','_a.webp','_b.webp')])
