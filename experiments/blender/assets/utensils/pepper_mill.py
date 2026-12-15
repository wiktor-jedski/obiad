"""Compact turned pepper grinder, origin on the burr, independently rotating cap."""

from math import tau

from core.materials import finish
from core.palette import STEEL
from core.primitives import arc, cyl, group, lathe, tube


def pepper_mill(parent=None):
    body = group('Pepper mill', parent=parent)
    body['body'] = body.name
    walnut = finish('Oiled walnut', '#63351e', .32)
    brass = finish('Spice mill brass', '#edb354', .29, .45)
    lathe('Pepper grinder', [(0, .39), (1.24, .39), (1.47, 0), (2.18, 0), (2.31, .12),
                            (2.36, .51), (2.26, .74), (2.08, .83), (2.26, 1.16), (2.18, 1.48),
                            (1.71, 2.71), (1.41, 4.13), (1.36, 4.96), (1.46, 6.56),
                            (1.99, 7.49), (2.32, 7.83), (2.29, 8.19), (1.82, 8.45),
                            (1.84, 8.71), (0, 8.71)], walnut, parent=body)
    cyl('Burr', (0, 0, .21), .87, .37, STEEL, .085, body)
    for r, z in ((2.18, .83), (2.28, 1.23), (2.26, 8.17)):
        tube('Brass trim', arc(r, 0, tau, z, 64), .08, brass, body)
    cap = group('Twist cap', (0, 0, 8.68), body)
    lathe('Mill crown', [(0, 0), (1.83, 0), (2.16, .38), (2.33, 1.1), (2.23, 1.97),
                         (2.05, 2.32), (1.44, 2.82), (.73, 3.04), (0, 3.04)], walnut, parent=cap)
    cyl('Adjustment nut', (0, 0, 3.29), .58, .66, brass, .14, cap)
    for i in range(10):
        flute = tube('Crown flute', [(2.16, 0, .46), (2.3, 0, 1.05), (2.2, 0, 1.91),
                                     (2.01, 0, 2.27), (1.67, 0, 2.57)], .084, '#b56b38', cap)
        flute.rotation_euler.z = tau*i/10
    return body, cap
