from lib import *
R=random.Random(4);bend=lambda y:0 if y<18 else .0052*(y-18)**2
wall=pbr('wall',(.52,.5,.45),.75,tex=1,scale=1,dark=.62,bump=.5,brick=(1.6,.42),mortar=.016,stain=.75);ceil=pbr('ceil',(.075,.078,.08),.8,tex=1,dark=.4,stain=1);road=pbr('road',(.075,.088,.095),.42,tex=1,scale=1.2,dark=.55,bump=.35,wet=(.2,.5),stain=.5);kerb=pbr('kerb',(.26,.27,.26),.7,tex=1,dark=.4,stain=.8);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);white=pbr('line',(.55,.57,.56),.5,tex=1,scale=3,dark=.2,stain=1)
def sweep(prof,mat,y0=-4,y1=110,n=90,name='s'):
    m=MB()
    for i in range(n):
        a,b=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n
        for p,q in zip(prof,prof[1:]): m.quad((p[0]+bend(a),a,p[1]),(q[0]+bend(a),a,q[1]),(q[0]+bend(b),b,q[1]),(p[0]+bend(b),b,p[1]))
    return m.obj(mat,name)
sweep([(-4.6,0),(5.6,0)],road);sweep([(-4.6,0),(-4.6,.2),(-6.0,.26)],kerb);sweep([(-6.0,.26),(-6.0,5.3)],wall);sweep([(-6.0,5.3),(9.5,5.3)],ceil);sweep([(5.6,0),(5.6,.85),(6.0,.85),(6.0,0),(9.3,.2)],kerb);sweep([(9.3,.2),(9.3,5.3)],wall)
for x in(-4.25,5.2):sweep([(x-.06,.006),(x+.06,.006)],white)
m=MB()
for i in range(22):
    y=4.4+i*6;m.quad((-.06+.5+bend(y),y,.007),(.06+.5+bend(y),y,.007),(.06+.5+bend(y+2.2),y+2.2,.007),(-.06+.5+bend(y+2.2),y+2.2,.007))
m.obj(emis('dash',(.5,.56,.58),.3))
m=MB()
for i in range(20):
    y=1+i*6;b=bend(y);m.box(-6+b,y-.22,4.95,9.5+b,y+.22,5.3)
m.obj(ceil)
# railing on the right, bill panels behind it
m=MB()
for z in(1.3,1.7,2.05):m.tube([(5.8+bend(y),y,z) for y in range(-2,100,2)],.03,6)
for i in range(60):
    y=i*1.6;m.tube([(5.8+bend(y),y,.85),(5.8+bend(y),y,2.05)],.03,6)
m.obj(blk)
for i,y in enumerate((13,27,41,55)):
    m=MB();b=bend(y);g='A' if i%2 else 'B'
    m.box(9.22+b,y,1.5,9.27+b,y+1.6,3.4);m.obj(emis('ad%d'%i,(.02,.13,.17),.35,g));q=MB();q.box(9.19+b,y+.25,2.0,9.23+b,y+1.35,2.12);q.box(9.19+b,y+.25,1.75,9.23+b,y+.95,1.82);q.ball((9.2+b,y+.8,2.75),.33);q.obj(emis('adx%d'%i,(.25,.8,.85),.5,g));lamp('AREA',(9+b,y+.8,2.4),(.2,.8,.9),14,g,1.2,(5+b,y+.8,0));m=MB();m.box(9.1+b,y-.1,1.4,9.24+b,y+1.7,1.5);m.box(9.1+b,y-.1,3.4,9.24+b,y+1.7,3.5);m.obj(blk)
# wall washers: scallops of light down the brick
for i in range(19):
    y=5.2+i*5.2;b=bend(y);g='D' if i%3 else 'A';m=MB();m.box(-5.75+b,y-.18,5.0,-5.5+b,y+.18,5.12);m.obj(blk)
    lamp('SPOT',(-5.35+b,y,4.95),(1,.93,.78),420,g,.04,(-6.05+b,y,1.6),1.9,.6)
    if i>4:lamp('SPOT',(8.6+b,y,4.9),(1,.93,.78),60,'D',.05,(9.4+b,y,1.6),1.3,.6)
# paired ceiling lamps
for i in range(11):
    y=7+i*9.5;b=bend(y);g='B' if i==1 else 'D'
    for x in(-2.4,3.6):
        m=MB();m.box(x-.33+b,y-.42,5.2,x+.33+b,y+.42,5.24);m.obj(blk);m=MB();m.box(x-.26+b,y-.34,5.17,x+.26+b,y+.34,5.2);m.obj(emis('tube_'+g,(.82,1,.97),16,g,False));lamp('AREA',(x+b,y,5.1),(.55,.9,1),105,g,.5,(x+b,y,0))
# the far mouth, faint and warm
b=bend(92);lamp('AREA',(b-2,92,3),(1,.55,.28),500,'A',5,(bend(60),60,1))
person(-5.05,17.2,.24,1.84,rot=2.4,coat=True,hat=False,seed=3,mat=pbr('coat',(.006,.006,.008),.6))
world((.004,.006,.009),(.01,.012,.016),.6)
cam((-.35,-2.6,1.55),(.55,20,1.5),25,-.03)
render('tunnel',int(sys.argv[1]),int(sys.argv[2]))
