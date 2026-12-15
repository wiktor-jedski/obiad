"""Skillet and its optional shallow film of hot oil."""
from math import cos, sin

from core.palette import BRUSHED_STEEL as STEEL
from core.palette import INK
from core.primitives import box, cyl, group, lathe, tube

FLOOR = .5
REST_RADIUS = 15.1


def skillet(*, depth=4.37):
    """Depth to the rim from the underside. Taller sides keep the same seat and lid."""
    rise = depth-4.37
    pan = group('Frying pan')
    interior = [(14, FLOOR), (15, .53), (15.6, 1), (17.23, 3.92+rise)]
    wall = lathe('Skillet', [(0, 0), (14, 0), (15, .12), (16, .67), (17.65, 3.8+rise),
                             (17.7, 4.2+rise), (17.35, 4.2+rise), *reversed(interior),
                             (0, FLOOR)], INK, parent=pan)
    wall['cavity'] = [*interior, (17.22, 4.23+rise), (17.32, depth)]
    pan['wall'] = wall.name
    lathe('Rolled rim', [(17.22,4),(17.67,4),(17.78,4.26),(17.65,4.37),
                         (17.32,4.37),(17.22,4.23),(17.22,4)], STEEL, (0, 0, rise), pan)
    box('Socket',(0,18,3.65+rise),(3,3.8,1.3),STEEL,.45,pan)
    box('Skillet grip',(0,24.5,4.1+rise),(3.45,12,1.75),'#638890',.83,pan, (.085,0,0))
    for y in (20,22):
        cyl('Rivet',(0,y,5+.085*(y-24.5)+rise),.4,.15,STEEL,.07,pan)
    return pan


def hot_oil(pan):
    oil = cyl('Hot oil',(0,0,.535),14.66,.07,'#af7023',.03,pan,n=96)
    oil['role'] = 'liquid'
    sheens = []
    for j in range(5):
        a = j*1.2+.22
        path = [(13.7*cos(a+t*.055), 13.7*sin(a+t*.055), .58) for t in range(7)]
        sheen = tube('Oil sheen', path, .107, '#ffcb60', pan)
        sheen['role'] = 'liquid'
        sheens.append(sheen)
    return oil, sheens
