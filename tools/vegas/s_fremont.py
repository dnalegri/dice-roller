from props import *
R=random.Random(11)
road=pbr('road',(.045,.046,.05),.35,tex=1,scale=.9,dark=.5,bump=.3,wet=(.07,.42),stain=.6);brk=pbr('brk',(.11,.075,.06),.8,tex=1,scale=1,dark=.4,stain=.9,brick=(.44,.15),mortar=.012);dk=pbr('dk',(.045,.042,.045),.75,tex=1,dark=.4,stain=.8);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);pave=pbr('pave',(.13,.12,.115),.5,tex=1,scale=1.5,dark=.4,brick=(1.2,1.2),wet=(.1,.45));white=pbr('wh',(.6,.58,.52),.45,tex=1,scale=2,dark=.4);redp=pbr('redp',(.22,.012,.01),.35,tex=1,scale=2,dark=.4)
m=MB();m.quad((-7,-6,0),(5.6,-6,0),(5.6,200,0),(-7,200,0));m.obj(road);m=MB();m.box(5.6,-6,-.2,30,200,.15);m.box(-30,-6,-.2,-7,200,.15);m.obj(pave)
m=MB()
for i in range(14):m.quad((-.76,5+i*7,.006),(-.62,5+i*7,.006),(-.62,8+i*7,.006),(-.76,8+i*7,.006))
m.obj(pbr('line',(.5,.42,.2),.4,tex=1,scale=3,dark=.2))
def shopm():
    m,n=nt('shop');N=n.nodes.new;L=n.links.new;g=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,2.2,.9);L(g.outputs['Position'],mp.inputs[0]);t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=7;L(mp.outputs[0],t.inputs['Vector']);r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[0].color=(.35,.13,.04,1);r.color_ramp.elements[1].position=.9;r.color_ramp.elements[1].color=(1,.5,.2,1);L(t.outputs[0],r.inputs[0]);e=N('ShaderNodeEmission');L(r.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);EM.append((e,.42,'D'));return m
def bld(x0,x1,y0,y1,h,mat,side,seed,lit=.12):
    r=random.Random(seed);m=MB();m.box(x0,y0,0,x1,y1,h);m.box(min(x0,x1)-.25,y0-.25,h-.7,max(x0,x1)+.25,y1+.25,h);m.obj(mat);x=(x0-.04) if side>0 else (x1+.04);w=MB();f=MB();b=MB()
    for z in np.arange(7.5,h-2,3.4):
        for y in np.arange(y0+1.2,y1-1.4,2.5):
            f.box(min(x,x-side*.1),y-.1,z-.1,max(x,x-side*.1),y+1.2,z);(w if r.random()<lit else b).quad((x,y,z),(x,y+1.1,z),(x,y+1.1,z+1.9),(x,y,z+1.9));f.box(min(x,x-side*.05),y+.52,z,max(x,x-side*.05),y+.58,z+1.9);f.box(min(x,x-side*.05),y,z+.92,max(x,x-side*.05),y+1.1,z+.98)
    f.obj(dk);b.obj(pbr('gls',(.006,.007,.009),.08,spec=.8))
    if w.v:w.obj(emis('wnd%d'%(seed%3),[(1,.6,.3),(1,.5,.25),(1,.7,.45)][seed%3],.3,'D',False))
bld(9,24,2,23,15,brk,1,1);bld(9,24,23.5,41,21,dk,1,2);bld(9,24,42,70,14,brk,1,3);bld(9,26,71,110,24,dk,1,4);bld(-26,-11,6,17,13,brk,-1,5);bld(-26,-11,17.5,34,19,dk,-1,6);bld(-26,-11,58,90,20,brk,-1,8)
# right canopy: white ribbed fascia, red tube, bulbs, and a lit ceiling
y0,y1=9,46;m=MB();m.box(5.7,y0,4.1,9,y1,5.3);m.obj(white);m=MB()
for i in range(int((y1-y0)/.28)):y=y0+i*.28;m.box(5.62,y,4.25,5.7,y+.1,5.15)
m.obj(white);m=MB();m.quad((5.75,y0,4.08),(9,y0,4.08),(9,y1,4.08),(5.75,y1,4.08));m.obj(redp)
for z in(4.12,5.28):m=MB();m.tube([(5.58,y0,z),(5.58,y1,z)],.035,8);m.tube([(5.6,y0-.02,z),(9,y0-.02,z)],.035,8);m.obj(emis('rtube',(1,.05,.025),9,'D',False))
bulbs([(5.56,y,z) for y in np.arange(y0,y1,.3) for z in(4.45,4.95)]+[(x,y0-.05,z) for x in np.arange(5.75,9,.3) for z in(4.45,4.95)],.055,(1,.74,.36),26,'can',run=6);bulbs([(x,y,4.04) for y in np.arange(y0+.2,y1,.55) for x in np.arange(6,9,.5)],.05,(1,.82,.5),20,'und',run=14)
for i,y in enumerate(np.arange(11,46,4)):lamp('AREA',(7.3,y,3.95),(1,.7,.36),80,'DAB'[i%3],2.4,(7.3,y,0));lamp('AREA',(5.3,y,4.7),(1,.55,.25),30,'AB'[i%2],2,(2,y,2))
sh=MB();pl=MB()
for i in range(12):
    y=10+i*3;sh.quad((8.94,y,.7),(8.94,y+2.1,.7),(8.94,y+2.1,3.2),(8.94,y,3.2));pl.box(8.8,y-.4,.15,9,y-.15,4.1);pl.box(8.88,y+1,.7,8.97,y+1.07,3.2)
