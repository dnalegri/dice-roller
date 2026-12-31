from props import *
R=random.Random(9)
road=pbr('road',(.05,.052,.056),.35,tex=1,scale=.8,dark=.5,bump=.3,wet=(.05,.34),stain=.5);stone=pbr('stone',(.42,.34,.26),.75,tex=1,scale=1,dark=.5,stain=.8,brick=(1.4,.7),mortar=.012);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);green=pbr('grn',(.015,.05,.03),.35,spec=.6,tex=1,scale=6,dark=.4);pave=pbr('pave',(.13,.125,.12),.5,tex=1,scale=1.5,dark=.4,brick=(1.2,1.2),wet=(.08,.4))
m=MB();m.quad((-150,9,0),(150,9,0),(150,400,0),(-150,400,0));m.obj(road);m=MB();m.box(-40,-6,-.2,40,9,.14);m.obj(pave)
m=MB()
for i in range(16): x=-13+i*1.5;m.quad((x,10,.006),(x+.7,10,.006),(x+.7+2.2,30,.006),(x+2.2,30,.006))
m.obj(pbr('line',(.42,.42,.4),.4,tex=1,scale=3,dark=.15,stain=1))
# towers lost in the weather
tower(-88,190,-38,225,168,'a',lit=.012,k=.7,seed=1);tower(30,230,92,262,120,'b',lit=.012,seed=2,k=.6);tower(-150,150,-104,180,92,'c',lit=.16,win=(.45,.7,1),k=.8,seed=3);tower(-20,300,18,320,150,'d',lit=.006,seed=5,k=.6);tower(108,170,150,200,80,'e',lit=.03,seed=6,k=.7)
bulbs([(40+i*7.5,229,124+(i%3)*2) for i in range(7)],.55,(.5,.8,1),20,'roof',False)
# low street front
for i in range(30):
    x=-72+i*6;h=R.uniform(4,9);m=MB();m.box(x,96+R.uniform(-3,3),0,x+5.8,104,h);m.obj(pbr('low%d'%(i%3),[(.09,.08,.075),(.06,.055,.06),(.1,.075,.06)][i%3],.8,tex=1,dark=.4))
    w=MB()
    for k in range(4):
        if R.random()<.6:w.quad((x+.4+k*1.3,92,.4),(x+1.4+k*1.3,92,.4),(x+1.4+k*1.3,92,2.6),(x+.4+k*1.3,92,2.6))
    if w.v:w.obj(emis('shop%d'%(i%4),[(1,.62,.3),(1,.8,.55),(1,.4,.2),(.5,.75,1)][i%4],2.2,'DAB'[i%3],False))
