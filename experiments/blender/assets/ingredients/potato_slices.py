"""Thin transverse slices of the peeled boiling potato, centred on each cut."""

from math import tau

from assets.ingredients.potato import BOILER
from core.materials import mat
from core.primitives import sections

COUNT = 22
THICKNESS = BOILER.length/COUNT


def potato_slice(index, parent=None, *, flesh='#ffeab0', edge='#e5b763'):
    rings = []
    for i in range(4):
        y = (i/3-.5)*THICKNESS
        t = 1-(index+.5+y/THICKNESS)/COUNT
        ring = []
        for j in range(28):
            x, _, z = BOILER.surface(max(.002, min(.998, t)), j*tau/28)
            ring.append((x, y, z-BOILER.radius))
        rings.append(ring)
    piece = sections('Potato slice', rings, edge, parent, .025)
    piece.data.materials.append(mat(flesh))
    for face in piece.data.polygons[:2]:
        face.material_index = 1
    return piece