sh.obj(shopm());ppl=MB()
for i in range(12):
    for k in range(2):
        yy_=10.4+i*3+k*.9+R.uniform(0,.4);ppl.box(8.88,yy_,.7,8.92,yy_+.28,1.75+R.uniform(-.1,.2));ppl.ball((8.88,yy_+.14,1.95),.12)
ppl.obj(blk);pl.obj(dk)
def sign(cx,y,z0,z1,w0,w1,mat,tilt=0):
    m=MB();a=[(cx-w0/2,y,z0),(cx+w0/2,y,z0),(cx+w1/2,y,z1),(cx-w1/2,y,z1)];m.poly(a);m.poly([(p[0],y+.7,p[2]) for p in a][::-1])
    for p,q in zip(a,a[1:]+a[:1]):m.quad(p,(p[0],y+.7,p[2]),(q[0],y+.7,q[2]),q)
    m.obj(mat);return a
# HOTEL blade
Y=27;teal=pbr('teal',(.012,.16,.17),.4,tex=1,scale=2,dark=.4);a=sign(4.4,Y,6.0,17.2,2.3,3.5,teal);m=MB()
for i in range(40):
    z=6.2+i*.275;w=(2.3+1.2*(z-6)/11.2)/2-.12;m.tube([(4.4-w,Y-.05,z),(4.4+w,Y-.05,z)],.03,6)
m.obj(emis('tealt',(.03,.72,.74),1.5,'D',False));lamp('AREA',(4.4,Y-1.4,11.5),(.05,.85,.88),260,'D',5,(3,Y-12,0),sy=9)
bulbs(along([(p[0],Y-.06,p[2]) for p in a+a[:1]],.27),.062,(1,.78,.42),34,'hb')
F=lambda x,y,z,rx=0:frame((x,y,z),(1,rx,0))
for i,c in enumerate('HOTEL'):
    s=1.92+.0*i;z=15.7-i*1.98;t=text(c,F(4.4,Y-.12,z),s*2.35,pbr('ltr',(.02,.008,.005),.5),depth=.03);bulbs(fill_bulbs(t,.15,.06),.042,(1,.66,.24),30,'lh%d'%(i%2));text(c,F(4.4,Y-.17,z),s*2.35,emis('red_%d'%(i%2),(1,.035,.02),11,'AB'[i%2] if i==3 else 'D',False),outline=.022)
sg=sign(4.4,Y+.02,5.2,6.0,2.0,2.3,redp);text('Rooms',F(4.4,Y-.05,5.6),1.2,emis('wn',(1,.72,.5),8,'D',False),'P',.02)
# LOOSE SLOTS box
Y2=14.5;a=sign(6.15,Y2,6.0,9.6,4.3,4.3,pbr('olv',(.05,.04,.008),.5,tex=1,scale=3,dark=.4))
for s,k in((.1,.05),(.28,.03)):m=MB();m.tube([(p[0]+(s if p[0]<6.15 else -s),Y2-.05,p[2]+(s if p[2]<8 else -s)) for p in a],k,8,True);m.obj(emis('red2',(1,.04,.02),13,'D',False))
bulbs(along([(p[0],Y2-.04,p[2]) for p in a+a[:1]],.24),.05,(1,.76,.38),34,'ls')
for i,(w,z) in enumerate((('LOOSE',8.5),('SLOTS',7.05))):text(w,F(6.15,Y2-.09,z),2.05,emis('ylw%d'%i,(1,.7,.05),9,'AB'[i],False),outline=.032);text(w,F(6.15,Y2-.07,z),2.05,emis('ylf%d'%i,(.5,.26,.01),.8,'AB'[i],False),depth=.01)
lamp('AREA',(7.2,Y2-1,8),(1,.32,.08),120,'A',3,(3,Y2-8,0));lamp('AREA',(7.2,Y2-1,7),(1,.36,.08),120,'B',3,(3,Y2-8,0))
# gold curls on the left
gold=pbr('gold',(.2,.1,.02),.35,.5,tex=1,scale=2,dark=.4)
for i in range(9):
    y=19+i*4.2;m=MB();pts=[]
    for c in range(9):
        for t in range(26):
            u=t/25;an=u*3.0;pts.append((-10.9+2.9*math.sin(an)**.8*(1-.1*abs(c-4)/4),y+c*.34,3.4+u*6.2))
    bulbs(pts,.075,(1,.52,.08),22,'gc',run=5);m.tube([(-11.2+2.4*math.sin(u/12*3.0)**.8,y+1.4,3.4+u/12*6.2) for u in range(13)],.3,8);m.obj(gold)
    lamp('AREA',(-7.6,y+.8,5),(1,.5,.12),70,'AB'[i%2],2,(-3,y,0))
