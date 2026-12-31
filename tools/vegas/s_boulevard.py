def fat_palm(x,y,h,seed,z=.17,lit=0):
    r=random.Random(seed);tr=MB();lx,ly=r.uniform(-.5,.5),r.uniform(-.4,.4);N=26;P=[(x+lx*(k/N)**2,y+ly*(k/N)**2,z+h*k/N) for k in range(N+1)];w=[(.27-.05*k/N)*(1+.07*(k%2)) for k in range(N+1)]
    for k in range(N-3,N+1):w[k]*=(1.3,1.6,1.55,1.1)[k-N+3]
    tr.tube(P,w,12);tr.obj(pbr('trunk2',(.2,.14,.09),.85,tex=1,scale=4,dark=.25,bump=.8),'trunk',True);t=V(P[-1]);f=MB();rc=MB();n=52
    for i in range(n):
        a=i*2.39996+r.uniform(-.1,.1);e=1.35-2.0*(i/n)+r.uniform(-.1,.1);l=3.1*r.uniform(.85,1.1);d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));p=t;pts=[p];M=16
        for k in range(M):d=(d+V((0,0,-.055-.006*k))).normalized();p=p+d*l/M;pts.append(p)
        rc.tube(pts,[.03*(1-.8*k/M) for k in range(M+1)],4)
        for k in range(1,M):
            q=pts[k];d=(pts[k+1]-q).normalized();sd=d.cross(V((0,0,1)));sd=sd.normalized() if sd.length>.01 else V((1,0,0));ww=l*.21*math.sin(3.1416*min(1,k/M*.86+.12))**.7
            for g in(-1,1):
                for hh in(0,.33,.66):b=q+d*hh*l/M;tip=b+sd*g*ww+d*ww*.75+V((0,0,-ww*.4*r.uniform(.6,1.3)));f.quad(b,b+d*.045,tip+d*.008,tip)
    f.obj(pbr('frond2',(.09,.085,.04),.55),'frond');rc.obj(pbr('rib',(.12,.09,.05),.6),'rib')
    if lit:lamp('SPOT',(x-1.6,y-1.4,z+.3),(1,.55,.22),lit*2.6,'D',.2,(x,y,z+h+.4),.85);lamp('POINT',(x-2.6,y-2.4,z+h+.2),(1,.55,.22),lit*.13,'D',.3)
# built from what the reference photos and videos show: floodlit facades with dark windows, balcony-line towers, stone sign towers, arcades
from props import *
R=random.Random(21)
road=pbr('road',(.055,.055,.058),.55,tex=1,scale=.8,dark=.55,bump=.3,wet=(.3,.62),stain=.7);pave=pbr('pave',(.15,.14,.125),.6,tex=1,scale=1.5,dark=.4,brick=(1.2,1.2));stone=pbr('stone',(.42,.34,.25),.75,tex=1,scale=1,dark=.5,stain=.75,brick=(1.4,.7),mortar=.012);cream=pbr('cream',(.45,.36,.25),.75,tex=1,scale=.35,dark=.6,stain=.5);roofm=pbr('mansard',(.035,.045,.05),.5,tex=1,scale=.4,dark=.4);blk=pbr('blk',(.02,.022,.024),.45,spec=.6);line=pbr('line',(.42,.42,.4),.6,tex=1,scale=3,dark=.15,stain=1);glass=pbr('glsd',(.01,.011,.013),.12,spec=.7);grey=pbr('greyw',(.27,.25,.25),.8,tex=1,scale=.3,dark=.6);hedge=pbr('hedge',(.02,.03,.015),.8,tex=1,scale=9,dark=.15,bump=1)
m=MB();m.quad((-18,-6,0),(18,-6,0),(18,900,0),(-18,900,0));m.obj(road);m=MB();m.box(-1.8,-6,-.2,1.8,900,.17);m.box(-90,-6,-.2,-18,900,.17);m.box(18,-6,-.2,130,900,.17);m.obj(pave)
m=MB()
for x in(-13.6,-9.6,-5.6,5.6,9.6,13.6):
    for i in range(40):m.quad((x-.07,4+i*9,.006),(x+.07,4+i*9,.006),(x+.07,7+i*9,.006),(x-.07,7+i*9,.006))
