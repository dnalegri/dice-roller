from props import *
R=random.Random(21)
road=pbr('road',(.06,.06,.063),.5,tex=1,scale=.8,dark=.55,bump=.3,wet=(.3,.68),stain=.6);pave=pbr('pave',(.14,.13,.12),.6,tex=1,scale=1.5,dark=.4,brick=(1.2,1.2));stone=pbr('stone',(.4,.33,.26),.75,tex=1,scale=1,dark=.5,stain=.8,brick=(1.4,.7),mortar=.012);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);line=pbr('line',(.5,.5,.47),.5,tex=1,scale=3,dark=.2,stain=1);dk=pbr('dk',(.05,.045,.045),.8,tex=1,dark=.4)
m=MB();m.quad((-18,-6,0),(18,-6,0),(18,900,0),(-18,900,0));m.obj(road);m=MB();m.box(-1.6,-6,-.2,1.6,900,.17);m.box(-60,-6,-.2,-18,900,.17);m.box(18,-6,-.2,60,900,.17);m.obj(pave)
m=MB()
for x in(-13.6,-9.6,-5.6,5.6,9.6,13.6):
    for i in range(40):m.quad((x-.07,4+i*9,.006),(x+.07,4+i*9,.006),(x+.07,7+i*9,.006),(x-.07,7+i*9,.006))
m.obj(line)
def rot(x,y,a):return Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z')
def hotel(x,y,w,d,h,a,name,col,win,lit,k,seed,g='D',crown=None):
    """a slab at an angle: ribs, floors, windows on its two near faces, a lit crown"""
    r=random.Random(seed);mw=rot(x,y,a);b=MB();b.box(-w/2,0,0,w/2,d,h);b.obj(pbr('gl_'+name,(.014,.016,.02),.16,spec=.7),'b',False,mw);s=MB();W=MB();fl=3.3;n=int(h/fl);nb=int(w/3.1);nd=int(d/3.1)
    for i in range(n+1):s.box(-w/2-.3,-.3,i*fl-.3,w/2+.3,d+.3,i*fl+.3)
    for j in range(nb+1):s.box(-w/2+w*j/nb-.14,-.32,0,-w/2+w*j/nb+.14,0,h)
    s.box(-w/2-.8,-.8,h,w/2+.8,d+.8,h+3.2);s.box(-w/5,d*.2,h+3,w/5,d*.7,h+9);s.obj(pbr('sl_'+name,col,.8,tex=1,scale=.05,dark=.45),'s',False,mw)
    for i in range(1,n):
        for j in range(nb):
            if r.random()<lit:p=-w/2+w*j/nb+.45;q=p+w/nb-1.0;z=i*fl+.7;W.quad((p,-.05,z),(q,-.05,z),(q,-.05,z+1.3),(p,-.05,z+1.3))
        for j in range(nd):
            if r.random()<lit:
                p=d*j/nd+.45;q=p+d/nd-1.0;z=i*fl+.7
                for sx in(-1,1):e=sx*(w/2+.05);W.quad((e,p,z),(e,q,z),(e,q,z+1.3),(e,p,z+1.3))
    W.obj(emis('wi_'+name,win,k,g,False),'w',False,mw)
    if crown:
        c=MB();c.box(-w/2-.9,-.95,h+.7,w/2+.9,-.82,h+1.2)
        for sx in(-1,1):e=sx*(w/2+.88);c.box(e-.06,-.8,h+.7,e+.06,d+.8,h+1.2)
        c.obj(emis('cr_'+name,crown,7,g,False),'c',False,mw)