m=MB();m.box(-11,17,2.9,-7.4,58,3.4);m.obj(redp);bulbs([(-7.35,y,z) for y in np.arange(17,58,.33) for z in(2.98,3.3)],.05,(1,.72,.3),26,'gl',run=6)
# BAR, on the near left
Y3=13.5;a=sign(-7.9,Y3,4.7,10.4,1.9,1.9,pbr('dred',(.03,.004,.004),.5,tex=1,scale=3))
for s in(.08,.22):m=MB();m.tube([(p[0]+(s if p[0]<-7.9 else -s),Y3-.05,p[2]+(s if p[2]<7.5 else -s)) for p in a],.035,8,True);m.obj(emis('red2',(1,.04,.02),13,'D',False))
for i,c in enumerate('BAR'):text(c,F(-7.9,Y3-.08,9.35-i*1.8),2.7,emis('tl%d'%i,(.05,.85,.9),9,'BDA'[i],False),outline=.04)
lamp('AREA',(-8.4,Y3-1,9),(1,.1,.06),120,'D',3,(-4,6,0))
# the great canopy at the end of the street
m=MB()
for i in range(12):
    y=66+i*7;P=[(-13+26*k/14,y,13+6*math.sin(3.1416*k/14)) for k in range(15)];m.tube(P,.13,6)
    if i<11:
        for k in range(0,15,2):m.tube([P[k],(P[k][0],y+7,P[k][2])],.07,5)
m.obj(blk);led=MB();led2=MB()
for i in range(26):
    for k in range(26):
        if R.random()<.55:(led if R.random()<.5 else led2).quad(*[(-13+26*u,68+(i+dy)*3,13.3+6*math.sin(3.1416*u)) for u,dy in((k/26,0),((k+.9)/26,0),((k+.9)/26,.85),(k/26,.85))])
led.obj(emis('led1',(.12,.1,.9),1.0,'A',False));led2.obj(emis('led2',(.45,.06,.7),.8,'B',False))
signal(6.1,49,-8,6,heads=(.1,.75),col=(.05,1,.55))
for x,y,k,c in((.9,17.5,'sedan',(.03,.035,.04)),(3.7,24.5,'suv',(.12,.12,.12)),(.9,31,'sedan',(.02,.02,.022)),(3.6,41,'suv',(.03,.01,.01))):car(x,y,0,c,k)
for x,y in((-3.6,29),(-3.4,44),(-5.6,37)):car(x,y,3.1416,(.02,.02,.02),k=.8)
person_line([dict(x=6.5,y=10.5,h=1.82,rot=.2,walk=.18,hat=True),dict(x=7.6,y=13,h=1.7,rot=3,walk=.2),dict(x=6.6,y=17,h=1.76,rot=.1,walk=.2),dict(x=7.3,y=17.6,h=1.66,rot=.1,walk=-.2),dict(x=7.9,y=23,h=1.8,rot=1.6),dict(x=6.6,y=27,h=1.75,rot=3),dict(x=-8.3,y=11.5,h=1.8,rot=-.6),dict(x=-9,y=12.2,h=1.7,rot=1.2),dict(x=-7.9,y=20,h=1.8,rot=.1,walk=.2),dict(x=-8.6,y=25,h=1.7,rot=3,walk=.2),dict(x=-8,y=31,h=1.75,rot=0,walk=.2)])
world((.0025,.003,.0045),(.012,.01,.014),1)
cam((-1.3,0,1.7),(.35,30,5.2),23)
render('fremont',int(sys.argv[1]),int(sys.argv[2]))
