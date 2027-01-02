import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from city import *
from bpy_extras.object_utils import world_to_camera_view as wcv
# four stops on one route, one over each step of the text below
q,spp=float(sys.argv[1]),int(sys.argv[2])
s=reset(int(2400*q),int(900*q),spp);nightsky('#1b2b55',.5,BG);near,far=(440,655);X,Y=grid(1)
c=camera((0,-430,330),(0,0,-12),47);bpy.context.view_layer.update()
def sx(x,y):v=wcv(s,c,Vector((x,y,0)));return v.x,1-v.y
want=[(.046,.66),(.292,.40),(.538,.68),(.784,.44)];st=[]
for wx,wy in want:   # the nearest street, and on it the exact spot over the text
    y=min(Y,key=lambda v:abs(sx(0,v)[1]-wy));lo,hi=-400,400
    for _ in range(40):
        m=(lo+hi)/2
        if sx(m,y)[0]<wx:lo=m
        else:hi=m
    st.append((lo,y))
print('STOPS',[tuple(round(v,3)for v in sx(*p))for p in st])
pts=[(X[0],st[0][1])]
for a,b in zip(st,st[1:]):
    mid=min((x for x in X if a[0]<x<b[0]),key=lambda v:abs(v-(a[0]+b[0])/2));pts+=[a,(mid,a[1]),(mid,b[1])]
pts+=[st[-1],(X[-1],st[-1][1])]
city(near,far,hmax=11);route(pts,2.4,.8,10,near=near,far=far)
for x,y in st:stop(x,y,3.6,'#ffffff',1.0,1.6)
area((-160,-150,230),(0,0,0),140,1000000,'#b9c8f5');area((230,-20,150),(60,0,0),80,500000,'#ff9ad2',160);area((-230,60,150),(-60,0,0),60,600000,'#6fd0ff',160)
render('studio.png')
