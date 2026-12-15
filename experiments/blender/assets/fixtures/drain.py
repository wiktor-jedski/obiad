"""Flush drain fitting and removable stainless-steel screen."""

from math import cos, sin, tau

from core.materials import finish
from core.palette import INK
from core.primitives import cyl, group, lathe


def drain(loc):
    body = group('Sink drain', loc)
    steel = finish('Drain steel', '#b6c8ca', .28, .57)
    lathe('Strainer flange', [(0, -.32), (4.72, -.32), (4.77, -.08), (4.62, 0), (3.85, 0),
                              (3.69, -.13), (0, -.13)], steel, parent=body)
    for i in range(12):
        a = i*tau/12
        cyl('Drain hole', (2.76*cos(a), 2.76*sin(a), -.12), .47, .04, INK, .01, body, n=16)
    cyl('Basket pin', (0, 0, -.04), .88, .22, steel, .08, body)
    return body
