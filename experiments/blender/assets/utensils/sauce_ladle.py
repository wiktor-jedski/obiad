"""Shallow sauce ladle for taking small measures from a low level of stock."""

from math import tau

from core.geometry import capacity
from core.palette import STEEL, TEAL
from core.primitives import arc, ball, group, lathe, tube

RADIUS = 3.76
INTERIOR = [(1.74, -2.92), (2.43, -2.74), (3.02, -2.36), (3.48, -1.78),
            (3.69, -1.11), (3.74, -.51), (RADIUS, 0)]
EXTERIOR = [(0, -3.08), (1.76, -3.08), (2.49, -2.87), (3.13, -2.47), (3.61, -1.85),
            (3.84, -1.15), (3.9, -.53), (3.92, 0)]
LIP_RADIUS = .104
CAPACITY_ML = capacity(INTERIOR)


def ladle():
    body = group('Sauce ladle')
    lathe('Sauce cup', [*EXTERIOR, *reversed(INTERIOR), (0, INTERIOR[0][1])], STEEL, parent=body)
    tube('Sauce lip', arc(3.84, 0, tau, 0, 80), LIP_RADIUS, '#d7e5df', body)
    tube('Sauce ladle stem', [(-3.82, 0, -.54), (-4.2, 0, .39), (-5.93, 0, 3.13),
                              (-9.46, 0, 7.19)], .345, STEEL, body)
    tube('Sauce ladle grip', [(-6.19, 0, 3.45), (-9.74, 0, 7.55)], .56, TEAL, body)
    ball('Sauce ladle cap', (-9.74, 0, 7.55), (.56,)*3, TEAL, body)
    return body
