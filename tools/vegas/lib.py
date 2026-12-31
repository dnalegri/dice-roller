import bpy,math,random,os,sys,numpy as np
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
H='/PATH/TO/tools/vegas/'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;EM=[];LA=[];MATS={}
def nt(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;n.nodes.clear();return m,n
def emis(name,col,k,g='D',sample=True):
    if name in MATS: return MATS[name]
    m,n=nt(name);e=n.nodes.new('ShaderNodeEmission');o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(e.outputs[0],o.inputs[0]);e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=k
    m.cycles.emission_sampling='AUTO' if sample else 'NONE';EM.append((e,k,g));MATS[name]=m;return m
def pbr(name,col,rough=.6,metal=0,tex=None,scale=1,dark=.35,bump=.2,brick=None,wet=None,spec=.5,stain=1,mortar=.02):
    """tex: grime noise. brick=(w,h). wet=(lo,hi) puddles in the roughness"""
    if name in MATS: return MATS[name]
    m,n=nt(name);N=n.nodes.new;L=n.links.new;b=N('ShaderNodeBsdfPrincipled');o=N('ShaderNodeOutputMaterial');L(b.outputs[0],o.inputs[0]);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec;MATS[name]=m
    if tex is None: return m
    uv=N('ShaderNodeTexCoord');geo=N('ShaderNodeNewGeometry')
    def noise(sz,det=8,st=(1,1,1),src=None):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L(src or geo.outputs['Position'],mp.inputs[0]);t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sz;t.inputs['Detail'].default_value=det;t.inputs['Roughness'].default_value=.68;L(mp.outputs[0],t.inputs['Vector']);return t.outputs[0]
    def ramp(x,a,b_,lo=0,hi=1):
        r=N('ShaderNodeMapRange');r.inputs[1].default_value=a;r.inputs[2].default_value=b_;r.inputs[3].default_value=lo;r.inputs[4].default_value=hi;L(x,r.inputs[0]);return r.outputs[0]
    def mul(a,b_):
        r=N('ShaderNodeMath');r.operation='MULTIPLY';L(a,r.inputs[0]);L(b_,r.inputs[1]);return r.outputs[0]
    big=ramp(noise(.35*scale),.32,.68,1-stain*.6,1);fine=ramp(noise(5*scale,10),.3,.7,dark,1);drip=ramp(noise(1.2*scale,6,(1,1,.09)),.36,.62,1-stain*.65,1);f=mul(mul(big,fine),drip);h=fine
    cl=N('ShaderNodeMix');cl.data_type='RGBA';cl.inputs[6].default_value=(*[c*.12 for c in col],1);cl.inputs[7].default_value=(*col,1);c0=cl.outputs[2]
    if brick:
        t=N('ShaderNodeTexBrick');L(uv.outputs['UV'],t.inputs[0]);t.inputs['Scale'].default_value=1;t.inputs['Brick Width'].default_value=brick[0];t.inputs['Row Height'].default_value=brick[1];t.inputs['Mortar Size'].default_value=mortar;t.inputs['Mortar Smooth'].default_value=.3;t.inputs['Color1'].default_value=(1,1,1,1);t.inputs['Color2'].default_value=(.62,.62,.62,1);t.inputs['Mortar'].default_value=(.13,.13,.13,1);g=N('ShaderNodeRGBToBW');L(t.outputs[0],g.inputs[0]);f=mul(f,g.outputs[0]);h=f
    L(f,cl.inputs[0]);L(c0,b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.03;L(h,bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if wet:
        p=noise(.55*scale,5);w=ramp(p,.4,.6,wet[0],wet[1]);fr=ramp(noise(14*scale,6),.2,.8,.75,1.25);L(mul(w,fr),b.inputs['Roughness']);s=ramp(p,.42,.58,.03,bump);L(s,bp.inputs['Strength'])
    else: L(ramp(fine,dark,1,min(1,rough*1.35),rough*.8),b.inputs['Roughness'])
    return m
class MB:
    def __init__(s): s.v=[];s.f=[]
    def quad(s,a,b,c,d): i=len(s.v);s.v+=[tuple(a),tuple(b),tuple(c),tuple(d)];s.f.append((i,i+1,i+2,i+3))
    def poly(s,p): i=len(s.v);s.v+=[tuple(q) for q in p];s.f.append(tuple(range(i,i+len(p))))
    def box(s,x0,y0,z0,x1,y1,z1):
        i=len(s.v);s.v+=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)];s.f+=[tuple(i+k for k in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    def ball(s,c,r):
        i=len(s.v);s.v+=[(c[0]+r*a[0],c[1]+r*a[1],c[2]+r*a[2]) for a in ICO[0]];s.f+=[tuple(i+k for k in f) for f in ICO[1]]
    def tube(s,p,r,n=8,closed=False):
        p=[V(q) for q in p];rg=[];m=len(p)
        for k,q in enumerate(p):
            a=p[(k-1)%m] if closed or k else q;b=p[(k+1)%m] if closed or k<m-1 else q;t=(b-a).normalized();u=t.cross(V((0,0,1)) if abs(t.z)<.9 else V((1,0,0))).normalized();w=t.cross(u);rr=r[k] if isinstance(r,(list,tuple)) else r;i=len(s.v);s.v+=[tuple(q+u*math.cos(6.2832*j/n)*rr+w*math.sin(6.2832*j/n)*rr) for j in range(n)];rg.append(i)
        for k in range(m if closed else m-1):
            a,b=rg[k],rg[(k+1)%m]
            for j in range(n): s.f.append((a+j,a+(j+1)%n,b+(j+1)%n,b+j))
        if not closed: s.f+=[tuple(range(rg[0]+n-1,rg[0]-1,-1)),tuple(range(rg[-1],rg[-1]+n))]
    def obj(s,mat,name='m',smooth=False,mw=None,shadow=True):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);me.update();uv=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            n=p.normal;ax=max(range(3),key=lambda k:abs(n[k]))
            for l in p.loop_indices:
                c=me.vertices[me.loops[l].vertex_index].co;uv.data[l].uv=(c.y,c.z) if ax==0 else (c.x,c.z) if ax==1 else (c.x,c.y)
            p.use_smooth=smooth
        o=bpy.data.objects.new(name,me);me.materials.append(mat);sc.collection.objects.link(o)
        if mw is not None:o.matrix_world=mw
        return o
def _ico():
    t=(1+5**.5)/2;v=[V(q).normalized() for q in((-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1))];return [tuple(q) for q in v],[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
ICO=_ico()
def bulbs(pts,r,col,k,name,split=True,run=3):
    """bulbs traded between light groups A and B, in runs, so they chase"""
    for gi,g in enumerate('AB' if split else 'D'):
        m=MB()
        for i,p in enumerate(pts):
            if not split or (i//run%2)==gi: m.ball(p,r)
        if m.v: m.obj(emis(f'{name}_{g}',col,k,g,False),name)
def along(p,step):
    o=[];p=[V(q) for q in p];d=0
    for a,b in zip(p,p[1:]):
        L=(b-a).length
        while d<=L: o.append(tuple(a+(b-a)*(d/L)));d+=step
        d-=L
    return o
def lamp(kind,loc,col,e,g='D',size=.3,to=None,angle=1.2,blend=.6,sy=None):
    l=bpy.data.lights.new('l',kind);l.color=col;l.energy=e
    if kind=='AREA': l.size=size;l.shape='RECTANGLE' if sy else 'SQUARE';l.size_y=sy or size
    elif kind=='SPOT': l.spot_size=angle;l.spot_blend=blend;l.shadow_soft_size=size
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l);o.location=loc
    if to: o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
    sc.collection.objects.link(o);o.visible_camera=False;LA.append((l,e,g));return o
_f={}
def text(s,mw,size,mat=None,font='B',depth=.05,outline=0,align='CENTER',sp=1):
    """returns the text object; outline>0 makes a neon tube instead of a solid"""
    if font not in _f:_f[font]=bpy.data.fonts.load(H+f'fonts/{font}.ttf')
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=_f[font];c.size=size;c.align_x=align;c.align_y='CENTER';c.space_character=sp;c.resolution_u=4
    if outline: c.fill_mode='NONE';c.bevel_depth=outline;c.bevel_resolution=1
    else: c.extrude=depth
    o=bpy.data.objects.new('t',c);o.matrix_world=mw
    if mat:c.materials.append(mat)
    sc.collection.objects.link(o);return o
def fill_bulbs(o,step,lift):
    """grid of bulb positions inside a flat text object"""
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();vs=[v.co.copy() for v in me.vertices];t=BVHTree.FromPolygons(vs,[tuple(p.vertices) for p in me.polygons]);xs=[v.x for v in vs];ys=[v.y for v in vs];out=[];y=min(ys)+step*.3;r=0
    while y<max(ys):
        x=min(xs)+(step/2 if r%2 else 0)
        while x<max(xs):
            if t.ray_cast(V((x,y,9)),V((0,0,-1)))[0] is not None: out.append(tuple(o.matrix_world@V((x,y,lift))))
            x+=step
        y+=step*.87;r+=1
    e.to_mesh_clear();return out
def frame(o,x,up=(0,0,1)):
    """matrix: local x along x, local y along up, facing x cross up"""
    x=V(x).normalized();u=V(up).normalized();z=x.cross(u).normalized();u=z.cross(x);m=Matrix((x,u,z)).transposed().to_4x4();m.translation=V(o);return m
def person(x,y,z,h=1.75,rot=0,coat=True,walk=.0,mat=None,hat=False,umb=False,seed=0,arm=0):
    r=random.Random(seed);m=MB();s=h/1.75
    def ring(z_,a,b,ox=0,oy=0,n=12): return [(ox+a*math.cos(6.2832*k/n),oy+b*math.sin(6.2832*k/n),z_) for k in range(n)]
    def loft(R):
        n=len(R[0]);i0=len(m.v)
        for q in R:m.v.extend(q)
        for k in range(len(R)-1):
            for j in range(n):m.f.append((i0+k*n+j,i0+k*n+(j+1)%n,i0+(k+1)*n+(j+1)%n,i0+(k+1)*n+j))
        m.f+=[tuple(range(i0+n-1,i0-1,-1)),tuple(range(i0+n*(len(R)-1),i0+n*len(R)))]
    lo=.5 if coat else .82
    loft([ring(lo,.2 if coat else .165,.15 if coat else .12),ring(.8,.185 if coat else .175,.14),ring(1.0,.172,.125),ring(1.2,.182,.125),ring(1.36,.195,.115),ring(1.44,.17,.095),ring(1.49,.075,.07),ring(1.55,.055,.06)])
    loft([ring(1.52,.05,.06,0,.005),ring(1.57,.072,.088,0,.015),ring(1.64,.08,.1,0,.01),ring(1.71,.074,.09,0,0),ring(1.755,.04,.05,0,-.005)])
    for e in(-1,1):
        w=e*walk;m.tube([(e*.09,0,.9),(e*.1,w*.5-.02,.48),(e*.1,w-(.12 if w<0 else 0),.07)],[.1,.085,.07],8);loft([ring(0,.045,.12,e*.1,w+.05-(.12 if w<0 else 0)),ring(.05,.045,.11,e*.1,w+.04-(.12 if w<0 else 0)),ring(.1,.035,.05,e*.1,w-(.12 if w<0 else 0))])
        a=e*(walk*-.5+r.uniform(-.05,.05));up=umb and e==1
        if up:m.tube([(.19,0,1.38),(.235,.08,1.14),(.2,.27,1.24)],[.062,.05,.035],8)
        else:m.tube([(e*.185,0,1.38),(e*.222,a*.4-.03,1.1),(e*.205,a+.05,.84)],[.062,.05,.035],8)
    if hat:loft([ring(1.69,.15,.17),ring(1.705,.15,.17)]);loft([ring(1.7,.085,.1),ring(1.8,.075,.09),ring(1.815,.05,.06)])
    mt=mat or pbr('cloth',(.012,.012,.014),.55,spec=.6)
    mw=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(s,4);o=m.obj(mt,'person',True,mw)
    md=o.modifiers.new('r','REMESH');md.mode='VOXEL';md.voxel_size=.022;md.use_smooth_shade=True;md=o.modifiers.new('s','SMOOTH');md.iterations=3
    if umb:
        u=MB();N=8
        for k in range(N):
            a0,a1=6.2832*k/N,6.2832*(k+1)/N
            for j in range(4):
                def p(a,t): R=.58*t;return (.2+R*math.cos(a),.27+R*math.sin(a),2.02-.26*t*t)
                u.quad(p(a0,j/4),p(a0,(j+1)/4),p(a1,(j+1)/4),p(a1,j/4))
        u.tube([(.2,.27,1.2),(.2,.27,2.08)],.008,6);u.obj(pbr('umb',(.01,.01,.012),.25,spec=.8),'umb',True,mw)
    return o
def car(x,y,rot=0,col=(.02,.022,.026),kind='sedan',on=True,g='D',z=0,k=1):
    """faces +y locally; tail lights at -y"""
    mw=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')
    # stations: y, zbottom, zbelt, zroof, half widths (sill, belt, roof)
    S={'sedan':[(-2.36,.42,.8,.82,.7,.72,.6),(-2.28,.3,.93,.96,.82,.84,.66),(-1.75,.24,1.0,1.03,.9,.9,.7),(-1.25,.22,1.0,1.2,.91,.91,.66),(-.72,.2,.99,1.42,.92,.92,.6),(.0,.2,.97,1.47,.92,.92,.6),(.55,.2,.95,1.38,.92,.92,.6),(1.15,.22,.93,1.02,.91,.91,.68),(1.75,.24,.86,.88,.89,.88,.7),(2.2,.3,.74,.76,.8,.8,.6),(2.34,.42,.6,.62,.66,.68,.5)],
     'suv':[(-2.3,.45,.95,1.0,.74,.76,.66),(-2.24,.32,1.05,1.5,.86,.88,.7),(-2.0,.28,1.08,1.7,.93,.94,.72),(-1.2,.26,1.07,1.76,.95,.95,.72),(.0,.26,1.05,1.75,.95,.95,.72),(.55,.26,1.03,1.6,.95,.95,.7),(1.1,.28,1.0,1.12,.94,.94,.76),(1.8,.3,.95,.97,.91,.9,.74),(2.2,.36,.82,.84,.82,.82,.62),(2.32,.46,.66,.68,.68,.7,.5)]}[kind]
    body,gl=MB(),MB()
    pr=[]
    for(y_,zb,zl,zr,a,b,c)in S: pr.append([(-a*.96,y_,zb),(-a,y_,zb+.12),(-b*1.015,y_,(zb+zl)/2+.06),(-b,y_,zl),(-c,y_,zr),(-c*.5,y_,zr+.025),(c*.5,y_,zr+.025),(c,y_,zr),(b,y_,zl),(b*1.015,y_,(zb+zl)/2+.06),(a,y_,zb+.12),(a*.96,y_,zb)])
    n=12;body.v=[p for q in pr for p in q];gi=[]
    for i in range(len(pr)-1):
        for j in range(n):
            f=(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n);h0=S[i][3]-S[i][2];h1=S[i+1][3]-S[i+1][2];side=j in(3,7);top=j in(4,5,6);gi.append(1 if (side and max(h0,h1)>.15) or (top and abs(S[i+1][3]-S[i][3])>.085 and max(h0,h1)>.15) else 0);body.f.append(f)
    body.f+=[tuple(range(n)),tuple(range(n*(len(pr)-1)+n-1,n*(len(pr)-1)-1,-1))];gi+=[0,0]
    nm='paint%s'%(col,);o=body.obj(pbr(nm,col,.16,.35,spec=.7),'car',True,mw);o.data.materials.append(pbr('glass',(.004,.005,.006),.04,0,spec=.9))
    for p,q in zip(o.data.polygons,gi):p.material_index=q
    md=o.modifiers.new('s','SUBSURF');md.levels=md.render_levels=2
    w=MB()
    for sx in(-1,1):
        for y_ in(-1.4,1.42):
            N=20;R=.33
            for a in range(N):
                a0,a1=6.2832*a/N,6.2832*(a+1)/N;q=lambda t,xx,rr=R:(sx*xx,y_+rr*math.cos(t),.33+rr*math.sin(t));w.quad(q(a0,.72),q(a1,.72),q(a1,.93),q(a0,.93));w.poly([q(a0,.93),q(a1,.93),(sx*.9,y_,.33)])
    w.obj(pbr('tyre',(.008,.008,.008),.7),'wheels',False,mw)
    zt=.84 if kind=='sedan' else 1.12;yb=-2.3 if kind=='sedan' else -2.26
    t=MB();hd=MB()
    for sx in(-1,1):
        t.box(sx*.62-.19,yb-.03,zt-.06,sx*.62+.19,yb+.1,zt+.05);hd.box(sx*.6-.15,2.2,.62,sx*.6+.15,2.29,.72)
    t.obj(emis('tail_'+g,(1,.018,.008),14*k,g),'tail',False,mw);hd.obj(emis('head_'+g,(1,.86,.66),30*k,g),'head',False,mw)
    if on:
        for sx in(-1,1):
            p=mw@V((sx*.62,yb-.12,zt));q=mw@V((sx*.62,yb-3,.2));lamp('SPOT',p,(1,.03,.015),26*k,g,.1,q,2.4,1);p=mw@V((sx*.6,2.4,.66));q=mw@V((sx*.6,12,0));lamp('SPOT',p,(1,.88,.7),420*k,g,.05,q,.9,.7)
    pl=MB();pl.box(-.16,yb-.04,.62,.16,yb-.02,.72);pl.obj(pbr('plate',(.4,.4,.38),.5),'plate',False,mw)
def cam(loc,to,lens=28,shift=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_width=36;c.shift_y=shift;c.clip_end=5000;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
def world(top,hor,k=1):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree;n.nodes.clear();N=n.nodes.new;L=n.links.new;tc=N('ShaderNodeTexCoord');sx=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sx.inputs[0]);r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*hor,1);r.color_ramp.elements[0].position=.0;r.color_ramp.elements[1].color=(*top,1);r.color_ramp.elements[1].position=.45;L(sx.outputs[2],r.inputs[0]);b=N('ShaderNodeBackground');L(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=k;o=N('ShaderNodeOutputWorld');L(b.outputs[0],o.inputs[0]);LA.append((b,k,'W'))
def render(name,spp=64,scale=100,bounces=5):
    r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=bounces;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=2;c.sample_clamp_indirect=6;c.sample_clamp_direct=0;c.caustics_reflective=False;c.caustics_refractive=False;c.use_light_tree=True
    r.resolution_x,r.resolution_y=1200,800;r.resolution_percentage=scale;r.image_settings.media_type='MULTI_LAYER_IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='32';r.use_persistent_data=True;vl=bpy.context.view_layer;vl.use_pass_z=True;vl.cycles.denoising_store_passes=False;vl.use_pass_normal=False
    import time
    for g in 'DAB':
        t=time.time()
        for x,k,gg in EM: x.inputs[1].default_value=k if gg==g else 0
        for l,k,gg in LA:
            on=(gg==g) or (gg=='W' and g=='D')
            if hasattr(l,'energy'): l.energy=k if on else 0
            else: l.inputs[1].default_value=k if on else 0
        r.filepath=H+f'out/{name}_{g}.exr';bpy.ops.render.render(write_still=True);print(name,g,round(time.time()-t),'s',flush=True)

    m,n=nt('zz');cd=n.nodes.new('ShaderNodeCameraData');e=n.nodes.new('ShaderNodeEmission');o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(cd.outputs['View Distance'],e.inputs[1]);n.links.new(e.outputs[0],o.inputs[0]);vl.material_override=m;c.samples=3;c.use_adaptive_sampling=False;c.use_denoising=False;c.max_bounces=0
    for x,k,gg in LA:
        if hasattr(x,'energy'):x.energy=0
        else:x.inputs[1].default_value=0
    r.filepath=H+f'out/{name}_Z.exr';bpy.ops.render.render(write_still=True);vl.material_override=None
