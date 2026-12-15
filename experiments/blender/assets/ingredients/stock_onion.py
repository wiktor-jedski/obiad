"""One stock onion quarter with concentric layers on both flat faces."""

from math import cos, pi, sin

from assets.ingredients.board_cuts import _growth_ring
from assets.ingredients.peels import ONION_R
from core.materials import mat
from core.primitives import arc, group, sections, tube


def onion_wedge(sign):
    root = group('Onion wedge')
    rings = []
    for i in range(17):
        a = i*1.548/16
        r = ONION_R*cos(a)
        y = sign*ONION_R*sin(a)
        rings.append([(r*cos(k*pi/32), y, r*sin(k*pi/32)) for k in range(33)])
    flesh = sections('Quartered onion', rings, '#fbefca', root)
    flesh.data.materials.append(mat('#fff9dc'))
    for face in flesh.data.polygons:
        if face.index == 0 or (face.index-2)%33 == 32:
            face.material_index = 1
    for r in (1.13, 1.94, 2.63, 3.14):
        _growth_ring(root, 'Growth ring', r, .052, sign*.044, '#c6a567')
        tube('Onion layer', arc(r, 0, sign*pi, .052), .052, '#c6a567', root)
    return root
