"""Soft striped linen with a double woven border and a turned hem."""

import numpy as np

from core.materials import finish
from core.primitives import mesh

GRID = 64
U, V = np.mgrid[-1:1:complex(GRID+1), -1:1:complex(GRID+1)]


def tea_towel(points):
    n = GRID+1
    faces = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(GRID) for j in range(GRID)]
    towel = mesh('Tea towel', points.reshape(-1, 3), faces, finish('Flax', '#fff1d2', .96), smooth=True)
    towel.data.materials.append(finish('Petrol thread', '#167078', .94))
    towel.data.materials.append(finish('Aqua thread', '#69b7ad', .94))
    for face in towel.data.polygons:
        i, j = divmod(face.index, GRID)
        warp = min(i, GRID-i-1)
        weft = min(j, GRID-j-1)
        if warp in (0, 3, 4, 5, 8) or weft in (0, 3, 4):
            face.material_index = 1
        elif warp in (2, 6, 9) or weft in (2, 5, 7):
            face.material_index = 2
    soft = towel.modifiers.new('Soften wrinkles', 'SUBSURF')
    soft.levels = soft.render_levels = 1
    hem = towel.modifiers.new('Hem', 'SOLIDIFY')
    hem.thickness = .058
    hem.offset = 1
    return towel
