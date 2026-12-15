"""Low nonstick pan with a rolled pouring edge and a raised insulated grip."""

from math import tau

from core.materials import finish
from core.palette import BRUSHED_STEEL, INK, TEAL
from core.primitives import arc, box, cyl, group, lathe, tube

FLOOR = .44
RIM = 1.53


def crepe_pan(diameter):
    pan = group('Crêpe pan')
    r = diameter/2
    interior = [(r-1.6, FLOOR), (r-1.28, .51), (r-.94, .72), (r-.36, 1.34), (r-.28, RIM)]
    wall = lathe('Low skillet', [(0, 0), (r-1.65, 0), (r-1.22, .09), (r-.76, .34),
                                 (r-.11, 1.12), (r, 1.39), (r-.07, RIM), *reversed(interior),
                                 (0, FLOOR)], finish('Nonstick', INK, .41), parent=pan, n=112)
    wall['cavity'] = interior
    pan['wall'] = wall.name
    tube('Polished edge', arc(r-.16, 0, tau, RIM-.062, 112), .098, BRUSHED_STEEL, pan)
    box('Pan socket', (0, r+1.17, 1.49), (2.66, 3.09, .93), BRUSHED_STEEL, .35, pan, (.26, 0, 0))
    box('Skillet grip', (0, r+7.61, 2.96), (3.17, 12.02, 1.55), TEAL, .73, pan, (.21, 0, 0))
    for y in (3.44, 5.26):
        cyl('Grip stud', (0, r+y, 3.76+.213*(y-7.61)), .35, .13, BRUSHED_STEEL, .05, pan, (.21, 0, 0))
    return pan
