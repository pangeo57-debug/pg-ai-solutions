import bpy,bmesh,math,random
from mathutils import Vector,Matrix
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def reset(w,h,spp,alpha=False):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=alpha;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'
    s.render.image_settings.color_depth='16' if not alpha else '8'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def world(col,st):
    b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=lin(col);b.inputs[1].default_value=st
def nightsky(col,st,seen):
    """light from one colour, but the camera sees the page colour"""
    world(col,st);n=bpy.context.scene.world.node_tree;b=n.nodes['Background'];o=[x for x in n.nodes if x.type=='OUTPUT_WORLD'][0];c=n.nodes.new('ShaderNodeBackground');c.inputs[0].default_value=lin(seen);l=n.nodes.new('ShaderNodeLightPath');m=n.nodes.new('ShaderNodeMixShader');n.links.new(l.outputs['Is Camera Ray'],m.inputs[0]);n.links.new(b.outputs[0],m.inputs[1]);n.links.new(c.outputs[0],m.inputs[2]);n.links.new(m.outputs[0],o.inputs[0])
def mat(name,col='#888888',metal=0,rough=.5,emit=None,es=1,coat=0,spec=.5):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];I=p.inputs
    I['Base Color'].default_value=lin(col);I['Metallic'].default_value=metal;I['Roughness'].default_value=rough;I['Specular IOR Level'].default_value=spec
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.03
    if emit:I['Emission Color'].default_value=lin(emit);I['Emission Strength'].default_value=es
    return m
def screenmat(name,img,es=.94,rough=.07,spec=.16):
    m=mat(name,'#000000',0,rough,spec=spec);n=m.node_tree;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img);t.interpolation='Cubic';p=n.nodes['Principled BSDF'];n.links.new(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=es;return m
def rrect(w,h,r,seg=14):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1):
            a=math.radians(a0+90*i/seg);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
def obj(name,bm,m=None,parent=None):
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if m:me.materials.append(m)
    if parent:o.parent=parent
    return o
def slab(name,w,h,d,r,m,bev=.1,parent=None,seg=5):
    """rounded slab in the XY plane, z from 0 to d"""
    bm=bmesh.new();v=[bm.verts.new((x,y,0))for x,y in rrect(w,h,r)];f=bm.faces.new(v);e=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[g for g in e['geom'] if isinstance(g,bmesh.types.BMVert)],vec=(0,0,d));bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    o=obj(name,bm,m,parent)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(50);b.harden_normals=True
    for p in o.data.polygons:p.use_smooth=True
    return o
def face(name,w,h,r,z,m,parent=None):
    bm=bmesh.new();uv=bm.loops.layers.uv.new('u');f=bm.faces.new([bm.verts.new((x,y,z))for x,y in rrect(w,h,r,20)])
    for l in f.loops:l[uv].uv=((l.vert.co.x+w/2)/w,(l.vert.co.y+h/2)/h)
    return obj(name,bm,m,parent)
def empty(name='e'):
    e=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(e);return e
def phone(img,body='#2b3246',es=.94,rough=.28):
    """7.3 x 15.4, lies in XY, screen up (+z), origin at the centre"""
    R=empty('phone');M=mat('ph-body',body,1,rough);B=mat('ph-black','#020306',0,.08,spec=.5);W,H=7.3,15.35
    slab('body',W,H,.78,1.15,M,.16,R);slab('glass',W-.24,H-.24,.03,1.04,B,.015,R,2).location.z=.775
    b=.2;sw=W-.24-2*b;sh=sw*2.165;face('scr',sw,sh,.86,.8065,screenmat('ph-scr',img,es),R)
    for y,l in((3.2,1.5),(1.2,.8)):
        q=slab('btn',.09,l,.3,.04,M,.03,R);q.location=(W/2+.01,y,.24)
    return R
def laptop(img,body='#39425a',es=.94,open_=106):
    R=empty('laptop');M=mat('lp-body',body,1,.34);B=mat('lp-black','#020306',0,.12);K=mat('lp-key','#05070c',0,.55);W,D=31.2,21.6
    slab('base',W,D,1.0,1.0,M,.16,R)
    w=slab('well',27.4,10.9,.02,.35,K,.005,R,1);w.location=(0,3.3,.985);KM=mat('lp-key2','#0b0e16',0,.5)
    rows=[14,14,14,13,12];y=7.75
    for ri,n in enumerate(rows):
        kw=27.0/n
        for i in range(n):
            k=slab('k',kw-.28,1.62,.09,.22,KM,.04,R,2);k.location=(-13.5+kw*(i+.5),y,1.0)
        y-=1.92
    for kx,kw in((-9.6,7.6),(0,11.2),(9.6,7.6)):
        k=slab('k',kw-.28,1.45,.09,.22,KM,.04,R,2);k.location=(kx,y,1.0)
    t=slab('pad',12.4,7.6,.02,.5,M,.005,R,1);t.location=(0,-6.4,.99)
    L=empty('lid');L.parent=R;L.location=(0,D/2-.35,1.0);L.rotation_euler=(math.radians(-open_),0,0)   # lid turns on the back edge
    H=20.6;l=slab('lid',W,H,.5,1.0,M,.12,L);l.location=(0,-H/2,-.0) ;l.scale.z=1
    sw=30.1;sh=sw*.625;g=slab('lglass',W-.3,H-.3,.03,.86,B,.01,L,2);g.location=(0,-H/2,-.03)
    f=face('lscr',sw,sh,.45,0,screenmat('lp-scr',img,es),L);f.rotation_euler=(math.pi,0,0);f.location=(0,-H/2-.02,-.045)
    f.scale=(1,1,1)
    return R
def area(loc,target,size,power,col='#ffffff',sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=lin(col)[:3];l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,target,lens,shift=(0,0),dof=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.shift_x,c.shift_y=shift;c.clip_end=5000;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof[0];c.dof.aperture_fstop=dof[1]
    return o
def catcher(size=400,z=0):
    bm=bmesh.new();bm.faces.new([bm.verts.new((x*size,y*size,z))for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]);o=obj('floor',bm,mat('fl','#9aa4b5',0,.6));o.is_shadow_catcher=True;return o
def render(out):
    os.makedirs(S+'out',exist_ok=True);bpy.context.scene.render.filepath=S+'out/'+out;bpy.ops.render.render(write_still=True)
