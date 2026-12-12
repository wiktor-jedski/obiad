"""Olive-glass cruet with its origin at the spout."""

from math import cos, pi, sin

from core.palette import STEEL
from core.primitives import cutout, cyl, group, lathe


def oil_cruet():
    bottle = group('Oil cruet')
    lathe('Olive glass', [(0, -11.2), (2.31, -11.2), (2.69, -11.02), (2.84, -10.58),
                          (2.84, -5.1), (2.74, -4.55), (2.46, -4.14), (1.14, -3.27),
                          (.93, -2.96), (.93, -1.51), (0, -1.51)], '#718338', parent=bottle)
    cyl('Pourer collar', (0, 0, -1.62), 1.1, .81, '#f8ca62', .1, bottle)
    lathe('Spout', [(0, -1.25), (.84, -1.25), (.68, -.76), (.68, 0), (.51, 0),
                    (.51, -1.14), (0, -1.14)], STEEL, parent=bottle)
    # Raised golden drop on the front of the bottle, no label text.
    emblem = group('Oil emblem', (0, -2.75, -7.71), bottle)
    emblem.rotation_euler.x = pi/2
    drop = [(1.26*cos(t), 1.25*sin(t)) for t in (pi+i*pi/20 for i in range(21))]
    cutout('Oil drop', drop + [(.98, .83), (0, 2.48), (-.98, .83)], -.27, .16,
           '#ffcd41', emblem, .09)
    return bottle
