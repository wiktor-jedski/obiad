"""Salt and pepper shakers with cap-local discharge points."""

from math import cos, sin, tau

from mathutils import Vector

from core.palette import STEEL
from core.primitives import arc, cyl, group, lathe, tube


def cap_holes():
    return [Vector((.85*cos(a), .85*sin(a), .02)) for a in (i*tau/5 for i in range(5))]


def shaker(parent=None, *, pepper):
    spice = 'Pepper' if pepper else 'Salt'
    body = group(spice+' shaker', parent=parent)
    body['body'] = body.name
    lathe(spice+' jar', [(0, -7.9), (1.72, -7.9), (2.03, -7.78), (2.23, -7.38),
                         (2.23, -3.32), (2.16, -2.91), (1.44, -2.04), (1.37, -1.8),
                         (1.37, -.94), (0, -.94)], '#53382b' if pepper else '#fffbeb', parent=body)
    tube(spice+' heel', arc(2.19, 0, tau, -7.26), .106, STEEL, body)
    tube(spice+' collar', arc(1.42, 0, tau, -1.47), .18, '#daa362' if pepper else '#69abae', body)
    cyl(spice+' cap', (0, 0, -.63), 1.64, 1.26, STEEL, .26, body)
    tube(spice+' cap rim', arc(1.61, 0, tau, -.85), .085, '#d3efea', body)
    holes = cap_holes()
    for hole in holes:
        cyl(spice+' hole', hole, .235, .048, '#28363b', .02, body, n=20)
    return body, holes
