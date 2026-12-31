# the fountains and Gold keep their picture and get the same brushwork and grit
from fin import *
import importlib.util,io,base64
sys.argv=['x','','']
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/PATH/TO/tools/vegas/')
sp=importlib.util.spec_from_file_location('pt','/PATH/TO/tools/vegas/paint.py');pt=importlib.util.module_from_spec(sp);sp.loader.exec_module(pt)
sp=importlib.util.spec_from_file_location('rd','/PATH/TO/tools/vegas/render.py');rd=importlib.util.module_from_spec(sp);sp.loader.exec_module(rd)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///PATH/TO/tools/vegas/eng2.html');sd=sum(map(ord,'fountains'));C,L=pt.compose(g.evaluate("go('fountains')"),sd)
    M=np.clip((fbm(sd+77,60,60,2)-.5)*3.4+.5,0,1)[...,None];M2=.35+.3*fbm(sd+78,700,500,2)[...,None];R=[]
    for m,q in((.0,.0),(M,M2),(1-M,1-M2)):
        k=.5 if type(m) is float else .3+1.1*m;R.append(grade(tone((C*1.15+L*k*1.1+bloom(L*3,.9)*(.5 if type(m) is float else .3+1.1*q))*VIG,1.5),.9,.9))
    finish('fountains',*R,sd,1.25,.6)
    g=b.new_page();g.goto('file:///PATH/TO/tools/vegas/eng.html');F=[np.asarray(rd.finish(g.evaluate("t=>go('bulbs',t)",i/16),None,'bulbs').resize((W,Hh),Image.LANCZOS),np.float32)/255 for i in range(16)];lo=np.sort(np.stack(F),0)[:6].mean(0)
    q=lambda c:np.clip(c*VIG**.7,0,1)**1.12;finish('bulbs',q(lo),q(F[5]),q(F[13]),41,1.5,.66)
