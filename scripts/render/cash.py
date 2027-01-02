import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
# one phone, big and close: for the Cash Flow tile
q=float(sys.argv[1]);spp=int(sys.argv[2])
reset(int(1500*q),int(1500*q),spp,True);world('#f3c6df',.5)
P=phone(S+'screens/cash.jpg',body='#4a3550');P.rotation_euler=(math.radians(78),0,math.radians(-20));P.location=(0,0,7.5)
catcher()
area((-26,-26,34),(0,0,8),22,15000);area((26,2,22),(0,0,8),8,9000,'#ffd0ea',34);area((-16,24,26),(0,0,9),8,9000,'#ffffff',30)
camera((0,-62,15),(0,0,7.6),105)
render('cash.png')
