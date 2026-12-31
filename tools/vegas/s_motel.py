from props import *
R=random.Random(5)
road=pbr('road',(.05,.052,.055),.4,tex=1,scale=.7,dark=.5,bump=.35,wet=(.04,.42),stain=.6);stu=pbr('stucco',(.27,.24,.2),.8,tex=1,scale=1,dark=.6,stain=.95);trim=pbr('trim',(.16,.1,.07),.7,tex=1,scale=2,dark=.4);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);door=[pbr('d1',(.03,.11,.115),.5,tex=1,scale=3,dark=.5),pbr('d2',(.17,.03,.02),.5,tex=1,scale=3,dark=.5)];roof=pbr('roof',(.05,.045,.045),.8,tex=1);gls=pbr('gls',(.006,.007,.009),.06,spec=.9)
m=MB();m.quad((-120,-8,0),(120,-8,0),(120,260,0),(-120,260,0));m.obj(road)
mw=Matrix.Translation((-13.5,9,0))@Matrix.Rotation(-.42,4,'Z') # local: length along y, front faces +x
N=9;U=4.2;b=MB();b.box(-8,0,0,0,N*U,6.3);b.obj(stu,'b',False,mw);b=MB();b.box(-8.5,-.6,6.3,2.1,N*U+.6,6.62);b.obj(roof,'r',False,mw);s=MB();s.box(0,0,2.95,1.8,N*U,3.15);s.box(-.02,-.1,.0,1.7,N*U,.14);s.obj(trim,'s',False,mw);rl=MB()
for z in(3.55,4.1):rl.tube([(1.75,0,z),(1.75,N*U,z)],.03,6)
for i in range(int(N*U/.28)):rl.tube([(1.75,i*.28,3.15),(1.75,i*.28,4.1)],.012,4)
for i in range(N+1):rl.tube([(1.75,i*U,0),(1.75,i*U,6.3)],.055,6)
for i in range(9):rl.box(1.9+i*.3,-1.6,i*.34,2.25+i*.3,-.5,i*.34+.06)
rl.obj(blk,'rail',False,mw)
P=lambda p:tuple(mw@V(p))
for f in(0,1):
    z=.14+f*3.01
    for i in range(N):
        y=i*U;q=MB();q.box(-.02,y+.5,z,.05,y+1.42,z+2.08);q.obj(door[(i+f)%2],'d',False,mw);q=MB();q.box(-.02,y+1.8,z+.8,.06,y+3.75,z+.88);q.box(-.02,y+1.8,z+2,.06,y+3.75,z+2.08);q.box(-.02,y+1.8,z+.8,.06,y+1.87,z+2.08);q.box(-.02,y+3.68,z+.8,.06,y+3.75,z+2.08);q.box(0,y+2,z+.28,.42,y+2.75,z+.72);q.obj(trim,'w',False,mw)
        lit={(0,1):1,(0,4):1,(1,2):1,(1,5):1,(1,6):1,(0,7):1}.get((f,i),0);q=MB()
        if lit:
            for k in range(13):
                a=y+1.87+k*.14;q.quad((.02,a,z+.88),(.05 if k%2 else .02,a+.14,z+.88),(.05 if k%2 else .02,a+.14,z+2),(.02,a,z+2))
            q.obj(emis('cur%d'%((i+f)%3),[(1,.55,.22),(1,.68,.36),(.8,.42,.2)][(i+f)%3],[.8,.55,.45][0] if 0 else .3,'DAB'[(i+f)%3]),'c',False,mw);lamp('AREA',P((.3,y+2.8,z+1.4)),(1,.6,.28),30,'DAB'[(i+f)%3],1.2,P((6,y+2.8,0)))
        else:q.quad((.02,y+1.87,z+.88),(.02,y+3.68,z+.88),(.02,y+3.68,z+2),(.02,y+1.87,z+2));q.obj(gls,'g',False,mw)
        if (i*3+f)%5:
            bulbs([P((.12,y+1.6,z+2.25))],.07,(1,.7,.36),22,'pl',False);lamp('POINT',P((.3,y+1.6,z+2.2)),(1,.62,.3),34,'D',.06)
