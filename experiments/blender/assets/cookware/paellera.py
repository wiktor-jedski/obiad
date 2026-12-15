"""46 cm carbon-steel paellera with two riveted enamel loop handles."""

from math import cos, sin, tau

from core.materials import finish
from core.palette import BRUSHED_STEEL, ENAMEL, INK
from core.primitives import arc, cyl, group, lathe, tube
from effects.liquids import liquid

FLOOR = .5
RIM = 5.6
RIM_RADIUS = 22.78
EDGE_RADIUS = .24
LID_SEAT = RIM+EDGE_RADIUS
RADIUS = 20
OIL = FLOOR+90/(3.141593*RADIUS**2)


def paellera():
    pan = group('Paellera')
    inside = [(RADIUS, FLOOR), (20.55, .66), (20.91, 1.15), (22.52, RIM)]
    wall = lathe('Shallow steel pan', [(0, 0), (19.9, 0), (20.65, .21), (21.34, .96),
                                      (22.96, RIM), *reversed(inside), (0, FLOOR)],
                 finish('Carbon steel', INK, .42, .27), parent=pan, n=128)
    wall['cavity'] = inside
    pan['wall'] = wall.name
    tube('Polished edge', arc(RIM_RADIUS, 0, tau, RIM, 128), EDGE_RADIUS, BRUSHED_STEEL, pan)
    for side in (-1, 1):
        tube('Enamel loop', [(side*x, y, z) for x, y, z in (
            (21.75, -4.82, 3.58), (25.3, -4.88, 5.91), (26.81, -4.5, 6.58),
            (27.62, -3.08, 6.8), (27.62, 3.08, 6.8), (26.81, 4.5, 6.58),
            (25.3, 4.88, 5.91), (21.75, 4.82, 3.58))], .65, ENAMEL, pan)
        for y in (-4.82, 4.82):
            cyl('Rivet', (side*21.56, y, 3.6), .6, .82, BRUSHED_STEEL, .21, pan,
                (0, side*1.93, side*y*.046))
    return pan


def oil_film(pan):
    oil = liquid(cyl('Olive oil', (0, 0, (OIL+FLOOR)/2), RADIUS, OIL-FLOOR,
                     finish('Olive gold', '#d99920', .23), .03, pan, n=112))
    glints = []
    for j in range(7):
        r = 17.91+.51*sin(j*2.9)
        path = [(r*cos(a), r*sin(a), OIL+.022) for a in (j*.89+t*.046 for t in range(8))]
        glints.append(liquid(tube('Oil glint', path, .12, '#ffdc72', pan)))
    return oil, glints
