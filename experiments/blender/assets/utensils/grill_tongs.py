"""Hinged paddles that roll independently of the handle."""
from math import atan

from core.palette import BRUSHED_STEEL as STEEL
from core.palette import INK
from core.primitives import box, cyl, group, tube


def grill_tongs(label):
    handle = group('Tongs '+label)
    roll = group('Wrist',parent=handle)
    hinge = (0,-18,0)
    cyl('Pivot',hinge,1,1.5,STEEL,.24,roll)
    cyl('Pin',hinge,.5,1.66,INK,.18,roll)
    jaws = []
    for s in (-1,1):
        jaw = group('Hinged arm',hinge,roll)
        jaws.append(jaw)
        tube('Shank',[(0,0,0),(s*5.55,11.3,0),(s*5.55,18,0)],.34,STEEL,jaw)
        box('Grip',(s*2.55,5.2,0),(1.24,10.7,1.37),'#2b7582',.55,jaw,(0,0,-s*atan(5.55/11.3)))
        box('Paddle',(s*5.5,18,0),(.8,2.65,1.8),'#91b0bb',.33,jaw)
    return handle, roll, jaws
