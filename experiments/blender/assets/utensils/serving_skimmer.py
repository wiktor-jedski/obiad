"""A broad slotted spoon with a flat pickup edge and raised retaining cheeks."""

from math import cos, pi, sin

from assets.utensils.slotted_turner import THICKNESS, slotted_turner
from core.palette import BRUSHED_STEEL
from core.primitives import sections


def serving_skimmer():
    # The same shaft, slotted base and leading bevel are used on the flat turner.
    spoon = slotted_turner()
    spoon.name = 'Slotted serving spoon'
    for side in (-1, 1):
        rings = []
        for i in range(25):
            t = i/24
            y = -1.32-9.17*t
            x = 6.14-1.44*max(0, (t-.88)/.12)**2
            rim = []
            for radius, samples in ((1.24, range(9)), (1.07, reversed(range(9)))):
                for j in samples:
                    a = j*pi/16
                    rim.append((side*(x+radius*sin(a)), y, THICKNESS+1.07-radius*cos(a)))
            rings.append([(u, v, w*(.05+.95*sin(pi*t)**.54)) for u, v, w in rim])
        sections('Skimmer cheek', rings, BRUSHED_STEEL, spoon, .023)
    return spoon
