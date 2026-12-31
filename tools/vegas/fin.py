import os,sys,numpy as np,cv2,OpenEXR
from PIL import Image
W,Hh=1200,800;D='/PATH/TO/tools/vegas/'
def load(n):
    P=[]
    for g in 'DAB':
        with OpenEXR.File(f'{D}out/{n}_{g}.exr') as f:
            ch=f.channels();k=[c for c in ch if 'Combined' in c][0];a=ch[k].pixels if ch[k].pixels.ndim==3 else np.stack([ch[k.rsplit('.',1)[0]+'.'+c].pixels for c in 'RGB'],-1)
        P.append(cv2.resize(a[...,:3].astype(np.float32),(W,Hh),interpolation=cv2.INTER_CUBIC).clip(0,None))
    with OpenEXR.File(f'{D}out/{n}_Z.exr') as h: zz=np.asarray(h.channels()['ViewLayer.Combined'].pixels[...,0],np.float32)
    zz=np.where(zz<.01,5000,zz);return P,cv2.resize(zz,(W,Hh),interpolation=cv2.INTER_NEAREST)
bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32)
def fbm(seed,sx=300,sy=170,o=5,p=.55):
    r=np.random.default_rng(seed);t=np.zeros((Hh,W),np.float32);a=1
    for i in range(o):
        n=r.random((int(Hh/sy*2**i)+3,int(W/sx*2**i)+3)).astype(np.float32);t+=a*cv2.resize(n,(W,Hh),interpolation=cv2.INTER_CUBIC);a*=p
    t-=t.min();return t/t.max()
def bloom(L,k=1):
    h=np.minimum(L,14);return (bl(h,1.6)*.10+bl(h,5)*.045+bl(h,16)*.03+bl(h,48)*.022+bl(h,120)*.012)*k
def tone(c,ex):
    c=c*ex;l=c.max(-1,keepdims=True)+1e-6;s=c/l;k=1-np.exp(-l);hot=np.clip((l-1.6)/7,0,1)**.7*.6;return np.clip(k*(s*(1-hot)+hot*np.array([1,.97,.9],np.float32)),0,1)**(1/2.2)
def grade(c,cool=1,sat=.86,gam=1.18):
    l=c.mean(-1,keepdims=True);c=l+(c-l)*(sat+.35*np.clip(l*1.8,0,1));sh=np.clip(1-l*2.6,0,1);c=c*(1-sh*cool*(1-np.array([.8,.97,1.06],np.float32)));return np.clip(np.clip(c,0,1)**gam*1.05-.004,0,1)
def strokes(img,seed,sizes=((18,46,13,0),(9,30,8,5),(5,18,5,7),(3,11,3,8),(1,7,2,9))):
    r=np.random.default_rng(seed);ref=np.uint8(np.clip(img,0,1)*255);g=bl(cv2.cvtColor(ref,cv2.COLOR_RGB2GRAY).astype(np.float32),2.4);gx=bl(cv2.Sobel(g,5,1,0),2.4);gy=bl(cv2.Sobel(g,5,0,1),2.4);fl=fbm(seed+9,260,160,3)*2.4-1.2;can=cv2.GaussianBlur(ref,(0,0),6)
    for w,ln,sp,th in sizes:
        src=cv2.GaussianBlur(ref,(0,0),max(.5,w*.28));df=np.abs(src.astype(np.int16)-can.astype(np.int16)).sum(-1);Y,X=np.mgrid[0:Hh:sp,0:W:sp];X=(X+r.integers(-sp,sp+1,X.shape)).clip(0,W-1).ravel();Y=(Y+r.integers(-sp,sp+1,Y.shape)).clip(0,Hh-1).ravel();k=df[Y,X]>=th*2.2;X,Y=X[k],Y[k];o=r.permutation(len(X));X,Y=X[o],Y[o];M=len(X);px,py=X.astype(np.float32),Y.astype(np.float32);P=[np.stack([px,py],-1)];lx=ly=None;st=ln/4
        for _ in range(4):
            ix=px.astype(int).clip(0,W-1);iy=py.astype(int).clip(0,Hh-1);a,b=gx[iy,ix],gy[iy,ix];m=np.hypot(a,b);dx=np.where(m>3,-b/(m+1e-6),np.cos(fl[iy,ix]));dy=np.where(m>3,a/(m+1e-6),np.sin(fl[iy,ix]))
            if lx is not None: s=np.where(dx*lx+dy*ly<0,-1,1);dx=dx*s;dy=dy*s
            px=px+dx*st;py=py+dy*st;lx,ly=dx,dy;P.append(np.stack([px,py],-1))
        P=np.int32(np.stack(P,1)*8);C=(src[Y,X].astype(np.float32)*(1+r.normal(0,.07,(M,1)))+r.normal(0,1.2,(M,1))).clip(0,255);lay=can.copy()
        for i in range(M): cv2.polylines(lay,[P[i]],False,tuple(map(float,C[i])),w,cv2.LINE_AA,3)
        can=cv2.addWeighted(lay,.86,can,.14,0)
    return can.astype(np.float32)/255
