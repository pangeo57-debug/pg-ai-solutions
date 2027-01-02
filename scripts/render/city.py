import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
CX=[-158.85,-140.4,-121.75,-102.64,-85.19,-63.9,-38.82,-21.31,0,17.62,35.9,60.63,79.25,98.41,117.54,137.65]
CZ=[-144.65,-127.29,-109.42,-90.41,-73.01,-57.25,-34.85,-15.22,0,16.82,32.57,54.03,69.33,86.5,107.05,126.89]
BG='#06080F'
def fog(m,near,far,top=1.0):
    """the city fades into the page colour with distance from the camera"""
    n=m.node_tree;out=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0];src=out.inputs[0].links[0].from_socket
    cam=n.nodes.new('ShaderNodeCameraData');mr=n.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=near;mr.inputs[2].default_value=far;mr.inputs[4].default_value=top
    e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=lin(BG);mx=n.nodes.new('ShaderNodeMixShader');n.links.new(cam.outputs['View Distance'],mr.inputs[0]);n.links.new(mr.outputs[0],mx.inputs[0]);n.links.new(src,mx.inputs[1]);n.links.new(e.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],out.inputs[0]);return m
def grid(rep=1):
    """street lines, repeated so that the city runs past the frame"""
    def ext(C):
        L=C[-1]-C[0]+18;o=[]
        for k in range(-rep,rep+1):o+=[c+k*L for c in C]
        return sorted(o)
    return ext(CX),ext([-z for z in CZ])
def city(near,far,keep=lambda x,y:True,rep=1,seed=5,hmax=15,reach=420):
    rnd=random.Random(seed);X,Y=grid(rep);ROAD=4.7
    wall=fog(mat('wall','#2f3c61',0,.75),near,far);roof=fog(mat('roof','#3c4a73',0,.8),near,far);win=fog(mat('win','#000000',0,.5,'#ffc98a',5),near,far);tree=fog(mat('tree','#1d2c58',0,.9),near,far);grd=fog(mat('grd','#0d1322',0,.85),near,far)
    bm=bmesh.new();bw=bmesh.new();bt=bmesh.new()
    def box(b,x0,y0,x1,y1,z0,z1,mi=0):
        v=[b.verts.new(p)for p in((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))]
        for a in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):b.faces.new([v[i]for i in a]).material_index=mi
        b.faces.new([v[i]for i in(4,5,6,7)]).material_index=mi+1
    for i in range(len(X)-1):
        for j in range(len(Y)-1):
            x0,x1,y0,y1=X[i]+ROAD/2+.9,X[i+1]-ROAD/2-.9,Y[j]+ROAD/2+.9,Y[j+1]-ROAD/2-.9;cx,cy=(x0+x1)/2,(y0+y1)/2
            if x1-x0<5 or y1-y0<5 or not keep(cx,cy) or math.hypot(cx,cy)>reach:continue
            if rnd.random()<.07:
                for _ in range(16):
                    r=rnd.uniform(.7,1.3);m=Matrix.Translation((rnd.uniform(x0+1,x1-1),rnd.uniform(y0+1,y1-1),r*1.3));bmesh.ops.create_icosphere(bt,subdivisions=1,radius=r,matrix=m)
                continue
            nx=2 if x1-x0<17 else 3;ny=2 if y1-y0<17 else 3
            for a in range(nx):
                for b in range(ny):
                    if rnd.random()<.08:continue
                    g=.18;ax,bx=x0+(x1-x0)*a/nx+g,x0+(x1-x0)*(a+1)/nx-g;ay,by=y0+(y1-y0)*b/ny+g,y0+(y1-y0)*(b+1)/ny-g;fl=rnd.randint(1,4);h=fl*2.0+rnd.random()*.6
                    if rnd.random()<.06:h=hmax*rnd.uniform(.75,1);fl=int(h/2)
                    box(bm,ax,ay,bx,by,0,h);
                    if rnd.random()<.6:
                        s=rnd.uniform(.9,1.6);px,py=rnd.uniform(ax+s,bx-s),rnd.uniform(ay+s,by-s);box(bm,px-s*.6,py-s*.6,px+s*.6,py+s*.6,h,h+rnd.uniform(.7,1.3))
                    for f in range(fl):   # lit windows on the two sides the camera sees
                        z=.75+f*2.0
                        for side in(0,1,2):
                            L0,L1=(ax,bx)if side==0 else(ay,by);t=L0+.6
                            while t<L1-.8:
                                if rnd.random()<.13:
                                    w=.55
                                    if side==0:q=[(t,ay-.02,z),(t+w,ay-.02,z),(t+w,ay-.02,z+.8),(t,ay-.02,z+.8)]
                                    elif side==1:q=[(bx+.02,t,z),(bx+.02,t+w,z),(bx+.02,t+w,z+.8),(bx+.02,t,z+.8)]
                                    else:q=[(ax-.02,t+w,z),(ax-.02,t,z),(ax-.02,t,z+.8),(ax-.02,t+w,z+.8)]
                                    bw.faces.new([bw.verts.new(p)for p in q])
                                t+=1.15
            for k in range(int((x1-x0)/4)):
                if rnd.random()<.45:
                    r=rnd.uniform(.45,.75);bmesh.ops.create_icosphere(bt,subdivisions=1,radius=r,matrix=Matrix.Translation((x0+2+k*4,y0-.7,r*1.5)))
    o=obj('city',bm,wall);o.data.materials.append(roof);obj('win',bw,win);obj('trees',bt,tree)
    b=bmesh.new();b.faces.new([b.verts.new((x*1500,y*1500,0))for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]);obj('ground',b,grd)