bulbs([(R.uniform(-75,75),R.uniform(70,94),R.uniform(2.5,7)) for _ in range(90)],.11,(1,.72,.42),30,'st')
# the marquee: stone pylon with a small bell tower
mw=Matrix.Translation((-13.5,58,0))@Matrix.Rotation(.18,4,'Z');b=MB();b.box(-4.6,0,0,4.6,3,16.6);b.box(-5.6,-.5,0,5.6,3.4,2.4);b.box(-5.2,-.3,2.4,5.2,3.2,2.9);b.box(-5,-.35,14.3,5,3.3,14.75);b.box(-5.2,-.5,16.4,5.2,3.4,17)
for k in range(9):a=k/8*3.1416;b.box(-3.3*math.cos(a)-.5,.4,17,-3.3*math.cos(a)+.5,2.6,17+1.7*math.sin(a)+.1)
b.box(1.8,.2,16.6,5.0,3.2,20.4);b.box(1.6,0,20.3,5.2,3.4,20.8)
for k in range(8):a=6.2832*(k+.5)/8;b.tube([(3.4+1.3*math.cos(a),1.7+1.3*math.sin(a),20.8),(3.4+1.3*math.cos(a),1.7+1.3*math.sin(a),23.4)],.2,8)
b.tube([(3.4,1.7,23.4),(3.4,1.7,23.9)],1.75,20);b.obj(stone,'pylon',False,mw)
d=MB();d.tube([(3.4,1.7,23.9+1.7*math.sin(t*1.5708/8)) for t in range(9)],[1.55*math.cos(t*1.5708/8.4) for t in range(9)],20);d.tube([(3.4,1.7,25.5),(3.4,1.7,26.9)],.06,6);d.obj(pbr('dome',(.28,.15,.09),.6,tex=1,scale=3,dark=.5),'dome',True,mw)
def L(p):return tuple(mw@V(p))
lamp('POINT',L((3.4,1.7,22)),(1,.62,.25),500,'D',.5);lamp('SPOT',L((-3,-6,.5)),(1,.72,.45),7000,'D',.3,L((-2,0,12)),.9);lamp('SPOT',L((4,-6,.5)),(1,.68,.4),7000,'D',.3,L((2.6,0,16)),.8)
f=MB();f.box(-3.9,-.25,4.9,3.1,.1,14);f.obj(blk,'fr',False,mw);s=MB();s.quad((-3.6,-.3,5.2),(2.8,-.3,5.2),(2.8,-.3,13.7),(-3.6,-.3,13.7));s.obj(emis('scr',(.02,.03,.09),1,'D'),'scr',False,mw)
sp=[];q=lambda t,a,b_,c,d_:tuple((1-t)**3*a[i]+3*t*(1-t)**2*b_[i]+3*t*t*(1-t)*c[i]+t**3*d_[i] for i in(0,1))
for seg in(((0,2.6),(.5,1.3),(2.3,.5),(2.05,-.9)),((2.05,-.9),(1.8,-1.9),(.5,-1.7),(.25,-1))):sp+=[q(t/10,*seg) for t in range(10)]
half=sp+[(.7,-2.6)];sh=half+[(-a,b_) for a,b_ in reversed(half)];m=MB();m.poly([(-.4+a,-.36,9.6+b_) for a,b_ in sh][::-1]);m.obj(emis('spade',(1,.55,.13),2.6,'A'),'spade',False,mw)
m=MB();m.quad((-3.1,-.36,5.6),(2.3,-.36,5.6),(2.3,-.36,6.3),(-3.1,-.36,6.3));m.obj(emis('scr2',(.35,.5,1),2.2,'B'),'s2',False,mw);m=MB();m.quad((-3,-.56,2.95),(2,-.56,2.95),(2,-.56,4.4),(-3,-.56,4.4));m.obj(emis('scr3',(.7,.8,1),3.4,'D'),'s3',False,mw)
bulbs([L(p) for p in along([(-4.8,-.5,14.95),(4.8,-.5,14.95)],.42)],.1,(1,.8,.45),26,'cor')
for x,y,h,s in((-21,50,6.5,1),(-17.5,48,5.2,2),(-8,49,7,3),(-4.6,52,5.4,4),(16,62,8,5),(23,60,7,6),(-29,55,7.5,8)):palm(x,y,h,s,up=(1,.7,.4) if s in(1,3) else None)
signal(20,40,-12.5,6.2)
for x,y in((27,46),(33,70),(-34,64),(7,80)):
    m=MB();m.tube([(x,y,0),(x,y,8)],.09,6);m.obj(blk);bulbs([(x,y,8.1)],.22,(1,.66,.32),40,'sod',False);lamp('POINT',(x,y,7.6),(1,.6,.28),900,'D',.3)