hotel(-66,175,40,50,92,.42,'gold',(.17,.11,.06),(1,.62,.28),.34,.5,1,'D',(1,.6,.2))
hotel(-54,330,38,46,128,.16,'blue',(.05,.055,.065),(.6,.8,1),.14,.45,2,'A',(.2,.55,1))
hotel(-46,560,46,46,196,.06,'far1',(.06,.055,.06),(1,.75,.5),.12,.55,3,'D',(1,.75,.5))
hotel(66,205,40,54,84,-.42,'red',(.12,.05,.045),(1,.58,.3),.2,.5,4,'D',(1,.06,.05))
hotel(58,360,36,50,142,-.14,'glass',(.05,.055,.06),(1,.78,.52),.15,.45,5,'B',(.05,.8,.75))
hotel(52,620,52,46,150,0,'far2',(.06,.05,.055),(1,.7,.45),.16,.55,6,'D',(.6,.12,1))
hotel(-20,900,40,40,230,0,'far3',(.05,.05,.055),(1,.75,.5),.1,.6,7,'D')
# one tall needle tower, far down the road
m=MB();m.tube([(27,700,0),(27,700,60),(27,700,130),(27,700,205)],[7,4,3,3.4],10);m.tube([(27,700,205),(27,700,212),(27,700,222),(27,700,230)],[6,14,13,5],20);m.tube([(27,700,230),(27,700,290)],[1.2,.3],8);m.obj(pbr('ndl',(.1,.09,.09),.7));bulbs([(27+14.3*math.cos(k*.2618),700+14.3*math.sin(k*.2618),z) for k in range(24) for z in(213,218)],.7,(1,.7,.45),14,'nd');bulbs([(27,700,291)],1.3,(1,.05,.03),30,'nr',False)
# low fronts: awnings, doors and shop light along both pavements
for s in(-1,1):
    y=12
    i=0
    while y<330:
        L=R.uniform(14,26);h=R.uniform(7,14);x0=s*27;m=MB();m.box(min(x0,x0+s*16),y,0,max(x0,x0+s*16),y+L-1,h);m.box(min(x0-s*.5,x0),y,h-.6,max(x0-s*.5,x0),y+L-1,h);m.box(min(x0-s*3,x0),y+1,4.1,max(x0-s*3,x0),y+L-2,4.7);m.obj(dk);g='DAB'[i%3];w=MB();fx=x0-s*.03
        for k in range(int(L/2.4)-1):
            if R.random()<.8:a=y+.8+k*2.4;w.quad((fx,a,.5),(fx,a+1.9,.5),(fx,a+1.9,3.5),(fx,a,3.5))
        w.obj(emis('sh%d'%(i%4),[(1,.5,.2),(1,.62,.3),(1,.35,.18),(.3,.5,.8)][i%4],.45,'D',False));e=x0-s*3.05;c=[(1,.05,.03),(.05,.8,.85),(1,.55,.1),(1,.1,.4)][(i+(s>0))%4]
        m=MB();m.tube([(e,y+1,4.7),(e,y+L-2,4.7)],.05,6);m.obj(emis('ne%d'%((i+(s>0))%4)+g,c,9,g,False));bulbs([(e,q,4.3) for q in np.arange(y+1.2,y+L-2,.5)],.07,(1,.7,.34),20,'aw');lamp('AREA',(x0-s*1.6,y+L/2,4),(1,.62,.32),190,g,3,(x0-s*4,y+L/2,0));lamp('AREA',(e-s*.4,y+L/2,4.8),c,70,g,3,(s*8,y+L/2,0));y+=L;i+=1
# signs: tall boards on posts, nothing a real place owns
F=lambda x,y,z,a=0:frame((x,y,z),(math.cos(a),math.sin(a),0))
def board(x,y,w,z0,z1,a,rim,g,face=(.02,.012,.02)):
    fr=rot(x,y,a);m=MB();m.box(-w/2,0,z0,w/2,1,z1);m.obj(pbr('bf%s'%(face,),face,.5,tex=1,scale=2),'b',False,fr);m=MB();m.box(-.7,.2,0,.7,.8,z0);m.obj(stone,'p',False,fr);P=[(-w/2,-.08,z0),(w/2,-.08,z0),(w/2,-.08,z1),(-w/2,-.08,z1)];P=[tuple(fr@V(p)) for p in P];m=MB();m.tube(P,.07,8,True);m.obj(emis('rm%s'%(rim,)+g,rim,9,g,False));bulbs(along([tuple(V(p)+V((0,-.08,0))) for p in P+P[:1]],.45),.085,(1,.74,.4),26,'bb');return fr
fr=board(-20.5,31,4.4,4.8,17,.22,(1,.05,.03),'D')
for i,c in enumerate('SHOWS'):
    p=fr@V((0,-.15,15.4-i*2.3));text(c,F(*p,.22),3.3,emis('sw%d'%(i%2),(1,.62,.22),7,'AB'[i%2],False),outline=.055)
