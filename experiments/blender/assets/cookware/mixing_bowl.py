"""Glazed mixing bowl with a level cream insert."""

from math import tau

from core.materials import finish, mat
from core.palette import SOUR_CREAM
from core.primitives import arc, group, lathe, tube
from effects.liquids import liquid

BOWL_INNER = [(2.24, .48), (2.81, .58), (3.36, .86), (3.92, 1.35),
              (4.36, 2.01), (4.7, 2.87), (4.89, 3.54), (5., 4.)]
CREAM_LEVEL = 3.5


def mixing_bowl():
    """Empty prep bowl with a flat foot and a curved interior."""
    bowl = group('Mixing bowl')
    outer = [(0, .13), (1.96, .13), (2.02, .02), (2.1, 0), (2.38, 0), (2.46, .06),
             (2.51, .19), (2.94, .29), (3.58, .61), (4.19, 1.15), (4.66, 1.86),
             (5.02, 2.77), (5.22, 3.47), (5.32, 3.9), (5.3, 3.99), (5.16, 4.05)]
    glaze = finish('Duck egg glaze', '#9ad9d3', .26)
    wall = lathe('Mixing bowl wall', [*outer, *reversed(BOWL_INNER), (0, .48)], glaze, parent=bowl, n=96)
    wall['cavity'] = BOWL_INNER
    wall.data.materials.append(mat('#52928c'))
    for face in wall.data.polygons:
        if 13 <= face.index // 96 <= 15:
            face.material_index = 1
    for r, z, width in ((5.13, 3.16, .075), (5.05, 2.88, .028)):
        tube('Celadon stripe', arc(r, 0, tau, z, 128), width, '#6aa7a1', bowl)
    return bowl


def sour_cream(bowl):
    """Level cream insert with enough surface rings for the whisk folds."""
    surface = [(4.76*i/28, CREAM_LEVEL) for i in range(28, -1, -1)]
    inside = [(r-.01, z+.01) for r, z in BOWL_INNER[:-2]]
    cream = lathe('Sour cream', [(0, .49), *inside, (4.871, 3.53), *surface],
                  finish('Chilled cream', SOUR_CREAM, .3), parent=bowl)
    return liquid(cream)
