"""Boneless 10 × 10 × 5 cm shoulder, quartered across two continuous grain lines."""

from math import sin

from core.materials import mat
from core.primitives import group, sections

PITCH = 5


def cube(i, parent=None, *, meat='#d6605c', fat='#fff0d6'):
    """The two cut planes meet at the centre. Only the outside edges taper."""
    piece = group('Shoulder cube', parent=parent)
    sx, sy = 2*(i % 2)-1, 2*(i//2)-1
    rims = []
    for j in range(11):
        y = .5*j
        edge = (y/5)**6
        top = 4.93+.064*sin(sy*y*2)-.35*edge
        seam = 2+.35*sin(sy*y)
        outline = [(0, 0), (4.38, 0), (4.93-.3*edge, .39), (5-.25*edge, 2),
                   (4.89-.44*edge, top-.64), (4.5-.47*edge, top-.21), (3.87-.32*edge, top),
                   (seam+.2, top-.07), (seam, top-.14), (seam-.25, top-.06), (0, top-.06)]
        rims.append([(sx*(x-2.5), sy*(y-2.5), z) for x, z in outline])
    cut = sections('Pork shoulder', rims, meat, piece, .1)
    cut.data.materials.append(mat(fat))
    for face in cut.data.polygons:
        if face.index >= 2 and (face.index-2) % len(outline) in (4, 5, 7):
            face.material_index = 1
    return piece