m.obj(line)
for s in(-1,1):
    m=MB()
    for y in np.arange(9,170,.6):
        for k in range(2):m.ball((s*R.uniform(.5,1.1),y+R.uniform(-.3,.3),.45+R.uniform(0,.35)),R.uniform(.3,.45))
    m.obj(hedge,'h',True)
def wall(path,z0,z1,fl,bay,mat,win=.5,wh=.56,name='f',depth=.5,lit=.02,seed=0,litc=(1,.6,.3)):
    """a real facade: piers, spandrels, sills, recessed dark glass. path runs left to right as seen from the street"""
    r=random.Random(seed);W=MB();G=MB();L=MB();pts=[V((*p,0)) for p in path];seg=[]
    for a,b in zip(pts,pts[1:]):
        n=max(1,round((b-a).length/bay));seg+=[(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    nf=int((z1-z0)/fl)
    for a,b in seg:
        d=(b-a);l=d.length;u=d/l;o=V((u.y,-u.x,0));P=lambda t,q,z:a+u*(t*l)+o*q+V((0,0,z));w0,w1=.5-win/2,.5+win/2
        def bx(t0,t1,q0,q1,za,zb):
            c=[P(t0,q0,za),P(t1,q0,za),P(t1,q1,za),P(t0,q1,za),P(t0,q0,zb),P(t1,q0,zb),P(t1,q1,zb),P(t0,q1,zb)];i=len(W.v);W.v+=[tuple(k) for k in c];W.f+=[tuple(i+k for k in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
        bx(0,w0,-depth,0,z0,z1);bx(w1,1,-depth,0,z0,z1);bx(-.07,.07,0,.42,z0,z1)
        for i in range(nf+1):
            z=z0+i*fl;h=fl*(1-wh);bx(w0,w1,-depth,-.05,z-h/2,z+h/2)
            if i<nf:
                bx(w0-.05,w1+.05,-.05,.16,z+h/2-.12,z+h/2+.04);q=(P(w0,-depth+.08,z+h/2),P(w1,-depth+.08,z+h/2),P(w1,-depth+.08,z+fl-h/2),P(w0,-depth+.08,z+fl-h/2));(L if r.random()<lit else G).quad(*q);bx(.49,.51,-depth+.08,-depth+.16,z+h/2,z+fl-h/2)
    W.obj(mat,name);G.obj(glass,name)
    if L.v:L.obj(emis('lit_'+name,litc,.5,'D',False))
    return seg
def band(path,z,h,out,mat,name='band'):
    m=MB();p=[V((*q,0)) for q in path];N=[]
    for i in range(len(p)):
        a=p[max(0,i-1)];b=p[min(len(p)-1,i+1)];u=(b-a).normalized();N.append(V((u.y,-u.x,0)))
    for i in range(len(p)-1):
        a,b,na,nb=p[i],p[i+1],N[i],N[i+1];f=lambda q,n,o,zz:tuple(q+n*o+V((0,0,zz)));m.quad(f(a,na,out,z),f(b,nb,out,z),f(b,nb,out,z+h),f(a,na,out,z+h));m.quad(f(a,na,out,z+h),f(b,nb,out,z+h),f(b,nb,-1,z+h),f(a,na,-1,z+h));m.quad(f(a,na,-.2,z),f(b,nb,-.2,z),f(b,nb,out,z),f(a,na,out,z))
    m.obj(mat,name);return p,N
def flood(path,z,step,aim,col,e,out=5,g='D',ang=.75):
    for q in along([(*p,0) for p in path],step):
        i=min(range(len(path)-1),key=lambda k:(V((*path[k],0))-V(q)).length);u=(V((*path[i+1],0))-V((*path[i],0))).normalized();o=V((u.y,-u.x,0));s=V(q)+o*out;lamp('SPOT',(s.x,s.y,z),col,e,g,.4,(q[0]-o.x*.5,q[1]-o.y*.5,z+aim),ang,.9)
# 1. the grand curved hotel, gold from its own floodlights
A=[(20+62*t,236-46*t+20*math.sin(3.1416*t)) for t in[k/14 for k in range(15)]]
terra=pbr('terra',(.2,.085,.055),.75,tex=1,scale=.3,dark=.6,stain=.4);spd=pbr('spd',(.05,.035,.03),.7)
wall(A,5,14,4.4,4.4,cream,.5,.62,'gh0',.7,.2,1);wall(A,15,56,3.1,4.4,terra,.46,.74,'gh1',.55,.10,2,(1,.8,.55));wall(A,57.4,66.6,4.6,4.4,terra,.5,.8,'gh2',.6,.14,3,(1,.8,.55))
# pale piers either side of each window stack: this is what makes the facade read as stripes
pm=MB();sg=[];pp=[V((*q,0)) for q in A]
for a_,b_ in zip(pp,pp[1:]):n=max(1,round((b_-a_).length/4.4));sg+=[(a_+(b_-a_)*i/n,a_+(b_-a_)*(i+1)/n) for i in range(n)]
for a_,b_ in sg:
    u=(b_-a_).normalized();o=V((u.y,-u.x,0));l=(b_-a_).length
    for t in(.2,.8):
        for z0_,z1_ in((15,56),(57.4,65.6)):c=a_+u*l*t;q=lambda e,k,z:tuple(c+u*e+o*k+V((0,0,z)));pm.quad(q(-.26,.3,z0_),q(.26,.3,z0_),q(.26,.3,z1_),q(-.26,.3,z1_));pm.quad(q(-.26,0,z0_),q(-.26,.3,z0_),q(-.26,.3,z1_),q(-.26,0,z1_));pm.quad(q(.26,.3,z0_),q(.26,0,z0_),q(.26,0,z1_),q(.26,.3,z1_))
    c=a_+u*l*.5;q=lambda e,k,z:tuple(c+u*e+o*k+V((0,0,z)));pm.poly([q(-1.5,.5,65.4),q(1.5,.5,65.4),q(0,.5,66.6)])
pm.obj(pbr('pier',(.75,.68,.56),.7,tex=1,scale=.3,dark=.7,stain=.3),'pier')
for z,h,o in((4,1,1.2),(14,1,1.0),(56,1.2,1.1),(66.8,1.5,1.7)):band(A,z,h,o,pbr('pier',(1,1,1)))
for z,k in((57.25,3.2),(68.4,4.5)):
    P_=[];
    for i,q in enumerate(A):u=(V((*A[min(i+1,14)],0))-V((*A[max(i-1,0)],0))).normalized();o=V((u.y,-u.x,0));P_.append(tuple(V((*q,z))+o*1.75))
    m=MB();m.tube(P_,.13,6);m.obj(emis('cove%d'%z,(1,.8,.52),k,'D',False))
for e_ in(0,14):m=MB();q=A[e_];m.tube([(q[0]-.6,q[1]-1.2,5),(q[0]-.6,q[1]-1.2,68)],.12,6);m.obj(emis('covev',(1,.8,.52),3,'D',False))
p,N=band(A,68.5,.01,.6,roofm);m=MB()
for i in range(len(p)-1):f=lambda k,o,z:tuple(p[k]+N[k]*o+V((0,0,z)));m.quad(f(i,.6,68.5),f(i+1,.6,68.5),f(i+1,.6,69.6),f(i,.6,69.6))
m.obj(roofm);bulbs([(A[0][0],A[0][1],70.5),(A[7][0],A[7][1],70.5),(A[14][0],A[14][1],70.5)],.4,(1,.05,.03),14,'av',False)
for k in(1,4,7,10,13):q=A[k];lamp('AREA',(q[0]-10,q[1]-42,9),(1,.66,.38),27000,'D',12,(q[0],q[1],40))
flood(A,4.8,7,30,(1,.6,.28),6000,4,'D',.8)
# 2. the long dark slab on the left: pale end wall, thin vertical fins, hardly a light on
wall([(-41,92),(-41,190)][::1],15,43,3.4,3.6,grey,.5,.66,'sl',.4,.07,5,(1,.7,.42));m=MB();m.box(-84,92,0,-42.1,190,44);m.box(-84.4,91.4,43,-40.4,190.4,45.4);m.box(-84.2,91.6,14,-40.7,190.2,15)
for k in range(11):m.box(-84+k*4.2,91.5,0,-83.4+k*4.2,92,43)
m.obj(grey);wg=MB()

for k in range(10):
    x_=-83.4+k*4.2
    for lv in range(3):
        z_=17+lv*8.6;wg.poly([(x_+.9,91.9,z_),(x_+2.7,91.9,z_),(x_+2.7,91.9,z_+4.6)]+[(x_+1.8+.9*math.cos(a),91.9,z_+4.6+.9*math.sin(a)) for a in np.linspace(.3,2.84,8)]+[(x_+.9,91.9,z_+4.6)])
wg.obj(glass);lamp('SPOT',(-60,66,2),(.85,.7,.8),30000,'D',1,(-58,92,24),1.2,.9);lamp('SPOT',(-46,70,2),(1,.7,.45),14000,'D',1,(-46,92,14),1.0,.9)
for y in range(98,188,14):lamp('SPOT',(-34,y,9),(1,.7,.45),5200,'D',.5,(-41.4,y,32),.8,.9)
# 3. towers of stacked balconies, going into the haze
def balcony(x0,x1,y0,h,name,g,strip,seed,curve=0):
    r=random.Random(seed);c=MB();c.box(x0+1.5,y0+2,0,x1-1.5,y0+30,h);c.obj(glass);s=MB();n=int(h/3.1);nx=10
    for i in range(n):
        for k in range(nx):
            a,b=x0+(x1-x0)*k/nx,x0+(x1-x0)*(k+1)/nx;f=lambda x:y0+curve*(2*(x-x0)/(x1-x0)-1)**2;z=i*3.1;s.poly([(a,f(a),z),(b,f(b),z),(b,f(b),z+1.05),(a,f(a),z+1.05)]);s.poly([(a,f(a),z+1.05),(b,f(b),z+1.05),(b,y0+4+curve,z+1.05),(a,y0+4+curve,z+1.05)])
    s.obj(pbr('bal_'+name,(.17,.165,.175),.8,tex=1,scale=.12,dark=.5));w=MB()
    for i in range(int(n*.45)):
        a=r.uniform(x0+3,x1-6);z=r.randrange(n)*3.1+1.1;w.quad((a,y0+1.9,z),(a+2.4,y0+1.9,z),(a+2.4,y0+1.9,z+1.8),(a,y0+1.9,z+1.8))
    w.obj(emis('bw_'+name,(1,.68,.4),.5,'D',False))
    if strip:m=MB();m.box(x1-.5,y0+curve-.6,8,x1+.2,y0+curve-.1,h+3);m.obj(emis('st_'+name,strip,5,g,False))
    lamp('AREA',((x0+x1)/2,y0-60,2),(.9,.75,.7),60000,'D',40,((x0+x1)/2,y0,h*.55))
balcony(-52,-22,420,118,'t1','A',(.45,.75,1),3,6);balcony(-8,22,560,104,'t2','B',None,4,-5);balcony(-20,-2,760,170,'t4','D',(1,.8,.55),8,4)
bulbs([(-52+i*5,419,122+(i%2)*1.6) for i in range(7)],.6,(.6,.82,1),16,'rl',False)
# 4. street level: two storeys of arches with a lit arcade behind
def arcade(s,x,y0,n,seed,tone=(1,.56,.24),bay=5.0,h1=4.6,h2=4.2):
    r=random.Random(seed);W=MB();Y=lambda k:y0+k*bay;F=lambda q,y,z:(x-s*q,y,z);B=lambda q0,q1,ya,yb,za,zb:W.box(min(x-s*q0,x-s*q1),ya,za,max(x-s*q0,x-s*q1),yb,zb)
    for lv,(z0,H,rr) in enumerate(((.15,h1,1.75),(h1+1.1,h2,1.35))):
        zs=z0+H-rr-.45
        for k in range(n):
            yc=Y(k)+bay/2;B(-.7,0,Y(k),yc-rr,z0,z0+H);B(-.7,0,yc+rr,Y(k+1),z0,z0+H);q=[(yc+rr*math.cos(a),zs+rr*math.sin(a)) for a in np.linspace(0,math.pi,13)]
            for (ya,za),(yb,zb) in zip(q,q[1:]):W.quad(F(0,ya,za),F(0,yb,zb),F(0,yb,z0+H),F(0,ya,z0+H));W.quad(F(0,ya,za),F(-.7,ya,za),F(-.7,yb,zb),F(0,yb,zb));W.quad(F(.14,ya,za),F(.14,yb,zb),F(.14,yb+(yb-yc)*.1,zb+(zb-zs)*.12+.02),F(.14,ya+(ya-yc)*.1,za+(za-zs)*.12+.02))
            B(0,.22,Y(k)-.28,Y(k)+.28,z0,z0+H);B(0,.32,Y(k)-.36,Y(k)+.36,z0+H-.35,z0+H);B(0,.32,Y(k)-.36,Y(k)+.36,z0,z0+.4)
            if lv:
                for j in range(12):B(-.1,.05,yc-rr+j*rr/6,yc-rr+j*rr/6+.1,z0,z0+.9)
                B(-.15,.12,yc-rr,yc+rr,z0+.9,z0+1.0)
        B(-.7,.5,Y(0)-.3,Y(n)+.3,z0+H,z0+H+.32);B(-.7,.75,Y(0)-.4,Y(n)+.4,z0+H+.32,z0+H+.55)
    zt=h1+h2+1.65
    for j in range(int(n*bay/.42)):B(-.15,.12,Y(0)+j*.42,Y(0)+j*.42+.16,zt,zt+.85)
    B(-.25,.25,Y(0),Y(n),zt+.85,zt+1.05)
    for k in range(n+1):B(-.35,.35,Y(k)-.35,Y(k)+.35,zt,zt+1.4)
    W.obj(stone,'arc');b=MB();b.box(min(x+s*4.5,x+s*18),Y(0),0,max(x+s*4.5,x+s*18),Y(n),zt);b.box(min(x,x+s*5),Y(0),h1+.2,max(x,x+s*5),Y(n),h1+.7);b.obj(cream)
    for k in range(n):
        yc=Y(k)+bay/2;g='DAB'[k%3];lamp('POINT',(x+s*2.2,yc,3.7),tone,95,g,.2);lamp('POINT',(x+s*2.4,yc,h1+3.6),tone,38 if r.random()<.75 else 4,g,.2);bulbs([(x+s*2.2,yc,3.9)],.13,(1,.7,.36),22,'lan',False)
        d=MB();d.box(min(x+s*4.4,x+s*4.5),yc-1.1,.15,max(x+s*4.4,x+s*4.5),yc+1.1,2.9);d.obj(glass)
        lamp('SPOT',(x-s*1.1,Y(k),.4),(1,.66,.34),130,'D',.1,(x,Y(k),7),.9,.8)
arcade(-1,-29,22,9,1);arcade(1,30,60,9,2,(1,.5,.2));arcade(-1,-33,96,12,3,(1,.62,.32));arcade(1,30,112,14,4,(1,.58,.3))
# 5. stone sign tower with a screen, left
mw=Matrix.Translation((-25.5,72,0))@Matrix.Rotation(.12,4,'Z')@Matrix.Scale(1.15,4);b=MB();b.box(-3.6,0,0,3.6,2.6,17.5);b.box(-4.4,-.6,0,4.4,3.2,2.2);b.box(-4.1,-.4,2.2,4.1,3,2.7);b.box(-4,-.35,14.9,4,2.95,15.3);b.box(-4.3,-.6,17.4,4.3,3.2,18.1);b.box(-3.9,-.3,18.1,3.9,2.9,18.4)
for sx in(-1,1):b.box(sx*3.1-.45,-.25,2.7,sx*3.1+.45,0,14.9);b.tube([(sx*3.4,1.3,18.4),(sx*3.4,1.3,19),(sx*3.4,1.3,19.6),(sx*3.4,1.3,20.4)],[.5,.28,.5,.05],10)
for k in range(11):a=k/10*3.1416;b.box(-2.5*math.cos(a)-.35,.5,18.4,-2.5*math.cos(a)+.35,2.1,18.45+1.9*math.sin(a))
b.obj(stone,'pyl',False,mw);D=lambda x,y,z:tuple(mw@V((x,y,z)))
def screen(name,c0,c1,k,g):
    m,n=nt(name);N_=n.nodes.new;L_=n.links.new;ge=N_('ShaderNodeNewGeometry');sp=N_('ShaderNodeSeparateXYZ');L_(ge.outputs['Position'],sp.inputs[0]);mr=N_('ShaderNodeMapRange');mr.inputs[1].default_value=3.4;mr.inputs[2].default_value=14.5;L_(sp.outputs[2],mr.inputs[0]);t=N_('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.55;t.inputs['Detail'].default_value=6;L_(ge.outputs['Position'],t.inputs['Vector']);mx=N_('ShaderNodeMath');mx.operation='ADD';L_(mr.outputs[0],mx.inputs[0]);ms=N_('ShaderNodeMath');ms.operation='MULTIPLY_ADD';ms.inputs[1].default_value=1.4;ms.inputs[2].default_value=-.7;L_(t.outputs[0],ms.inputs[0]);L_(ms.outputs[0],mx.inputs[1]);r=N_('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*c0,1);r.color_ramp.elements[1].color=(*c1,1);L_(mx.outputs[0],r.inputs[0]);e=N_('ShaderNodeEmission');L_(r.outputs[0],e.inputs[0]);o=N_('ShaderNodeOutputMaterial');L_(e.outputs[0],o.inputs[0]);EM.append((e,k,g));return m
f=MB();f.box(-2.65,-.3,3.1,2.65,.05,14.6);f.obj(blk,'fr',False,mw);s=MB();s.quad((-2.4,-.34,3.4),(2.4,-.34,3.4),(2.4,-.34,14.3),(-2.4,-.34,14.3));s.obj(screen('scA',(.5,.03,.06),(.02,.01,.05),1.1,'D'),'s',False,mw)
fm=lambda x,y,z:frame(D(x,y,z),(math.cos(.12),math.sin(.12),0))
text('Tonight',fm(0,-.4,12.4),2.5,emis('tn',(1,.8,.5),5,'A',False),'P',.02)
def star(cx,cz,r_,k=.42):return [(cx+(r_ if i%2==0 else r_*k)*math.sin(i*.6283),cz+(r_ if i%2==0 else r_*k)*math.cos(i*.6283)) for i in range(10)]
for cx,cz,r_,g in((0,8.4,1.75,'B'),(-1.35,5.5,.6,'A'),(1.35,5.5,.6,'A'),(0,4.7,.45,'B')):m=MB();m.poly([(a_,-.4,b_) for a_,b_ in star(cx,cz,r_)]);m.obj(emis('star'+g,(1,.66,.22),4,g,False),'st',False,mw)
bulbs([D(*q) for q in along([(-3.95,-.42,15.1),(3.95,-.42,15.1)],.32)]+[D(*q) for q in along([(-2.6,-.42,3.15),(-2.6,-.42,14.55),(2.6,-.42,14.55),(2.6,-.42,3.15),(-2.6,-.42,3.15)],.36)],.06,(1,.76,.42),24,'pb')
lamp('SPOT',D(-2.4,-5,.4),(1,.72,.44),3600,'D',.2,D(-3,0,12),1);lamp('SPOT',D(2.8,-5,.4),(1,.7,.4),3600,'D',.2,D(3,0,14),1);lamp('AREA',D(0,-2,8),(1,.16,.12),300,'D',4,D(9,-14,0))
# 6. an old red marquee with a scrolled, bulbed crown, right
mw=Matrix.Translation((40,106,5.5))@Matrix.Rotation(-.3,4,'Z')@Matrix.Scale(1.25,4);D=lambda x,y,z:tuple(mw@V((x,y,z)));top=lambda x:11.6+2.1*max(0,math.cos(x/5.2*1.5708))**.8;X=np.linspace(-5.2,5.2,27);m=MB()
for a,b_ in zip(X,X[1:]):
    m.quad((a,0,5.4),(b_,0,5.4),(b_,0,top(b_)),(a,0,top(a)));m.quad((a,0,top(a)),(b_,0,top(b_)),(b_,2,top(b_)),(a,2,top(a)));m.quad((a,0,5.4),(a,2,5.4),(b_,2,5.4),(b_,0,5.4))
m.box(-3.4,.5,0,-2.6,1.4,5.4);m.box(2.6,.5,0,3.4,1.4,5.4);m.obj(pbr('mred',(.16,.008,.006),.4,tex=1,scale=1.5,dark=.4),'mq',False,mw);m=MB()
for z in np.arange(5.75,13.6,.36):
    xs=[x for x in X if top(x)>z+.25]
    if len(xs)>1:m.tube([(xs[0]+.1,-.06,z),(xs[-1]-.1,-.06,z)],.025,6)
m.obj(emis('mrt',(1,.03,.015),2.6,'D',False),'mt',False,mw)
ed=[(-5.2,-.12,5.4)]+[(x,-.12,top(x)) for x in X]+[(5.2,-.12,5.4),(-5.2,-.12,5.4)];bulbs([D(*q) for q in along(ed,.3)],.065,(1,.74,.36),26,'mb')
sc_=[]
for k in range(-3,4):
    c=k*1.45;z0=top(c)+.75
    for t in np.linspace(0,1,17):a_=t*7.4*(1 if k%2 else -1);rr=.68*(1-t*.72);sc_.append(D(c+rr*math.cos(a_),.3,z0+rr*math.sin(a_)))
bulbs(sc_,.055,(1,.7,.3),26,'scr',run=4)
fm=lambda x,y,z:frame(D(x,y,z),(math.cos(-.3),math.sin(-.3),0))
t=text('Casino',fm(0,-.2,9.6),5.4,pbr('ltr2',(.3,.2,.1),.5),'P',.04);bulbs(fill_bulbs(t,.24,.09),.07,(1,.72,.34),26,'csb',run=5);text('Casino',fm(0,-.26,9.6),5.4,emis('cse',(1,.5,.2),6,'D',False),'P',outline=.02)
text('Slots  Shows  Bar',fm(0,-.2,6.75),1.65,emis('sm',(1,.75,.5),4,'B',False),'P',.02);lamp('AREA',D(0,-2,9),(1,.2,.08),420,'D',5,D(-10,-16,0))
# 7. palms with lights at their feet, street lamps, signals
for i,(x,y,h,e) in enumerate(((.5,15.5,8.2,2600),(-.6,20,9.6,2200),(.7,24.5,7.6,2200),(-.3,31,9.4,1800),(.5,38,8.4,1500),(-.5,45,9.8,1500),(.4,54,8.8,1300),(-.4,63,9.6,1300),(.4,74,9,900),(-.3,86,9.6,900),(.3,100,9,0),(0,116,9.6,0),(.3,134,9,0),(0,154,9.4,0))):fat_palm(x,y,h,i+3,lit=e)
for i in range(7):
    for s in(-1,1):fat_palm(s*21.5,(34 if s<0 else 48)+i*17+R.uniform(-3,3),R.uniform(7.5,10),60+i*2+(s>0),lit=1100 if i<4 else 0)
for i in range(11):
    y=9+i*6.5;m=MB();m.tube([(-19.2,y,0),(-19.2,y,2.5)],.05,6);m.tube([(-19.2,y,2.85),(-19.2,y,3.12)],[.34,.02],10);m.obj(blk);bulbs([(-19.2,y,2.7)],.13,(1,.72,.4),9,'ln',False)
    if i<8:lamp('POINT',(-19.2,y,2.5),(1,.62,.32),60,'D',.12)
def far_sign(x,y,w,z0,z1,c0,c1,g,sd):
    r=random.Random(sd);m=MB();m.box(x-w/2,y,z0,x+w/2,y+1,z1);m.box(x-.6,y+.2,0,x+.6,y+.9,z0);m.obj(blk);m=MB();m.quad((x-w/2+.2,y-.05,z0+.2),(x+w/2-.2,y-.05,z0+.2),(x+w/2-.2,y-.05,z1-.2),(x-w/2+.2,y-.05,z1-.2));m.obj(emis('fs%s'%(c0,)+g,c0,1.6,g,False));m=MB();z=z0+.8
    while z<z1-1.4:
        h=r.uniform(.5,1.5);q=x-w/2+.6
        while q<x+w/2-1.2:l=r.uniform(.5,2);m.box(q,y-.15,z,min(q+l,x+w/2-.5),y-.06,z+h);q+=l+r.uniform(.2,.5)
        z+=h+r.uniform(.4,.9)
    m.obj(emis('ft%s'%(c1,)+g,c1,5,g,False));bulbs(along([(x-w/2,y-.1,z0),(x+w/2,y-.1,z0),(x+w/2,y-.1,z1),(x-w/2,y-.1,z1),(x-w/2,y-.1,z0)],.9),.14,(1,.74,.4),16,'fsb')
PK,TL,AM,GN,WH,VI=(.6,.03,.2),(.02,.35,.4),(.6,.2,.02),(.05,.4,.06),(.8,.75,.65),(.22,.04,.55)
for i,q in enumerate(((-24,140,8,8,18,PK,WH,'A'),(-23,176,7,6,20,VI,WH,'B'),(-25,215,10,8,17,AM,(1,.8,.4),'D'),(-22,262,9,6,22,TL,WH,'A'),(-25,320,12,8,20,PK,(1,.7,.4),'B'),(23,178,9,8,16,GN,(1,.85,.4),'B'),(22,226,8,6,19,WH,(1,.3,.1),'D'),(25,280,12,9,20,TL,(1,.8,.5),'A'),(22,350,12,8,24,AM,WH,'B'),(-22,400,14,8,26,GN,WH,'D'),(24,440,14,8,26,VI,WH,'A'),(8,520,16,10,30,WH,(1,.2,.3),'D'))):far_sign(*q,sd=i)
for i in range(12):
    for s in(-1,1):
        y=30+i*28;m=MB();m.tube([(s*18.7,y,0),(s*18.7,y,7.6)],[.12,.07],8);m.tube([(s*18.7-.7,y,7.4),(s*18.7+.7,y,7.4)],.04,6);m.obj(blk);bulbs([(s*18.7+o,y,7.75) for o in(-.7,.7)],.17,(1,.74,.44),16,'sod',False)
        if i<6:lamp('POINT',(s*18.7,y,7.2),(1,.66,.36),420,'D',.3)
signal(2.2,92,15,6.6,heads=(.2,.6,1));signal(-2.2,98,-15,6.6,heads=(.2,.6,1),col=(.05,1,.5))
for y,sx in((19,1),(50,1),(84,1),(120,1)):
    m=MB();m.tube([(1.5,y,0),(1.5,y,9.6)],[.13,.08],8);m.tube([(1.5,y,9.4),(-.4,y,9.9),(-2.6,y,9.95)],.05,6);m.tube([(1.5,y,9.4),(3.4,y,9.9),(5.6,y,9.95)],.05,6);m.obj(blk);bulbs([(-2.7,y,9.85),(5.7,y,9.85)],.17,(1,.58,.22),20,'na',False)
    for x in(-3.4,6.4):lamp('SPOT',(x,y,9.7),(1,.5,.18),8500,'D',.3,(x*1.9,y+2,0),2.3)
# 8. traffic
C=[(.02,.022,.026),(.09,.09,.095),(.05,.012,.012),(.015,.025,.04),(.13,.125,.12)]
for x,y0 in((3.9,19),(7.6,29),(11.6,16),(15.4,37)):
    y=y0
    for k in range(5):car(x+R.uniform(-.2,.2),y,R.uniform(-.02,.02),C[R.randrange(5)],R.choice(['sedan','suv']),on=y<75,k=1.0);y+=R.uniform(9,19)
sm=[]
for x,y0 in((-3.9,24),(-7.6,14),(-11.6,31),(-15.4,20)):
    y=y0
    for k in range(4):car(x+R.uniform(-.2,.2),y,3.1416+R.uniform(-.02,.02),C[R.randrange(5)],R.choice(['sedan','suv']),on=y<70,k=.45);sm.append((x,y));y+=R.uniform(11,22)
m=MB();m2=MB()
for x,y in sm:
    if x<-12:continue
    for o in(-.6,.6):m.tube([(x+o,y-2.4,.66),(x+o,y-4.6,.62)],[.055,.012],6);m2.tube([(x+o*1.03,y+2.3,.9),(x+o*1.03,y+5,.9)],[.05,.01],6)
bulbs([(3.9+3.9*R.randrange(4)+o,y,.8) for o,y in[(q,yy) for yy in[R.uniform(115,480) for _ in range(80)] for q in(-.6,.6)]],.1,(1,.03,.015),26,'t2',False);bulbs([(-(3.9+3.9*R.randrange(4))+o,y,.7) for o,y in[(q,yy) for yy in[R.uniform(115,480) for _ in range(80)] for q in(-.6,.6)]],.1,(1,.84,.62),30,'h2',False)
bulbs([(s*R.uniform(20,60),R.uniform(170,520),R.uniform(2,16)) for s in(-1,1) for _ in range(130)],.2,(1,.62,.32),14,'far')
person_line([dict(x=s*R.uniform(20,25),y=R.uniform(11,75),z=.17,h=R.uniform(1.62,1.86),rot=R.choice([0,3.1])+R.uniform(-.3,.3),walk=.2) for s in(-1,1) for _ in range(20)])
world((.0016,.0018,.003),(.022,.015,.016),1)
cam((-6.2,-3,8.6),(.6,60,3.2),25)
render('boulevard',int(sys.argv[1]),int(sys.argv[2]))
