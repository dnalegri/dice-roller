from props import *
R=random.Random(7);blk=pbr('blk',(.012,.012,.014),.25,spec=.7);chrome=pbr('chrome',(.55,.5,.42),.18,1);wood=pbr('wood',(.06,.022,.014),.3,tex=1,scale=2,dark=.4);seat=pbr('seat',(.1,.012,.012),.45);gold=pbr('gold',(.5,.3,.08),.28,.9)
def carpet():
    m,n=nt('carpet');N=n.nodes.new;L=n.links.new;g=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.62,.62,1);L(g.outputs['Position'],mp.inputs[0]);d=N('ShaderNodeTexNoise');d.inputs['Scale'].default_value=1.2
    v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Randomness'].default_value=.25;v.inputs['Scale'].default_value=1.5;L(mp.outputs[0],v.inputs['Vector']);w=N('ShaderNodeTexWave');w.wave_type='RINGS';w.inputs['Scale'].default_value=1.1;w.inputs['Distortion'].default_value=4;L(mp.outputs[0],w.inputs['Vector']);a=N('ShaderNodeValToRGB');a.color_ramp.elements[0].position=.02;a.color_ramp.elements[0].color=(.3,.16,.03,1);a.color_ramp.elements[1].position=.07;a.color_ramp.elements[1].color=(.11,.006,.008,1);L(v.outputs[0],a.inputs[0]);b=N('ShaderNodeValToRGB');b.color_ramp.elements[0].position=.45;b.color_ramp.elements[0].color=(1,1,1,1);b.color_ramp.elements[1].position=.55;b.color_ramp.elements[1].color=(.35,.2,.3,1);L(w.outputs[0],b.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=.8;L(a.outputs[0],x.inputs[6]);L(b.outputs[0],x.inputs[7]);p=N('ShaderNodeBsdfPrincipled');p.inputs['Roughness'].default_value=.62;L(x.outputs[2],p.inputs['Base Color']);o=N('ShaderNodeOutputMaterial');L(p.outputs[0],o.inputs[0]);return m
