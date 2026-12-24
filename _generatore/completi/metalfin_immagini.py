"""Immagini 3D di Metalfin (Blender 4.2 come modulo Python: pip install bpy==4.2.0).
Lancia: python metalfin_immagini.py -- <hero|herom|formati|metalli|coppelle> <larghezza> <altezza> <campioni> <uscita.png>
Usate: hero 2400 1120, herom 1200 900, formati 2000 760, metalli 2400 700, coppelle 1600 1067, tutte a 64 campioni."""
import bpy, sys, math, random
import numpy as np
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; cosa=a[0]; W,H,S=int(a[1]),int(a[2]),int(a[3]); out=a[4]
FONT='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; rng=np.random.default_rng(7)
def mat(n,col,met,rough,bump=0,scale=300,sp=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=rough
    if bump:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=6
        co=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'],t.inputs['Vector'])
        k=nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value=bump; k.inputs['Distance'].default_value=.002
        nt.links.new(t.outputs['Fac'],k.inputs['Height']); nt.links.new(k.outputs['Normal'],b.inputs['Normal'])
    return m
ORO=mat('oro',(1.0,.62,.17),1,.17,.06,30); OROg=mat('orog',(1.0,.60,.16),1,.30); INC=mat('inc',(.50,.25,.045),1,.48); FONDO=mat('fondo',(.30,.17,.04),1,.6)
ARG=mat('arg',(.93,.93,.92),1,.28); PLA=mat('pla',(.66,.65,.62),1,.34); PAL=mat('pal',(.78,.76,.74),1,.4)
PIANO=mat('piano',(.74,.735,.725),0,.75,.12,12); CER=mat('cer',(.80,.77,.71),0,.9,.5,90)
def piano():
    bpy.ops.mesh.primitive_plane_add(size=600); bpy.context.object.data.materials.append(PIANO)
def lingotto(L,l,h,righe,m=ORO,pos=(0,0,0),rot=0):
    """righe: [(testo, altezza relativa, posizione y relativa)], lato lungo = y"""
    x,y=l/2,L/2; k=.90; q=[(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)]; dx=x-h*.22; dy=y-h*.22
    v=q+[(-dx,-dy,h),(dx,-dy,h),(dx,dy,h),(-dx,dy,h)]
    me=bpy.data.meshes.new('b'); me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); me.materials.append(m)
    o=bpy.data.objects.new('b',me); sc.collection.objects.link(o)
    bv=o.modifiers.new('b','BEVEL'); bv.width=h*.26; bv.segments=8; bv.limit_method='NONE'
    c=bpy.data.meshes.new('c'); f=l*.085; X,Y=dx-f,dy-f; z0,z1=h*.90,h*1.3
    c.from_pydata([(-X,-Y,z0),(X,-Y,z0),(X,Y,z0),(-X,Y,z0),(-X,-Y,z1),(X,-Y,z1),(X,Y,z1),(-X,Y,z1)],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); c.materials.append(m)
    co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); cb=co.modifiers.new('b','BEVEL'); cb.width=l*.05; cb.segments=6; cb.limit_method='NONE'
    co.hide_render=True; bo=o.modifiers.new('x','BOOLEAN'); bo.object=co; bo.operation='DIFFERENCE'; bo.solver='EXACT'
    b2=o.modifiers.new('b2','BEVEL'); b2.width=h*.02; b2.segments=3; b2.angle_limit=math.radians(35)
    p=bpy.data.objects.new('p',None); sc.collection.objects.link(p); o.parent=p; co.parent=p
    for t,s,yy in righe:
        cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=bpy.data.fonts.load(FONT,check_existing=True); cu.size=l*s; cu.align_x='CENTER'; cu.align_y='CENTER'
        cu.extrude=h*.022; cu.bevel_depth=h*.006; cu.bevel_resolution=2; cu.materials.append(INC)
        to=bpy.data.objects.new('t',cu); to.location=(0,yy*L,z0+h*.02); sc.collection.objects.link(to); to.parent=p
    me.shade_smooth(); p.location=pos; p.rotation_euler=(0,0,rot); return p
