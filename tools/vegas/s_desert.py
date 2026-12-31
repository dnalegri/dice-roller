from props import *
from mathutils import noise as NZ
R=random.Random(4);hills=lambda x,y:.5*NZ.noise((x*.09,y*.09,0))+.16*NZ.noise((x*.5,y*.5,3))
sand=pbr('sand',(.17,.12,.09),.9,tex=1,scale=1.5,dark=.45,bump=.6,stain=.6);road=pbr('road',(.05,.05,.052),.5,tex=1,scale=1,dark=.6,bump=.3,wet=(.3,.6),stain=.5);bark=pbr('bark',(.05,.038,.03),.9,tex=1,scale=5,dark=.3);leaf=pbr('leaf',(.045,.055,.035),.5);wood=pbr('wood',(.05,.036,.028),.8,tex=1,scale=3)
RX=lambda y:1.2+y*.012
def hz(x,y):
    d=abs(x-RX(y));return hills(x,y)*min(1,max(0,(d-5)/9))-.08*(d<5.5)
for x0,x1,y0,y1,st in((-45,45,-3,70,.5),(-260,260,70,420,3.5),(-1800,1800,420,2600,60)):
    nx,ny=int((x1-x0)/st),int((y1-y0)/st);me=MB();me.v=[(x0+i*st,y0+j*st,hz(x0+i*st,y0+j*st) if y1<100 else hz(x0+i*st,y0+j*st)*1.0-.05) for j in range(ny+1) for i in range(nx+1)];me.f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];me.obj(sand,'g',True)
m=MB()
for k in range(90):a,b=-3+(k/90)**2*1400,-3+((k+1)/90)**2*1400;m.quad((RX(a)-4.2,a,.03),(RX(a)+4.2,a,.03),(RX(b)+4.2,b,.03),(RX(b)-4.2,b,.03))
m.obj(road);m=MB();ln=MB()
for k in range(60):y=3+k*9;ln.quad((RX(y)-.09,y,.045),(RX(y)+.09,y,.045),(RX(y+3)+.09,y+3,.045),(RX(y+3)-.09,y+3,.045))
ln.obj(pbr('yl',(.5,.32,.05),.5,tex=1,scale=3,dark=.3))
for k in range(80):
    a,b=-3+k*7,4+k*7
    for s in(-3.85,3.85):m.quad((RX(a)+s-.07,a,.045),(RX(a)+s+.07,a,.045),(RX(b)+s+.07,b,.045),(RX(b)+s-.07,b,.045))
m.obj(pbr('wl',(.45,.44,.42),.5,tex=1,scale=3,dark=.2))
def joshua(x,y,h,seed,n=3):
    r=random.Random(seed);b=MB();lf=MB()
    def tuft(p,d,s):
        for k in range(170):
            q=(d*r.uniform(-.1,1)+V((r.gauss(0,.8),r.gauss(0,.8),r.gauss(0,.7)))).normalized()*s*r.uniform(.6,1.05);o=p-d*r.uniform(0,.8)*s;w=q.cross(V((r.random(),r.random(),1))).normalized()*s*.035;lf.quad(o-w,o+w,o+q,o+q)
    def br(p,d,l,w,k):
        pts=[p];q=p
        for i in range(4):d=(d+V((r.gauss(0,.13),r.gauss(0,.13),.09))).normalized();q=q+d*l/4;pts.append(q)
        b.tube(pts,[w*(1-.07*i) for i in range(5)],8)
        if k==0:tuft(q,d,h*.13);return
        c=r.choice([2,3]);a0=r.uniform(0,6.28)
        for i in range(c):a=a0+6.2832*i/c;s=V((math.cos(a),math.sin(a),0));br(q,(d*.65+s*.75).normalized(),l*r.uniform(.55,.85),w*.72,k-1)
    br(V((x,y,hz(x,y)-.2)),V((.05,0,1)),h*.42,h*.045,n);b.obj(bark,'j',True);lf.obj(leaf,'jl')
for q in((-5.9,10.5,5.4,2,3),(10.5,21,4.6,5,3),(-13,24,4.2,8,3),(-20,42,5,9,3),(19,46,5,12,2),(-9,50,3.4,14,2),(27,33,4.4,15,2),(-30,30,4,18,2)):joshua(*q)
sg=MB()
for i in range(300):
    y=R.uniform(3,60);x=R.uniform(-32,32)
    if abs(x-RX(y))<5.5:continue
    s=R.uniform(.12,.4);o=V((x,y,hz(x,y)))
    for k in range(22):d=V((R.gauss(0,1),R.gauss(0,1),abs(R.gauss(0,1))+.2)).normalized()*s;w=V((.012,0,0));sg.quad(o-w,o+w,o+d,o+d)
