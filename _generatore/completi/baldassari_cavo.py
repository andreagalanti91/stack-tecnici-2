# render del cavo spellato: python cavo.py modello out.png W H samples
import bpy,sys,math
from mathutils import Vector
model,out,W,H,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(n,c,rough=.45,metal=0,bump=0,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*[((x/255)/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c],1)
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    if bump:
        t=m.node_tree;n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=90;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.01
        t.links.new(n1.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
RAME=mat('rame',(226,138,96),.24,1)
C={'blu':(28,120,190),'marrone':(98,56,32),'nero':(26,27,29),'grigio':(150,154,157),'giallo':(246,208,20),'verde':(40,140,62)}
def tube(pts,r,m,caps=True,res=6):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res;cu.use_fill_caps=caps
    s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);cu.materials.append(m)
    for s in cu.splines:s.use_smooth=True
    return o
def cyl(x0,x1,r,m,bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=r,depth=x1-x0,location=((x0+x1)/2,0,0),rotation=(0,math.pi/2,0));o=bpy.context.object
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE';o.data.materials.append(m);bpy.ops.object.shade_auto_smooth(angle=.6);return o
def core(R,r,ph,col,x0,xi,xc,pitch,L=None):
    ref=xi if L is None else L
    """anima ad elica: isolante da x0 a xi, trefoli fino a xc"""
    n=max(160,int((xi-x0)*40))
    spread=lambda x:R*(1+ .55*max(0,min(1,(ref-1.6-x)/-2.6))**2) if R>0 else 0
    def c(x):
        a=ph+2*math.pi*x/pitch;k=spread(x);return Vector((x,k*math.cos(a),k*math.sin(a)))
    P=[c(x0+(xi-x0)*i/n) for i in range(n+1)]
    if col=='gv':
        tube(P,r,mat('g',C['giallo'],.38),True,10)
        for q in (0,math.pi): # due fasce verdi
            Q=[]
            for i,p in enumerate(P):
                a=q+i*.05;Q.append(p+Vector((0,math.cos(a),math.sin(a)))*r*.52)
            tube(Q,r*.52,mat('v',C['verde'],.38),True,10)
    else: tube(P,r,mat(col,C[col],.38),True,10)
    # trefoli
    rs=r*.74;w=rs/6.2;k=0
    for ring in range(0,6):
        m=1 if ring==0 else 6*ring
        for j in range(m):
            a0=2*math.pi*j/m;rr=ring*w*2*.93
            if rr+w>rs+w*1.0: continue
            pts=[]
            for i in range(int(max(41,(xc-xi)*22))):
                x=xi-.15+(xc-xi+.15)*i/(int(max(41,(xc-xi)*22))-1);a=a0+x*1.9;p=c(x);pts.append(p+Vector((0,rr*math.cos(a),rr*math.sin(a))))
            tube(pts,w*.96,RAME,True,3)
SH={'FG16OR16':(168,173,176),'FG16OM16':(38,150,84),'FG18OM16':(30,32,35),'FTG18OM16':(40,120,200),'ARG16R16':(168,173,176),'H1Z2Z2-K':(196,34,36),'FS17':None}
R=1.0
import os
FONT='/tmp/bc/fonts/jost.ttf' if model=='matassa' else '/tmp/bc/fonts/print.ttf'
def scritta(txt,rad,size,x,ang,m,asse='x'):
    cu=bpy.data.curves.new('s','FONT');cu.body=txt;cu.size=size;cu.align_x='CENTER' if asse=='z' else 'RIGHT';cu.align_y='CENTER';cu.resolution_u=6
    if os.path.exists(FONT): cu.font=bpy.data.fonts.load(FONT)
    o=bpy.data.objects.new('s',cu);bpy.context.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    import bmesh;b=bmesh.new();b.from_mesh(me)
    for k in range(3):
        es=[e for e in b.edges if e.calc_length()>.06]
        if es:bmesh.ops.subdivide_edges(b,edges=es,cuts=1)
        bmesh.ops.triangulate(b,faces=b.faces[:])
    for v in b.verts:
        if asse=='x':
            t=ang+v.co.y/rad;v.co=(x+v.co.x,-rad*math.cos(t),rad*math.sin(t))
        else:
            t=ang+v.co.x/rad;v.co=(rad*math.sin(t),-rad*math.cos(t),x+v.co.y)
    b.to_mesh(me);o=bpy.data.objects.new('s',me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
stadio=int(model[1]) if model[0]=='s' and model[1:].isdigit() else 0
if stadio:
    cols=['blu','marrone','nero','grigio','gv']
    ini=[3.3+[.0,.35,.1,.4,.2][i] for i in range(5)];fin=[5.3+[.1,.3,.0,.2,.15][i] for i in range(5)]
    for i,cn in enumerate(cols):
        if stadio<3 and i!=1: continue
        ph=2*math.pi*i/5+.45
        if stadio==1: core(.5,.29,ph,cn,-13.0,-12.8,fin[i],11,ini[i])
        else: core(.5,.29,ph,cn,-13,ini[i],fin[i],11)
    if stadio>=4: cyl(-30,.55,R*.86,mat('riemp',(226,226,220),.7,bump=.2))
    if stadio>=5:
        cyl(-30,0,R,mat('guaina',SH['FG16OR16'],.5,bump=.12))
        scritta('BALDASSARI CAVI REPERO® FG16OR16 0,6/1 kV 5G16 Cca-s3,d1,a3',1.004,.42,-.6,.12,mat('ink',(24,32,36),.6))
elif model=='matassa':
    import json;J=json.loads(sys.argv[7]);turn=mat('t',J['cavo'],.36);tr=.052
    def toro(rr,z):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr,minor_radius=tr,major_segments=180,minor_segments=14,location=(.0,0,z));o=bpy.context.object;o.data.materials.append(turn);bpy.ops.object.shade_smooth()
    import random;random.seed(4);nz=13;nr=9
    for iz in range(nz):
        for ir in range(nr):
            if iz in(0,nz-1) or ir in(0,nr-1,1) or iz==nz-2: toro(1.5-ir*tr*1.86-(iz%2)*.012+random.uniform(-.006,.006),(iz-(nz-1)/2)*tr*1.9+random.uniform(-.004,.004)+(.02 if ir%2 else 0))
    # etichetta curva
    rl=1.5+tr+.012;h=.92;aw=1.08;ac=-.12;import bmesh
    me=bpy.data.meshes.new('l');b=bmesh.new();N=48;vs=[]
    for i in range(N+1):
        a=ac-aw/2+aw*i/N;vs.append([b.verts.new((rl*math.sin(a),-rl*math.cos(a),z)) for z in(-h/2,h/2)])
    for i in range(N): b.faces.new((vs[i][0],vs[i+1][0],vs[i+1][1],vs[i][1]))
    b.to_mesh(me);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);me.materials.append(mat('lab',J['lab'],.45));me.shade_smooth()
    sol=o.modifiers.new('s','SOLIDIFY');sol.thickness=.012;sol.offset=1
    ink=mat('ink',(20,24,26),.6)
    scritta(J['sez'],rl+.016,.33,.02,ac,ink,'z');scritta('BALDASSARI CAVI',rl+.016,.12,.33,ac,ink,'z');scritta(J.get('n','FS17 REPERO®  450/750 V'),rl+.016,.09,-.24,ac,ink,'z');scritta(J.get('c','Cca-s3,d1,a3'),rl+.016,.09,-.36,ac,ink,'z')
