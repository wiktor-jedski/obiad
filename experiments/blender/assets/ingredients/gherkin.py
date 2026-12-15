"""Lengthwise half-rounds of pickled cucumber, skin on the outside only."""

from math import cos, sin, sqrt

from core.materials import mat
from core.primitives import sections

PITCH = .6
RADIUS = 1.5


def stick(index, parent=None):
    rims = []
    for i in range(7):
        y = (index-2)*PITCH+.099*(i-3)
        z = sqrt(RADIUS**2-y*y)
        sides = []
        for j in range(17):
            x = (j-8)/8
            length = 3.28-.31*(y/RADIUS)**6
            h = z*(1-.65*x**10)*(.97+.03*sin(x*12+y)+.02*cos(14*y+3*x))
            sides.append((x*length, y-(index-2)*PITCH, h))
        rims.append([(sides[0][0], sides[0][1], 0), *sides, (sides[-1][0], sides[-1][1], 0)])
    piece = sections('Pickle stick', rims, '#627b25', parent, .018)
    piece.data.materials.append(mat('#d1d764'))
    for face in piece.data.polygons:
        if face.index < 2 or (face.index-2) % len(rims[0]) == len(rims[0])-1:
            face.material_index = 1
    return piece