sg.obj(pbr('sage',(.07,.075,.055),.8),'sage')
m=MB();PL=[(8.6+k*.35,6+k*30) for k in range(14)]
for x,y in PL:m.tube([(x,y,-.3),(x,y,8.8)],[.15,.11],8);m.box(x-1.3,y-.06,8,x+1.3,y+.06,8.16);[m.tube([(x+o,y,8.16),(x+o,y,8.36)],.045,6) for o in(-1.2,-.5,1.2)]
for (x0,y0),(x1,y1) in zip([(8.2,-24)]+PL,PL):
    for o in(-1.2,-.5,1.2):m.tube([(x0+o+(x1-x0)*t/12,y0+(y1-y0)*t/12,8.36-1.1*math.sin(3.1416*t/12)) for t in range(13)],.012+.00012*max(0,y0),4)
m.obj(wood)
# mountains behind the city
def ridge(Y,h,seed,mat,dx=0):
    m=MB();N=260;pr=None
    for i in range(N+1):
        x=-3600+7200*i/N;z=h*(.35+.65*abs(math.sin(x*.0011+seed)))*(.75+.5*NZ.fractal((x*.0016,seed*3.3,0),1,2,6));q=(x+dx,Y,max(4,z))
        if pr:m.quad((pr[0],Y,-5),(q[0],Y,-5),q,pr)
        pr=q
    m.obj(mat)
ridge(5200,620,1.1,pbr('r1',(.05,.035,.045),1));ridge(4300,300,2.6,pbr('r2',(.03,.022,.028),1))
bk=pbr('cbk',(.02,.016,.018),.8);m=MB();w=[MB() for _ in range(3)]
for i in range(150):
    c=R.gauss(0,1);x=-60+c*330;y=2700+R.uniform(-150,250);h=8+R.uniform(0,18)+R.random()**3*150*math.exp(-c*c*1.1);b=R.uniform(16,42);m.box(x,y,0,x+b,y+30,h)
    for k in range(int(h*b/90)):zz=R.uniform(1,h);xx=x+R.uniform(0,b-4);w[R.randrange(3)].quad((xx,y-1,zz),(xx+3.4,y-1,zz),(xx+3.4,y-1,zz+3),(xx,y-1,zz+3))
m.obj(bk)
for q,c,g in zip(w,((1,.6,.26),(1,.78,.5),(1,.22,.3)),'DAB'):q.obj(emis('cw'+g,c,4.5,g,False))
bulbs([(R.gauss(-60,900),R.uniform(1500,2650),R.uniform(3,9)) for _ in range(620)],1.5,(1,.56,.22),6,'cl')
bulbs([(-60+R.gauss(0,260),2600,R.uniform(20,90)) for _ in range(50)],2.2,(.2,.75,1),9,'c2')
def beam():
    m,n=nt('beam');e=n.nodes.new('ShaderNodeEmission');t=n.nodes.new('ShaderNodeBsdfTransparent');a=n.nodes.new('ShaderNodeAddShader');o=n.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(.6,.72,1,1);e.inputs[1].default_value=.02;L=n.links.new;L(e.outputs[0],a.inputs[0]);L(t.outputs[0],a.inputs[1]);L(a.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';EM.append((e,.022,'D'));return m
for r_ in(5,11,20):m=MB();m.quad((-70-r_,2720,40),(-70+r_,2720,40),(-70+r_*2.6,2720,2400),(-70-r_*2.6,2720,2400));m.obj(beam())
car(RX(26)+2,30,.0,(.02,.02,.022));lamp('AREA',(RX(26)+2,40,1),(1,.85,.6),30,'D',1)
# the city's glow is most of the light out here
lamp('AREA',(-60,300,90),(1,.5,.28),210000,'D',160,(0,0,0));lamp('AREA',(-40,-30,60),(.35,.42,.7),5200,'D',50,(0,20,0))
world((.006,.008,.016),(.15,.07,.045),.9)
cam((-.6,-1.5,2.0),(-.4,40,3.9),24)
render('desert',int(sys.argv[1]),int(sys.argv[2]))
