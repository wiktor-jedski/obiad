"""Peeled plum tomatoes from a tin, quartered and crosscut with the seed gel intact."""

from math import cos, pi, sin, sqrt

from core.materials import mat
from core.primitives import ball, group, sections

PITCH = 1.64
JUICE, LEVEL = '#c52811', 8.67


def plum_piece(index, side, parent=None):
    root = group('Plum tomato', parent=parent)
    root['body'] = root.name
    rings = []
    for j in range(5):
        y = PITCH*(j/4-.5)*.98
        u = (index-2+y/PITCH)/2.51
        radius = 2.57*sqrt(1-u**4)*(1+.12*u)
        arc = [(side*(.014+radius*cos(k*pi/24)), y, radius*sin(k*pi/24)) for k in range(13)]
        rings.append([(side*.014, y, 0), *arc])
    fruit = sections('Peeled tomato', rings, '#dc351c', root, .049)
    fruit.data.materials.append(mat('#ff6137'))
    for face in fruit.data.polygons:
        if face.index < 2 or (face.index-2) % 14 in (0, 13):
            face.material_index = 1
    _, y, r = rings[0][-1]
    ball('Seed gel', (side*r*.4, y, r*.4), (r*.22, .017, r*.34), JUICE, root, (0, side*.73, 0))
    for k in (-1, 1):
        ball('Tomato pip', (side*r*(.43+.12*k), y-.013, r*(.43-.12*k)),
             (r*.086, .022, r*.049), '#ffbf67', root, (0, -.62*side, 0))
    return root