def route(pts,w=1.15,z=.5,es=7,c0='#0593C6',c1='#D83995',along=None,near=None,far=None):
    """a lit ribbon on the streets, blue to pink along its length"""
    P=[Vector((p[0],p[1],z))for p in pts];L=[0]
    for a,b in zip(P,P[1:]):L.append(L[-1]+(b-a).length)
    cu=bpy.data.curves.new('r','CURVE');cu.dimensions='3D';cu.bevel_depth=w/2;cu.bevel_resolution=4;cu.use_fill_caps=True;s=cu.splines.new('POLY')
    D=[];step=2.0
    for k,(a,b) in enumerate(zip(P,P[1:])):
        n=max(1,int((b-a).length/step));D+=[(a.lerp(b,i/n),(L[k]+(b-a).length*i/n)/L[-1])for i in range(n)]
    D.append((P[-1],1.0));s.points.add(len(D)-1)
    for q,(p,t) in zip(s.points,D):q.co=(*p,1)
    o=bpy.data.objects.new('route',cu);bpy.context.collection.objects.link(o)
    m=mat('route','#000000',0,.9,'#ffffff',es,spec=0);n=m.node_tree;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c0);r.color_ramp.elements[1].color=lin(c1);e=r.color_ramp.elements.new(.36);e.color=lin('#3F72D0');e=r.color_ramp.elements.new(.66);e.color=lin('#9A4BC4')
    tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['UV'],sp.inputs[0]);n.links.new(sp.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],n.nodes['Principled BSDF'].inputs['Emission Color'])
    lp=n.nodes.new('ShaderNodeLightPath');mm=n.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY_ADD';mm.inputs[1].default_value=1.0-es;mm.inputs[2].default_value=es;n.links.new(lp.outputs['Is Camera Ray'],mm.inputs[0]);n.links.new(mm.outputs[0],n.nodes['Principled BSDF'].inputs['Emission Strength'])
    if near:fog(m,near,far)
    cu.materials.append(m);return o
def stop(x,y,r=2.0,col='#ffffff',es=1.6,z=1.1):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=48,radius1=r,radius2=r,depth=.9,matrix=Matrix.Translation((x,y,z)));o=obj('stop',bm,mat('st','#000000',0,.5,col,es));return o
