"""Trimmed pork tenderloin and its individual cross-grain dice."""

from math import sin

from core.materials import mat, tint
from core.primitives import sections

PITCH = 3.04
HEIGHT = 3.57
PINK = '#e98176'
SEARED = '#ad5429'


def fillet(parent, lengths=5, lanes=3, *, color=PINK, index=0, browning=None):
    # Base origin; subdivide the broad faces to carry narrow marbling.
    raw = color == PINK
    h = HEIGHT if raw else PITCH
    a, b = PITCH*lengths/2, PITCH*lanes/2
    flesh = tint(PINK, ((browning, PINK), (browning+24, SEARED))) if browning else color
    seam = tint('#ffceaf', ((browning, '#ffceaf'), (browning+24, '#d68449'))) if browning else (
        '#ffceaf' if raw else '#d68449')
    rings = []
    for i in range(4*lengths+1):
        x = i*PITCH/4-a
        vein = min(b-.63, .51+.18*sin(2.6*x+index))
        rim = [(-b+.35, 0), (b-.34, 0), (b, .45), (b, h-.61), (b-.36, h-.14),
               (vein+.18, h-.045), (vein, h-.03), (0, h), (-b+.61, h-.05),
               (-b, h-.39), (-b, .54)]
        rings.append([(x, y, z) for y, z in rim])
    cut = lengths == lanes == 1
    part = sections('Pork cube' if cut else 'Pork fillet', rings, flesh, parent, .19 if cut else .11)
    part.data.materials.append(mat(seam))
    for face in part.data.polygons[2:]:
        if (face.index-2)%len(rim) == 5:
            face.material_index = 1
    return part