for i,(x,y,k,rot,c) in enumerate(((-9.5,36,'sedan',1.62,(.02,.02,.025)),(-3.5,36.5,'suv',1.6,(.09,.09,.095)),(3.4,36,'sedan',1.55,(.05,.012,.012)),(9.2,41,'sedan',-1.55,(.02,.03,.04)),(-16,41.5,'suv',-1.6,(.015,.015,.018)),(13.5,52,'sedan',.1,(.03,.03,.03)),(17,60,'suv',.05,(.02,.02,.02)),(10,66,'sedan',.05,(.1,.1,.1)))):car(x,y,rot,c,k)
# street lamp: a globe you can look at
x,y=3.25,9.6;m=MB();m.tube([(x,y,.14),(x,y,.5),(x,y,.55),(x,y,1),(x,y,1.05),(x,y,4.3)],[.24,.22,.15,.13,.08,.055],14);m.tube([(x,y,4.3),(x,y,4.4),(x,y,4.5)],[.06,.17,.12],14)
for k in range(6):
    a=6.2832*k/6;m.tube([(x+.13*math.cos(a),y+.13*math.sin(a),4.48),(x+.25*math.cos(a),y+.25*math.sin(a),4.75),(x+.2*math.cos(a),y+.2*math.sin(a),5.08)],.011,5)
m.tube([(x,y,5.06),(x,y,5.1),(x,y,5.25),(x,y,5.42)],[.25,.23,.1,.015],14);m.obj(green,'post',True);gl=MB();gl.tube([(x,y,4.5+.56*t/10) for t in range(11)],[.09+.115*math.sin(3.1416*(t/10)**.8) for t in range(11)],18);gl.obj(emis('globe',(1,.86,.6),3.6,'D',False),'globe',True);lamp('POINT',(x,y-.1,4.75),(1,.82,.55),130,'D',.2)
wr=MB()
for i in range(620):
    a=R.uniform(0,6.2832);rr=.3+R.gauss(0,.055);p=V((x+rr*math.cos(a),y-.12+R.gauss(0,.05),3.25+rr*math.sin(a)));d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*.1;s=d.cross(V((0,1,.3))).normalized()*.014;wr.quad(p-s,p+s,p+d+s*.3,p+d-s*.3)
wr.obj(pbr('fir',(.02,.05,.025),.5));bulbs([(x+.3*math.cos(6.28*i/11),y-.22,3.25+.3*math.sin(6.28*i/11)) for i in range(11)],.013,(1,.66,.25),30,'wr')
# awning corner, close overhead
P=[(-3.6,4.4,2.35),(-3.55,4.6,2.75),(-3.35,4.85,3.1),(-3.0,5.1,3.4),(-2.5,5.3,3.62),(-1.9,5.4,3.8)];m=MB()
for a,b_ in zip(P,P[1:]):m.quad(a,b_,(b_[0]-3,b_[1]-2.6,b_[2]+1.6),(a[0]-3,a[1]-2.6,a[2]+1.6));m.quad((a[0],a[1],a[2]-.13),(b_[0],b_[1],b_[2]-.13),b_,a)
m.obj(pbr('awn',(.05,.055,.02),.6,tex=1,scale=2,dark=.4));bulbs([(p[0],p[1],p[2]-.17) for p in along(P,.17)],.03,(1,.86,.56),7,'aw')
person_line([dict(x=-1.55,y=7.2,rot=.15,umb=True,h=1.8,walk=.16),dict(x=-.5,y=8.3,rot=.25,h=1.68,walk=-.18),dict(x=1.25,y=12.5,rot=2.9,umb=True,h=1.76,walk=.2),dict(x=5.4,y=11,rot=-.4,h=1.82,hat=True),dict(x=6.4,y=11.6,rot=-.2,umb=True,h=1.7),dict(x=-4.6,y=12,rot=1.2,h=1.75,walk=.22),dict(x=-3.2,y=17,rot=1.4,umb=True,h=1.8,walk=.2),dict(x=.2,y=19,rot=-1.5,h=1.7,walk=.2),dict(x=3.8,y=21,rot=1.3,umb=True,h=1.75,walk=.2),dict(x=6.8,y=24,rot=1.6,h=1.8,walk=.2),dict(x=-7.5,y=23,rot=1,umb=True,h=1.75),dict(x=-9.6,y=26,rot=1,h=1.75),dict(x=9.5,y=25,rot=1,umb=True,h=1.8)])
world((.02,.021,.027),(.085,.078,.092),1.3)
cam((0,0,1.62),(.0,40,2.6),25)
render('strip',int(sys.argv[1]),int(sys.argv[2]))
