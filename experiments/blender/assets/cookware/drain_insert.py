"""Shallow wire tray which spans the glazed salad bowl's 25 cm rim."""

from math import sqrt, tau

from core.palette import BRUSHED_STEEL, TEAL
from core.primitives import arc, group, tube

SEAT = 7.24


def insert(parent):
    root = group('Fish colander',(0,0,SEAT),parent)
    root['body'] = root.name
    for i in range(-9,10):
        x = i*1.16
        y = sqrt(11.45**2-x*x)
        tube('Wire grid',[(x,-y,-.08),(x,y,-.08)],.08,BRUSHED_STEEL,root)
        tube('Wire grid',[(-y,x,-.21),(y,x,-.21)],.08,BRUSHED_STEEL,root)
    for i in range(6):
        r = 11.46+.2*i
        tube('Basket hoop',arc(r,0,tau,-.18+i*.81,96),.135,BRUSHED_STEEL,root)
    for side in (-1,1):
        for i in range(-8,9):
            x = i*1.29
            tube('Strainer stay',[(x,side*sqrt(r*r-x*x),z) for r,z in ((11.46,-.18),(12.46,3.87))],
                 .082,BRUSHED_STEEL,root)
        for y in (-2,2):
            tube('Rim bridge',[(side*11.26,y,-.18),(side*13.76,y,-.18),
                               (side*14.46,y,3.66),(side*12.3,y,3.85)],.163,BRUSHED_STEEL,root)
        tube('Basket grip',[(side*14.4,-2,3.66),(side*14.4,2,3.66)],.41,TEAL,root)
    return root
