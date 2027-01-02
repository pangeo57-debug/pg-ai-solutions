import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
# two phones, for the apps tile on the home page
q=float(sys.argv[1]);spp=int(sys.argv[2]);l=sys.argv[3]
reset(int(2000*q),int(1400*q),spp,True);world('#f0c0dc',.5)
A=phone(S+'screens/ora-%s.jpg'%l);A.rotation_euler=(math.radians(80),0,math.radians(17));A.location=(-5.6,-2.5,7.56)
B=phone(S+'screens/cash.jpg',body='#4a3550');B.rotation_euler=(math.radians(80),0,math.radians(-19));B.location=(5.4,1.5,7.56)
catcher()
area((-26,-26,36),(0,0,8),24,17000);area((30,4,22),(0,0,8),9,9000,'#ffd0ea',34);area((-26,20,24),(0,0,9),9,8000,'#bfe6ff',30)
camera((0,-70,17),(0,0,7.9),100)
render('apps-%s.png'%l)
