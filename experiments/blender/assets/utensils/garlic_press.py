"""A die basket with a short hinged plunger and two curved grips, in cm."""

from math import pi

from core.materials import finish
from core.palette import INK, TEAL
from core.primitives import box, cyl, group, lathe, tube

PIVOT = (-3.15, 0, 3.18)
DIE = [(i*.48, j*.48) for i in range(-4, 5) for j in range(-4, 5) if i*i+j*j <= 17]


def garlic_press():
    body = group('Garlic press')
    steel = finish('Forged stainless', '#c4d2d7', .33, 1)
    lathe('Press basket', [(0, 0), (2.03, 0), (2.27, .16), (2.4, 2.85), (2.33, 3.02),
                           (2.16, 3.02), (2.07, 2.93), (1.96, .29), (0, .29)], steel, parent=body)
    for x, y in DIE:
        cyl('Perforation', (x, y, .146), .155, .31, INK, parent=body, n=10)
    for side in (-1, 1):
        box('Cheek', (-2.47, 1.14*side, 2.48), (2.45, .48, 2.35), steel, .22, body, (0, .3, 0))
    cyl('Pivot', PIVOT, .49, 3.12, steel, .06, body, (pi/2, 0, 0))
    cyl('Hinge pin', (-3.15, -1.59, 3.18), .24, .12, INK, .035, body, (pi/2, 0, 0))
    box('Fixed arm', (4.38, 0, 2.01), (4.97, 1.58, 1.04), steel, .33, body, (0, .12, 0))
    tube('Lower grip', [(5.68, 0, 1.88), (8, 0, 1.66), (11.7, 0, 1.32), (13.7, 0, 1.32)], .87, TEAL, body)
    arm = group('Moving jaw', PIVOT, body)
    piston = group('Sliding jaw', parent=body)
    cyl('Ram', (0, 0, 1.66), .86, 2.91, steel, .16, piston)
    cyl('Piston', (0, 0, .275), 1.86, .55, steel, .12, piston)
    cyl('Cam follower', (0, 0, 3.08), .35, 1.95, INK, .04, piston, (pi/2, 0, 0))
    box('Press lever', (4.83, 0, .65), (10.45, 1.64, 1.15), steel, .42, arm, (0, -.076, 0))
    tube('Upper grip', [(9.35, 0, 1), (12, 0, 1.15), (14.2, 0, 1.08), (16.71, 0, .81)], .88, TEAL, arm)
    return body, arm, piston
