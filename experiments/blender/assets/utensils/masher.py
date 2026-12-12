"""Bent steel potato masher. The zigzag's lowest point is the origin."""

from math import cos, pi, sin

from core.materials import finish
from core.palette import BRUSHED_STEEL
from core.primitives import cyl, group, lathe, tube

PITCH = 1.16


def masher():
    root = group('Potato masher')
    steel = finish('Masher steel', BRUSHED_STEEL, .24, .45)
    wire = [(-2.39, 0, 4.65), (-2.39, -2.02, .71), (-2.2, -2*PITCH, .38), (-1.79, -2*PITCH, .2)]
    for i in range(4):
        side = 1 if i%2 == 0 else -1
        for k in range(11):
            a = pi*k/10
            wire.append((side*(1.79+PITCH*.5*sin(a)), PITCH*(i-1.5-.5*cos(a)), .2))
    wire.extend([(1.79, 2*PITCH, .2), (2.2, 2*PITCH, .38), (2.39, 2.02, .71), (2.39, 0, 4.65)])
    tube('Wavy press', wire, .2, steel, root)
    tube('Masher yoke', [(-2.39, 0, 4.5), (-2.39, 0, 5.57), (-2.22, 0, 5.95), (-1.81, 0, 6.26),
                         (0, 0, 6.41), (1.81, 0, 6.26), (2.22, 0, 5.95), (2.39, 0, 5.57),
                         (2.39, 0, 4.5)], .21, steel, root)
    cyl('Masher stem', (0, 0, 7.19), .42, 1.7, steel, .09, root)
    lathe('Masher grip', [(0, 7.55), (.9, 7.55), (1.08, 7.67), (1.11, 8.08), (.96, 8.63),
                          (.88, 10.77), (1.17, 14.49), (1.14, 14.91), (.89, 15.18), (0, 15.26)],
          '#32868d', parent=root)
    cyl('Masher ferrule', (0, 0, 7.59), 1.05, .37, steel, .11, root)
    cyl('Grip inlay', (0, 0, 14.44), 1.18, .23, '#94d6cb', .06, root)
    return root
