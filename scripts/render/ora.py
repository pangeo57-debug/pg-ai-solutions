import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from city import *
# the Oraroute phone stands in the small night city, the route runs to it
l,k,q,spp=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
W,H=(2200,1210) if k=='d' else (1080,1500)
reset(int(W*q),int(H*q),spp);nightsky('#1b2b55',.5,BG)
near,far=(400,690) if k=='d' else (430,700)
X,Y=grid(1);nx=lambda v:min(X,key=lambda a:abs(a-v));ny=lambda v:min(Y,key=lambda a:abs(a-v))
city(near,far,keep=lambda x,y:not(-27<x<27 and -40<y<22),hmax=12)
P=phone(S+'screens/ora-%s.jpg'%l,body='#56658e',rough=.22);P.scale=(8.8,8.8,8.8);P.rotation_euler=(math.radians(72),0,math.radians(-15));P.location=(0,2,61.5 if k=='d' else 67)
a=[(-190,-150),(-190,-57),(-103,-57),(-103,-109),(-64,-109),(-64,-33),(39,-33),(39,-90),(79,-90),(79,15),(118,15),(118,57),(200,57)]
pts=[(nx(x),ny(y))for x,y in a];route(pts,2.1,.8,9,near=near,far=far)
for x,y in (pts[1],pts[3],pts[5],pts[7],pts[9],pts[11]):stop(x,y,3.1,'#ffffff',1.0,1.5)
area((-160,-150,230),(0,0,40),140,1000000,'#b9c8f5');area((190,-20,150),(0,0,60),60,700000,'#ff9ad2',160);area((-120,150,160),(0,0,60),50,800000,'#6fd0ff',160)
if k=='d':camera((-34,-420,285),(-74,0,47),56)
else:camera((-16,-420,275),(4,0,84),72)
if l=='en':   # the city is the same: only the phone is drawn again
    from bpy_extras.object_utils import world_to_camera_view as wcv
    s=bpy.context.scene;bpy.context.view_layer.update();v=[wcv(s,s.camera,P.matrix_world@Vector((x*3.5,y*7.55,.8)))for x in(-1,1)for y in(-1,1)];r=s.render;r.use_border=True;r.use_crop_to_border=False
    r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=min(a.x for a in v),max(a.x for a in v),min(a.y for a in v),max(a.y for a in v);open(S+'out/box-%s.txt'%k,'w').write(' '.join('%.5f'%t for t in(r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y)))
render('ora-%s-%s.png'%(l,k))