def righe(g): return [('Metalfin',.215,.33),('FINE GOLD',.115,.10),('999,9',.15,-.01),('NET WT',.075,-.2),(f'{g} g',.13,-.29)]
T=(1+5**.5)/2
IV=np.array([(-1,T,0),(1,T,0),(-1,-T,0),(1,-T,0),(0,-1,T),(0,1,T),(0,-1,-T),(0,1,-T),(T,0,-1),(T,0,1),(-T,0,-1),(-T,0,1)])/np.sqrt(1+T*T)
IF=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
def grani(P,r,m,schegge=.5,liscio=False):
    n=len(P); q=rng.normal(size=(n,4)); q/=np.linalg.norm(q,axis=1)[:,None]; w,x,y,z=q.T
    R=np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],1).reshape(n,3,3)
    s=np.ones((n,3)); 
    if schegge: s[:,0]=rng.uniform(1,1+3*schegge,n); s[:,1]=rng.uniform(.35,.9,n); s[:,2]=rng.uniform(.25,.8,n)
    J=IV[None]*(1+rng.normal(0,.16 if schegge else .05,(n,12,1)))
    V=np.einsum('nij,nkj->nki',R,J*s[:,None]*r[:,None,None])+P[:,None]
    F=(IF[None]+12*np.arange(n)[:,None,None]).reshape(-1,3)
    me=bpy.data.meshes.new('g'); me.from_pydata(V.reshape(-1,3).tolist(),[],F.tolist()); me.materials.append(m); 
    o=bpy.data.objects.new('g',me); sc.collection.objects.link(o)
    if liscio: me.shade_smooth(); u=o.modifiers.new('s','SUBSURF'); u.render_levels=1
    return o
def mucchio(cx,cy,R,Hh,n,m,rm=.055,schegge=.5,liscio=False,coda=None,z0=0):
    """Mucchio a cono smussato, con granelli sparsi attorno."""
    alt=lambda d: Hh*np.clip(1-d/R,0,1)**1.15*(1+.0*d)
    th=rng.uniform(0,2*np.pi,n); d=R*np.sqrt(rng.uniform(0,1,n)); 
    ir=1+.10*np.sin(3*th+1)+.07*np.sin(5*th); X=cx+d*ir*np.cos(th); Y=cy+d*ir*np.sin(th)
    r=np.clip(rng.lognormal(math.log(rm),.38,n),rm*.4,rm*2.6)
    Z=z0+alt(d)*rng.uniform(.80,1.03,n)+r*.5
    P=[np.stack([X,Y,Z],1)]; rr=[r]
    k=n//9; th=rng.uniform(0,2*np.pi,k); d=R*(.97+rng.exponential(.16,k))*(1+.10*np.sin(3*th+1)+.07*np.sin(5*th)); r=np.clip(rng.lognormal(math.log(rm*.8),.4,k),rm*.3,rm*2)
    if z0==0: P.append(np.stack([cx+d*np.cos(th),cy+d*np.sin(th),r*.45],1)); rr.append(r)
    if coda:
        x1,y1,kk=coda; t=rng.beta(1,2.0,kk); la=R*(.55*(1-t)+.10)
        r=np.clip(rng.lognormal(math.log(rm*.85),.42,kk),rm*.3,rm*2)
        P.append(np.stack([cx+(x1-cx)*t+rng.normal(0,.12,kk),cy+(y1-cy)*t+rng.normal(0,1,kk)*la*.6,r*.45],1)); rr.append(r)
    grani(np.concatenate(P),np.concatenate(rr),m,schegge,liscio)
    # corpo pieno sotto i granelli
    N,M=48,14; v=[(cx,cy,z0+Hh*.6)]; f=[]
    for j in range(1,M+1):
        for i in range(N):
            t=2*np.pi*i/N; dd=R*.93*j/M; ii=1+.10*np.sin(3*t+1)+.07*np.sin(5*t); v.append((cx+dd*ii*np.cos(t),cy+dd*ii*np.sin(t),z0+max(0,float(alt(np.array(dd)))*.62-.05)))
    for i in range(N): f.append((0,1+i,1+(i+1)%N))
    for j in range(M-1):
        for i in range(N): p=1+j*N; f.append((p+i,p+N+i,p+N+(i+1)%N,p+(i+1)%N))
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); me.materials.append(FONDO if m is OROg else m); o=bpy.data.objects.new('m',me); sc.collection.objects.link(o)
def coppella(cx,cy,R,h):
    pr=[(0,0),(R*.80,0),(R*.86,h*.05),(R,h*.9),(R*.97,h),(R*.86,h*1.0),(R*.8,h*.93),(R*.6,h*.68),(R*.3,h*.55),(0,h*.52)]
    N=72; v=[];f=[]
    for r,z in pr:
        for i in range(N): t=2*np.pi*i/N; v.append((cx+r*math.cos(t),cy+r*math.sin(t),z))
    for j in range(len(pr)-1):
        for i in range(N): f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new('k'); me.from_pydata(v,[],f); me.materials.append(CER); me.shade_smooth(); o=bpy.data.objects.new('k',me); sc.collection.objects.link(o)
    u=o.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=2; return h*.52
