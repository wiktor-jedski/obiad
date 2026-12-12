"""Graduated jug. Its origin lies at the centre of the pouring rim."""

from math import tau

from core.materials import translucent
from core.palette import MINT
from core.primitives import arc, group, lathe, tube

RADIUS, DEPTH = 4., 9.6
INTERIOR = [(RADIUS, -DEPTH), (RADIUS, 0)]


def measuring_jug():
    jug = group('Measuring jug')
    glass = translucent('Frosted glass', '#bdebf4', .14)
    lathe('Jug wall', [(0, -9.93), (3.9, -9.93), (4.11, -9.82), (4.19, -9.55), (4.19, 0),
                       (RADIUS, 0), (RADIUS, -DEPTH), (0, -DEPTH)], glass, parent=jug)
    for z, r in ((0, .133), (-9.77, .084)):
        tube('Glass rim', arc(4.09, 0, tau, z, 80), r, MINT, jug)
    handle = [(4.1, -1.3), (5.7, -1.3), (6.4, -1.53), (6.8, -2.2), (6.8, -5.8),
              (6.5, -6.5), (5.87, -7.02), (4.14, -7.45)]
    tube('Grip', [(x, 0, z) for x, z in handle], .43, MINT, jug)
    for i in range(7):
        tube('Graduation', arc(4.19, -1.54 if i%2 else -1.75, -1.36, -7.9+i, 8), .076, '#396376', jug)
    return jug