# the sign
X,Y=6.3,15.5;pn=pbr('teal',(.01,.11,.12),.4,tex=1,scale=2,dark=.35,stain=.9);F=lambda x,y,z,s=0:frame((x,y,z),(1,.12+s,0));D=lambda u,z,o=0:tuple(V((X+u,Y+.12*u-.06-o,z)))
a=[(-1.05,4.5),(1.0,4.5),(1.4,10.7),(-1.25,10.2)];m=MB();m.poly([D(u,z,0) for u,z in a]);m.poly([D(u,z,-.6) for u,z in a][::-1])
for p,q in zip(a,a[1:]+a[:1]):m.quad(D(*p),D(p[0],p[1],-.6),D(q[0],q[1],-.6),D(*q))
m.obj(pn);m=MB();m.tube([D(-.6,0,-.3),D(-.6,5,-.3)],.13,8);m.tube([D(.6,0,-.3),D(.6,5,-.3)],.13,8);m.obj(blk)
ins=lambda k:[(u*(1-k),7.4+(z-7.4)*(1-k*.32)) for u,z in a]
q=ins(.13);m=MB();m.tube([D(u,z,.05) for u,z in q],.035,8,True);m.obj(emis('teat',(.04,.85,.82),8,'D',False));bulbs(along([D(u,z,.05) for u,z in a+a[:1]],.24),.05,(1,.7,.32),30,'sb')
for i,c in enumerate('MOTEL'):
    z=9.45-i*1.06;g='DADBD'[i];text(c,F(X,Y-.1,z),1.95,pbr('ltr',(.12,.012,.008),.5),depth=.03);k=[12,12,12,3,12][i];text(c,F(X,Y-.17,z),1.95,emis('rl%d'%i,(1,.045,.02),k,g,False),outline=.03)
b_=[(-2.0,3.2),(1.95,3.2),(1.95,4.35),(-2.0,4.35)];m=MB();m.poly([D(u,z,.05) for u,z in b_]);m.poly([D(u,z,-.35) for u,z in b_][::-1]);m.obj(pbr('sbk',(.02,.008,.012),.5,tex=1,scale=3));m=MB();m.tube([D(u*.96,3.78+(z-3.78)*.88,.1) for u,z in b_],.022,8,True);m.obj(emis('oran',(1,.32,.06),8,'D',False));text('Vacancy',F(X,Y-.2,3.8),1.5,emis('pink',(1,.09,.3),9,'B',False),'P',outline=.024)
lamp('AREA',D(0,9,1.2),(.08,.8,.78),240,'D',2.4,(X-3,0,0),sy=6);lamp('AREA',D(0,8.5,1.2),(1,.12,.06),130,'A',2.4,(X-2,2,0),sy=6);lamp('AREA',D(0,3.8,1),(1,.15,.35),46,'B',3,(X-1,4,0));lamp('AREA',D(-1.8,8.5,.2),(.1,.75,.72),200,'D',4,P((1,10,3)))
car(-3.4,11.6,.5,(.035,.05,.05),'sedan',on=False,g='W');car(-6.0,20,.62,(.05,.02,.016),'suv',on=False,g='W');car(1.2,24,-1.2,(.02,.02,.022),'sedan',k=.8)
for x,y,h,s in((10.4,18,9.5,1),(3.2,32,10.5,2),(13.5,27,12,3),(-2,48,11,4)):palm(x,y,h,s)
m=MB()
for x,y in((11.2,12),(12.2,40),(13,75)):m.tube([(x,y,0),(x,y,10.5)],.14,8);m.box(x-1.5,y-.08,9.6,x+1.5,y+.08,9.78)
m.obj(trim)
m=MB()
for (x0,y0),(x1,y1) in(((11.2,12),(12.2,40)),((12.2,40),(13,75)),((11.2,12),(-20,3))):
    for o in(-1.3,0,1.3):m.tube([(x0+o+(x1-x0)*t/14,y0+(y1-y0)*t/14,9.8-1.6*math.sin(3.1416*t/14)) for t in range(15)],.014,4)
m.obj(blk)
# chain link, far street, hills
for i in range(26):
    x=-60+i*6;h=R.uniform(3,7);m=MB();m.box(x,90,0,x+5.5,98,h);m.obj(roof)
bulbs([(R.uniform(-70,70),R.uniform(70,88),R.uniform(1.5,5.5)) for _ in range(60)],.1,(1,.62,.32),26,'st')
bulbs([(-6,70,8),(18,62,8),(30,75,8)],.2,(1,.66,.32),40,'sod',False)
person(1.7,9.2,0,1.8,rot=.9,hat=True,seed=2,walk=.12)
world((.012,.015,.02),(.06,.055,.058),1.3)
cam((-1.6,-1,1.65),(.35,20,3.1),23)
render('motel',int(sys.argv[1]),int(sys.argv[2]))
