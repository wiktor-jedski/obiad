"""Glazed flat-bottomed bowl for whisking and dipping."""

from math import tau

from core.materials import finish, mat
from core.primitives import arc, group, lathe, tube

FLOOR = .48
RADIUS = 7.12
INTERIOR = [(RADIUS, FLOOR), (7.4, .61), (7.56, .92), (7.87, 2.45)]


def dipping_dish(x=0):
    dish = group('Dipping dish', (x, 0, 0))
    profile = [(0, .14), (5.5, .14), (5.61, 0), (5.96, 0), (6.1, .14), (7.22, .17),
               (7.63, .37), (7.9, .8), (8.22, 2.38), (8.16, 2.52), (8.01, 2.57),
               *reversed(INTERIOR), (0, FLOOR)]
    wall = lathe('Dipping dish wall', profile, finish('Celadon glaze', '#5aada5', .23), parent=dish, n=96)
    wall['cavity'] = INTERIOR
    dish['wall'] = wall.name
    wall.data.materials.append(mat('#bce4d9'))
    for face in wall.data.polygons:
        if face.index >= 11*96:
            face.material_index = 1
    for z, r, bead in ((1.85, 8.105, .055), (2.12, 8.16, .084)):
        tube('Slip band', arc(r, 0, tau, z, 96), bead, '#c0ede1', dish)
    return dish