lamp('AREA',tuple(fr@V((0,-2,11))),(1,.4,.16),420,'D',4,(-8,18,0))
fr=board(21,47,6.4,5.4,15.5,-.26,(.05,.8,.85),'D',(.012,.02,.03))
s_=MB();s_.quad((-2.9,-.05,5.8),(2.9,-.05,5.8),(2.9,-.05,9.6),(-2.9,-.05,9.6));s_.obj(emis('scr',(.24,.05,.5),1.5,'A'),'s',False,fr);s_=MB()
for k in range(4):s_.box(-2.3+.3*k,-.12,6.3+k*.8,2.3-.5*k,-.07,6.7+k*.8)
s_.obj(emis('scrt',(1,.6,.8),2.6,'B',False),'s',False,fr);p=fr@V((0,-.15,12.6));text('Casino',F(*p,-.26),3.6,emis('cas',(1,.1,.32),9,'D',False),'P',outline=.055)
lamp('AREA',tuple(fr@V((0,-2,10))),(.4,.3,1),420,'A',4,(9,28,0));lamp('AREA',tuple(fr@V((0,-2,12))),(1,.12,.35),260,'B',4,(9,28,0))
fr=board(-21,92,6,6,22,.15,(1,.55,.1),'B');p=fr@V((0,-.15,14))
for i,c in enumerate('HOTEL'):p=fr@V((0,-.15,20-i*3));text(c,F(*p,.15),4,emis('ho',(1,.72,.3),7,'D',False),outline=.07)
for x,y,h,c,e in((-52,140,92,(1,.55,.22),60000),(52,168,84,(1,.2,.12),30000),(-42,290,128,(.4,.6,1),50000),(48,320,142,(.4,.8,.8),45000)):lamp('SPOT',(x*.8,y,6),c,e*8,'D',3,(x*1.05,y+40,h*.55),1.1,.8)
# foot bridge over the road
m=MB();m.box(-24,118,6.4,24,122,7);m.box(-24,118,8.1,24,118.2,8.3);m.box(-24,118,9.6,24,122,9.9)
for i in range(33):m.box(-24+i*1.5-.05,118,7,-24+i*1.5+.05,118.15,9.6)
for x in(-23,-1,21):m.box(x,118.5,0,x+2,121.5,6.4)
m.obj(dk);m=MB();m.box(-24,117.9,6.55,24,117.97,6.7);m.obj(emis('br',(.3,.6,1),6,'D',False));bulbs([(-23+i*2.3,120,9.5) for i in range(21)],.12,(1,.8,.55),14,'bl',False);person_line([dict(x=x,y=118.7,z=7,h=1.75,rot=r_) for x,r_ in((-9,0),(-7.5,1),(3,2),(8,0),(9,.4),(13,1))])
for i in range(16):palm((-.5,.5)[i%2],44+i*15,R.uniform(7.5,9.5),i,up=(1,.62,.34) if i<9 else None,z=.17)
for i in range(10):
    for s in(-1,1):palm(s*20.2,24+i*17+R.uniform(-3,3),R.uniform(8,11),40+i*2+(s>0),n=20)
for i in range(16):
    for s in(-1,1):
        y=26+i*24;m=MB();m.tube([(s*18.6,y,0),(s*18.6,y,9.4),(s*16.2,y,10)],.09,6);m.obj(blk);bulbs([(s*16.1,y,9.9)],.17,(1,.66,.34),36,'sod',False)
        if i<7:lamp('SPOT',(s*16.1,y,9.8),(1,.62,.32),1500,'D',.3,(s*12,y,0),2.2)
signal(2.2,64,15,6.6,heads=(.2,.6,1));signal(-2.2,70,-15,6.6,heads=(.2,.6,1),col=(.05,1,.5))
# traffic: tail lights away on the right, head lights coming on the left
C=[(.02,.022,.026),(.1,.1,.105),(.05,.012,.012),(.015,.025,.04),(.16,.15,.14)]
for x,y0 in((3.7,17),(7.6,24),(11.6,14),(15.4,33)):
    y=y0
    for k in range(5):car(x+R.uniform(-.2,.2),y,R.uniform(-.02,.02),C[R.randrange(5)],R.choice(['sedan','suv']),on=y<75,k=1.2);y+=R.uniform(9,19)
for x,y0 in((-3.7,30),(-7.6,20),(-11.6,36),(-15.4,27)):
    y=y0
    for k in range(4):car(x+R.uniform(-.2,.2),y,3.1416+R.uniform(-.02,.02),C[R.randrange(5)],R.choice(['sedan','suv']),on=y<70,k=.55);y+=R.uniform(11,22)
bulbs([(s*(3.7+3.9*R.randrange(4))+o,y,.8) for s,o,y in[(1,q,R.uniform(130,560)) for _ in range(110) for q in(-.6,.6)]],.13,(1,.03,.015),26,'t2',False);bulbs([(-(3.7+3.9*R.randrange(4))+o,y,.7) for o,y in[(q,R.uniform(130,560)) for _ in range(110) for q in(-.6,.6)]],.13,(1,.84,.62),30,'h2',False)
bulbs([(s*R.uniform(24,60),R.uniform(340,800),R.uniform(3,28)) for s in(-1,1) for _ in range(120)],.45,(1,.62,.32),12,'far')
person_line([dict(x=-1.0,y=9.8,z=.17,h=1.8,rot=.1,walk=.2,hat=True),dict(x=.75,y=12.5,z=.17,h=1.7,rot=.2,walk=-.2)]+[dict(x=s*R.uniform(19,23),y=R.uniform(16,70),z=.17,h=R.uniform(1.62,1.86),rot=R.uniform(0,6),walk=.18) for s in(-1,1) for _ in range(16)])
lamp('SPOT',(-14,150,2),(.6,.7,1),10,'D',1,(-20,170,200),.05)
world((.006,.007,.013),(.075,.045,.05),1)
cam((.9,-2.5,2.5),(.2,60,5.6),23)
render('boulevard',int(sys.argv[1]),int(sys.argv[2]))