if model in('FG16OR16','FG16OM16','FG18OM16','FTG18OM16'):
    cyl(-30,0,R,mat('guaina',SH[model],.5,bump=.12))
    cyl(-1,.55,R*.86,mat('riemp',(222,222,216) if model!='FG18OM16' else (200,200,196),.7,bump=.2))
    cols=['blu','marrone','nero','grigio','gv'];r=.29;RR=.5
    for i,cn in enumerate(cols): core(RR,r,2*math.pi*i/5+.45,cn,-.5,3.3+[.0,.35,.1,.4,.2][i],5.3+[.1,.3,.0,.2,.15][i],11)
elif model=='H1Z2Z2-K':
    cyl(-30,0,.62,mat('guaina',SH[model],.42,bump=.08));cyl(-1,2.2,.45,mat('iso',(24,24,26),.4));core(0,.42,0,'nero',2.0,2.3,4.8,30)
elif model=='FS17':
    core(0,.52,0,'gv',-30,1.2,4.2,60)
# scena
sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.45
def area(loc,size,sy,e,target=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=size;l.size_y=sy;l.energy=e;o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((0,-3,7),16,2.2,900);area((3,-8,-2),12,1.2,240);area((8,2,3),3,3,260)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);sc.camera=co
cam.type='PERSP';cam.lens=85
vista=sys.argv[6] if len(sys.argv)>6 else 'lato'
if vista=='lato': loc=Vector((3.2,-30,4.2));t=Vector((-1.9,0,0))
else: loc=Vector((13,-12,5));t=Vector((1.7,0,-.1))
if vista=='orto':
    cam.type='ORTHO';cam.ortho_scale=float(sys.argv[7]);psi,eps=math.radians(16),math.radians(9);t=Vector((float(sys.argv[8]),0,0))
    loc=t+40*Vector((math.sin(psi)*math.cos(eps),-math.cos(psi)*math.cos(eps),math.sin(eps)))
if vista=='st': loc=Vector((12,-19,7));t=Vector((.1,0,.0));cam.lens=62
if vista=='mat': loc=Vector((0,-13,6.6));t=Vector((0,0,-.04));cam.lens=152
co.location=loc;co.rotation_euler=(t-loc).to_track_quat('-Z','Y').to_euler()
if vista=='orto':
    from mathutils import Matrix
    bpy.context.view_layer.update();d=co.matrix_world.to_quaternion().inverted()@Vector((1,0,0));co.matrix_world=co.matrix_world@Matrix.Rotation(math.atan2(d.y,d.x),4,'Z')
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5
sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='Standard'
sc.render.filepath=out;bpy.ops.render.render(write_still=True)