def goccia(cx,cy,z,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(cx,cy,z+r*.55)); o=bpy.context.object; o.scale=(1,1,.72); o.data.shade_smooth(); o.data.materials.append(m)
def luce(pos,verso,sx,sy,e,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=col; o=bpy.data.objects.new('l',l); o.location=pos
    o.rotation_euler=(Vector(verso)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def camera(pos,verso,mm,f=0,fuoco=None):
    c=bpy.data.cameras.new('c'); c.lens=mm; o=bpy.data.objects.new('c',c); o.location=pos; o.rotation_euler=(Vector(verso)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(fuoco or verso)-Vector(pos)).length
w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.93,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.30; sc.world=w
piano()
# unita: 1 = 1 cm. Luci larghe da studio, con un taglio scuro perche il metallo abbia contrasto
CX={'hero':5,'herom':5,'formati':11,'metalli':12,'coppelle':6.5}[cosa]; ESP=-.12
luce((CX-20,10,24),(CX,0,0),16,16,8200,(1,.98,.95)); luce((CX+3,30,17),(CX,0,1),34,7,4200); luce((CX+26,-4,10),(CX,0,0),6,16,1500); luce((CX,-30,16),(CX,0,0),26,3,500,(.92,.96,1))
if cosa in('hero','herom'):
    lingotto(11.6,5.2,1.0,righe(1000),pos=(9.4,.1,0),rot=math.radians(-24))
    mucchio(.4,-.3,2.9,1.45,48000,OROg,rm=.04,coda=(8.0,-.8,3400))
    if cosa=='hero': camera((1.6,-31,21),(-1.4,.6,0),44,9,(6,-1,.6))
    else: camera((5.2,-30,23),(5.3,-.1,0),62,9,(6,-1,.6))
elif cosa=='formati':
    x=0
    for g in (1000,500,250,100,50,25,20,10,5):
        k=(g/1000)**(1/3); l=5.2*k; lingotto(11.6*k,l,1.0*k,righe(g),pos=(x+l/2,11.6*k/2,0)); x+=l+.75
    camera((x/2,-34,34),(x/2,4.4,0),57,14,(x/2,2,0))
elif cosa=='metalli':
    for i,m in enumerate((OROg,ARG,PLA,PAL)): mucchio(i*8,0,2.6,1.5,17000,m,rm=.09,schegge=0 if i<2 else .35)
    camera((12,-40,27),(12,.3,.2),52); sc.camera.data.type='ORTHO'; sc.camera.data.ortho_scale=32
elif cosa=='coppelle':
    for i,(x,y) in enumerate(((0,0),(5.6,1.2),(11.1,-.3),(3.0,6.6),(8.7,7.0),(14.6,6.2))):
        z=coppella(x,y,2.3,2.6); goccia(x+.1,y-.05,z,(.62,.5,.66,.55,.45,.6)[i],ORO if i!=1 else ARG)
    camera((5.8,-24,25),(6.2,2.1,1),60,5,(5.6,0,1.6))
r=sc.render
if len(a)>5: r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,a[5].split(","))
r=sc.render; r.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=S; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6
r.resolution_x=W; r.resolution_y=H; r.threads_mode='AUTO'; sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=ESP
r.image_settings.file_format='PNG'; r.filepath=out; bpy.ops.render.render(write_still=True)