m=MB();m.quad((-30,-5,0),(30,-5,0),(30,90,0),(-30,90,0));m.obj(carpet())
CO=[(.9,.07,.03),(.04,.42,.45),(1,.4,.07),(.75,.03,.03),(.5,.03,.16),(.03,.16,.4)]
def glow(name,col,k,g):
    # a lit screen seen through grimy glass: uneven, darker at the edges
    if name in MATS:return MATS[name]
    m,n=nt(name);N=n.nodes.new;L=n.links.new;ge=N('ShaderNodeNewGeometry');t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.6;t.inputs['Detail'].default_value=8;t.inputs['Roughness'].default_value=.75;L(ge.outputs['Position'],t.inputs['Vector']);r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(*[c*.12 for c in col],1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(*col,1);L(t.outputs[0],r.inputs[0]);e=N('ShaderNodeEmission');L(r.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);EM.append((e,k,g));MATS[name]=m;return m
def slot(x,y,s,i):
    """front faces s*x direction toward the aisle"""
    mw=Matrix.Translation((x,y,0))@Matrix.Rotation(1.5708*s,4,'Z');g='AB'[i%2];c=CO[i*5%6];c2=CO[(i*5+2)%6]  # local front is -y -> rotate to aisle
    b=MB();b.box(-.42,0,0,.42,.7,.72);b.box(-.44,-.18,.72,.44,.7,.86);b.box(-.42,.1,.86,.42,.7,2.05);b.box(-.46,.05,2.05,.46,.72,2.75);b.obj(blk,'s',False,mw);t=MB()
    for a in(-.43,.43):t.tube([(a,.08,.86),(a,.06,2.05),(a,.03,2.75)],.018,6)
    t.tube([(-.43,-.19,.84),(.43,-.19,.84)],.018,6);t.tube([(-.46,.03,2.75),(.46,.03,2.75)],.02,6);t.tube([(-.46,.03,2.05),(.46,.03,2.05)],.02,6);t.obj(chrome,'t',True,mw)
    k=MB();k.quad((-.38,.09,.98),(.38,.09,.98),(.38,.09,1.52),(-.38,.09,1.52));k.obj(glow('scb%d'%(i%6)+g,tuple(q*.4+.02 for q in c2),.45,g),'k',False,mw)
    r=MB()
    for a in(-.245,0,.245):r.quad((a-.105,.08,1.05),(a+.105,.08,1.05),(a+.105,.08,1.45),(a-.105,.08,1.45))
    r.obj(glow('reel'+g,(1,.72,.42),.75,g),'r',False,mw);r=MB()
    for a in(-.245,0,.245):
        for z in(1.12,1.25,1.38):r.ball((a,.07,z),.043)
    r.obj(emis('sym%d'%(i%3),[(.7,.02,.02),(.8,.25,.01),(.02,.2,.5)][i%3],.7,'D',False),'r',False,mw)
    k=MB();k.quad((-.38,.08,1.6),(.38,.08,1.6),(.38,.08,2.0),(-.38,.08,2.0));k.obj(glow('pay%d'%(i%6)+g,c2,.42,g),'k',False,mw);k=MB();k.quad((-.42,.035,2.1),(.42,.035,2.1),(.42,.035,2.7),(-.42,.035,2.7));k.obj(glow('top%d'%(i%6)+g,c,.85,g),'k',False,mw)
    k=MB()
    for z in(2.22,2.4,2.58):k.box(-.3+.1*(z>2.5),.02,z-.04,.3-.1*(z>2.5),.034,z+.04)
    k.obj(emis('tx'+g,(1,.72,.36),2.6,g,False),'k',False,mw);k=MB()
    for a in np.arange(-.3,.31,.12):k.ball((a,-.08,.875),.028)
    k.obj(emis('bt%d'%(i%2),[(1,.2,.05),(1,.8,.4)][i%2],5,'D',False),'k',False,mw);c_=MB();c_.tube([(0,.38,2.75),(0,.38,2.98)],.06,10);c_.obj(emis('can%d'%(i%2)+g,[(1,.1,.05),(1,.6,.25)][i%2],5,g,False),'k',False,mw)
    st=MB();st.tube([(0,-.72,0),(0,-.72,.03)],.24,14);st.tube([(0,-.72,.03),(0,-.72,.6)],.035,8);st.obj(chrome,'st',True,mw);st=MB();st.tube([(0,-.72,.6),(0,-.72,.72)],.21,14);st.box(-.2,-.96,.78,.2,-.9,1.12);st.obj(seat,'st',False,mw);lamp('AREA',tuple(mw@V((0,-.15,1.7))),tuple(.55*a+.25*b_+.12 for a,b_ in zip(c,(1,.6,.3))),9,g,.7,tuple(mw@V((0,-2,.6))),sy=1.5)
i=0
for y in range(26):
    for s,x in((1,-2.55),(-1,2.55)):slot(x,1.3+y*.98,s,i+(y//2)*3+(s>0)*2);i+=1
for x in(-6.5,6.5):
    for y in range(0,26,2):slot(x,2+y*.98,1 if x<0 else -1,i);i+=1
# coffered ceiling with bulbs
Z=4.6;m=MB();m.quad((-30,-5,Z+.35),(-30,90,Z+.35),(30,90,Z+.35),(30,-5,Z+.35));m.obj(pbr('cl',(.07,.035,.022),.4,tex=1,scale=1,dark=.5));m=MB()
for k in range(24):m.box(-12,k*2.2-.1,Z,12,k*2.2+.1,Z+.35)
for x in(-7.2,-4.8,-2.4,2.4,4.8,7.2):m.box(x-.1,-4,Z,x+.1,60,Z+.35)
m.obj(gold);bulbs([(x,k*2.2,Z-.03) for k in range(24) for x in np.arange(-7,7.01,.4) if abs(x)>1.1],.035,(1,.7,.34),26,'cb');bulbs([(x,y,Z-.03) for x in(-2.4,2.4) for y in np.arange(0,52,.4)],.035,(1,.7,.34),26,'cc')
for yc,rr in((6.4,1),(13,1),(19.6,1),(26.2,1)):
    m=MB();ps=[]
    for r_,z in((1.25,Z-.25),(.95,Z-.5),(.62,Z-.78),(.28,Z-1.0)):
        n=int(r_*30);m.tube([(r_*math.cos(6.2832*k/24),yc+r_*math.sin(6.2832*k/24),z+.05) for k in range(24)],.02,6,True);ps+=[(r_*math.cos(6.2832*k/n),yc+r_*math.sin(6.2832*k/n),z) for k in range(n)]
    m.obj(gold,'ch',True);bulbs(ps,.03,(1,.78,.46),24,'chb');lamp('POINT',(0,yc,Z-1.3),(1,.7,.4),110,'D',.5)
person_line([dict(x=-.35,y=17,h=1.84,rot=.05,coat=False,sd=4),dict(x=.55,y=22,h=1.7,rot=3,walk=.2),dict(x=-.9,y=25,h=1.75,rot=1),dict(x=1.45,y=9.3,h=1.72,rot=-1.4,coat=False),dict(x=-1.5,y=13.5,h=1.7,rot=1.5,coat=False)])
m=MB();m.box(-12,34,0,12,35,4.6);m.obj(wood);m=MB();m.box(-1.6,33.9,0,1.6,33.98,3);m.obj(emis('end',(1,.5,.2),.35))
world((.001,.001,.001),(.001,.001,.001),1)
cam((.25,-.6,1.7),(-.1,20,.9),23)
render('floor',int(sys.argv[1]),int(sys.argv[2]))
