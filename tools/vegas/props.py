from lib import *
def palm(x,y,h,seed=0,z=0,up=None,n=26,L=2.6):
    R=random.Random(seed);tr=MB();lx=R.uniform(-.5,.5);P=[(x+lx*(k/8)**2,y,z+h*k/8) for k in range(9)];tr.tube(P,[.24-.09*k/8 for k in range(9)],10);tr.obj(pbr('trunk',(.09,.075,.06),.8,tex=1,scale=3,dark=.2),'trunk',True)
    t=V(P[-1]);f=MB()
    for i in range(n):
        a=6.2832*i/n+R.uniform(-.15,.15);e=R.uniform(-.75,1.25);l=L*R.uniform(.8,1.1);pr=t;d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));pts=[t]
        for k in range(12): d=(d+V((0,0,-.13-.012*k))).normalized();pr=pr+d*l/12;pts.append(pr)
        for k in range(1,12):
            p=pts[k];d=(pts[k+1]-pts[k]).normalized();s=d.cross(V((0,0,1))).normalized();w=l*.2*math.sin(3.14*min(1,k/12+.12))**.6
            for q in(-1,1):
                for h_ in(0,.5):
                    b=p+d*h_*l/12;tip=b+s*q*w+d*w*.7+V((0,0,-w*.55));f.quad(b,b+d*.035,tip,tip)
    f.obj(pbr('frond',(.03,.04,.026),.5),'frond')
    if up: lamp('SPOT',(x+.6,y-1,z+.3),up,260,'D',.2,(x,y,z+h),.9)
def person_line(spec):
    for i,q in enumerate(spec): person(**{'z':0,'seed':i+q.get('sd',0),**{k:v for k,v in q.items() if k!='sd'}})
def tower(x0,y0,x1,y1,h,name,col=(.05,.05,.055),lit=.08,fl=3.5,win=(1,.72,.45),k=1.2,seed=0,bay=3.2,g='D'):
    R=random.Random(seed);b=MB();b.box(x0,y0,0,x1,y1,h);b.obj(pbr('gl_'+name,(.012,.014,.017),.18,spec=.6));s=MB();w=MB();n=int(h/fl);nb=max(1,int((x1-x0)/bay))
    for i in range(n+1): s.box(x0-.35,y0-.35,i*fl-.35,x1+.35,y1+.35,i*fl+.35)
    for j in range(nb+1): xx=x0+(x1-x0)*j/nb;s.box(xx-.16,y0-.3,0,xx+.16,y0,h)
    s.box(x0+2,y0+1,h,x1-2,y1-2,h+4);s.obj(pbr('sl_'+name,col,.8,tex=1,scale=.05,dark=.4))
    for i in range(n):
        run=0
        for j in range(nb):
            if R.random()<lit*(3 if run else 1): run=1;a=x0+(x1-x0)*j/nb+.35;c=a+(x1-x0)/nb-.7;z=i*fl+.45;w.quad((a,y0-.06,z),(c,y0-.06,z),(c,y0-.06,z+fl-1.2),(a,y0-.06,z+fl-1.2))
            else: run=0
    if w.v:w.obj(emis('wi_'+name,win,k,g,False))
    return n
def signal(x,y,arm,z=5.6,heads=(0,.5,1),col=(1,.03,.02),g='D'):
    m=MB();m.tube([(x,y,0),(x,y,z+.3)],.11,8);m.tube([(x,y,z),(x+arm,y,z+.35)],.07,8);k=pbr('blk',(.02,.022,.024),.45,spec=.6);e=MB()
    for h in heads: xx=x+arm*(.35+.62*h);m.box(xx-.2,y-.22,z-.75,xx+.2,y+.1,z+.45);e.ball((xx,y-.24,z+.24),.12);lamp('POINT',(xx,y-.6,z+.2),col,30,g,.1)
    m.obj(k);e.obj(emis('sig%s'%(col,),col,16,g,False))
