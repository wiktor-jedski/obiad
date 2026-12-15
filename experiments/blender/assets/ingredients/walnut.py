"""Shelled walnut halves with furrowed lobes and a pale fracture face."""

from math import cos, sqrt

from core.materials import mat
from core.primitives import sections


def walnut_piece(i, sx=1, sy=1):
    """One of four pieces interlocking at the centre of a kernel."""
    rings = []
    for j in range(24):
        u = j/23
        r = sqrt(1-.992*u*u)*(.91+.14*cos(14*u+i*.61)-.12*cos(u*34))
        x = sx*(.017+u*1.56)
        mid = .53+.06*cos(i+4*u)
        rings.append([(x, sy*(mid+w*r), .496+h*r) for w, h in (
            (-.41, -.32), (-.18, -.39), (.26, -.37), (.43, -.15), (.48, .16),
            (.34, .41), (.13, .46), (.06, .23), (-.06, .29), (-.12, .43),
            (-.27, .39), (-.4, .2), (-.32, .03), (-.43, -.11),
        )])
    piece = sections('Walnut kernel', rings, ('#cc8a47', '#d99956', '#c5813e')[i%3], None, .039)
    piece.data.materials.append(mat('#ffe0a2'))
    piece.data.materials.append(mat('#995225'))
    for face in piece.data.polygons:
        if face.index == 0:
            face.material_index = 1
        elif face.index > 1 and (face.index-2)%14 in (7, 11):
            face.material_index = 2
    return piece
