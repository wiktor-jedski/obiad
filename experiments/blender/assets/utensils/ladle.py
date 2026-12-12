"""Steel ladle. The lip sits at local Z=0, with the cup below it."""

from math import tau

from core.geometry import capacity
from core.palette import STEEL, TEAL
from core.primitives import arc, ball, group, lathe, tube

INTERIOR = [(2.72, -3.96), (3.49, -3.7), (4.11, -3.18), (4.53, -2.48),
         (4.75, -1.74), (4.86, -.93), (4.9, 0)]
EXTERIOR = [(0, -4.13), (2.72, -4.13), (3.56, -3.87), (4.23, -3.3),
         (4.69, -2.55), (4.92, -1.8), (5.04, -.93), (5.08, 0)]
LIP_RADIUS = .12
RADIUS = INTERIOR[-1][0]
CAPACITY_ML = capacity(INTERIOR)


def ladle():
    spoon = group('Ladle')
    lathe('Ladle cup', [*EXTERIOR, *reversed(INTERIOR), (0, INTERIOR[0][1])], STEEL, parent=spoon)
    tube('Ladle lip', arc(4.99, 0, tau, 0, 80), LIP_RADIUS, '#d7e5df', spoon)
    tube('Ladle shaft', [(-4.97, 0, -.62), (-5.29, 0, .48), (-9.1, 0, 6.6)], .38, STEEL, spoon)
    tube('Ladle grip', [(-6.97, 0, 3.19), (-9.37, 0, 7.05)], .64, TEAL, spoon)
    ball('Grip end', (-9.37, 0, 7.05), (.64, .64, .64), TEAL, spoon)
    return spoon