def grit(seed):
    """dry brush, scratches and canvas tooth: lives in the darks and mid tones"""
    r=np.random.default_rng(seed);n=r.normal(0,1,(Hh,W)).astype(np.float32)
    dry=cv2.GaussianBlur(n,(0,0),.6,sigmaY=7);dry/=dry.std();dg=cv2.GaussianBlur(n[::-1],(0,0),5,sigmaY=.7);dg/=dg.std();sp=bl(n[:,::-1],.8);sp/=sp.std();M=fbm(seed+3,240,200,4);s=np.zeros((Hh,W),np.float32)
    for _ in range(420):
        x,y=r.uniform(0,W),r.uniform(0,Hh);a=r.choice([1.57,1.3,.1,2.6])+r.normal(0,.25);l=r.exponential(38);cv2.line(s,(int(x),int(y)),(int(x+np.cos(a)*l),int(y+np.sin(a)*l)),float(r.choice([-1,1])*r.uniform(.3,1)),1,cv2.LINE_AA)
    return dry*np.clip(M*1.8-.5,0,1)*.6+dg*np.clip(1-M*1.7,0,1)*.6+sp*.35+bl(s,.6)*1.6
VIG=(1-.55*np.clip(np.hypot((xx-W/2)/(W*.6),(yy-Hh*.4)/(Hh*.72))-.45,0,1))[...,None]
scr=lambda S,F:np.clip(1-(1-F)/np.maximum(1-S,.02),0,1)
def save(a,n,w,q):Image.fromarray(np.uint8(np.clip(a,0,1)*255)).resize((w,w*2//3),Image.LANCZOS).save(D+'fin/'+n,quality=q,method=6)
def finish(n,S0,FA,FB,seed,gk=1,paint=.72):
    """S0 resting picture, FA and FB the picture with one light group up; all display space 0..1"""
    P=strokes(S0,seed);S=P*paint+S0*(1-paint);sh=S+(S-bl(S,2.2))*.55;l=sh.mean(-1,keepdims=True);G=grit(seed+1)[...,None];S=sh*(1+G*.085*gk*np.clip(1.15-l,0,1))+G*.0055*gk*np.clip(l*9,0,1)*np.array([.95,1,1.04],np.float32);S=np.clip(S,0,1);la,lb=(np.clip(scr(S0,np.maximum(F,S0))-.012,0,1) for F in(FA,FB))
    save(S,n+'_s.webp',1200,86);save(la,n+'_a.webp',720,74);save(lb,n+'_b.webp',720,74);f=1-(1-S)*(1-la*.75)*(1-lb*.75);Image.fromarray(np.uint8(f.clip(0,1)*255)).save(f'{D}fin/{n}_f.png');print(n,[os.path.getsize(f'{D}fin/{n}{x}.webp')//1000 for x in('_s','_a','_b')])
def three(n,ex=1,fog=0,fc=(.5,.6,.7),fd=60,bk=1,cool=1,sat=.86,gam=1.18,cloud=0,rest=.45,seed=None,gk=1,hi=1.25):
    P,z=load(n);sd=seed or sum(map(ord,n));z=np.where(z>4000,4000,z);sky=(z>=3999)[...,None].astype(np.float32);mist=(1-np.exp(-z/fd))*fog
    mist=np.clip(mist*(.55+.9*fbm(sd+5,420,110,5)),0,.96)[...,None]
    def mix(d,a,b):
        L=P[0]*d+P[1]*a+P[2]*b;sc=bl(np.minimum(L,3),42)*.55+bl(np.minimum(L,3),110)*.7;L=L*(1-mist)+mist*(np.array(fc,np.float32)*.02*d+sc*np.array(fc,np.float32)*1.1);return L
    if cloud:
        c=fbm(sd+8,520,130,6);cl=np.clip((c-.3)*1.6,0,1)[...,None]
        P[0]=P[0]*(1-sky)+P[0]*sky*(1-cloud*.75+cloud*1.5*cl)
    R=[]
    for d,a,b in((1,rest,rest),(1,hi,rest*.66),(1,rest*.66,hi)): L=mix(d,a,b);R.append(grade(tone((L+bloom(L,bk))*VIG,ex),cool,sat,gam))
    finish(n,*R,sd,gk)
