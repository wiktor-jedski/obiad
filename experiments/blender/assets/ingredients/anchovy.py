"""Butterflied, cured anchovy fillet with two independently mashable ends."""

from math import cos, sin, sqrt

from core.materials import mat
from core.primitives import sections


def fillet(parent, loc, *, crushed=False, phase=0):
    rings = []
    for i in range(25):
        u = i/24
        width = .64*sqrt(1-(1.85*u-.9)**2)*(1.23-.5*u)
        center = .09*sin(5*u+phase)
        cross = [(-1, 0), (-1, .42), (-.8, .83), (-.48, 1), (-.13, .87), (0, .66),
                 (.13, .87), (.48, 1), (.8, .83), (1, .42), (1, 0)]
        rings.append([(7*u-3.5, center+y*width, h*(.23+.32*width)) for y, h in cross])
    obj = sections('Anchovy fillet', rings, '#aa5340', parent)
    obj.location = loc
    obj['role'] = 'soft'
    for color in ('#e69768', '#71373a', '#c66749'):
        obj.data.materials.append(mat(color))
    for face in obj.data.polygons[2:]:
        row, side = divmod(face.index-2, len(cross))
        face.material_index = 2 if side in (4, 5) else 1 if side in (1, 8) else 3 if row%3 == 0 else 0
    obj.data.shade_smooth()
    obj.shape_key_add(name='Cured')
    for end in (-1, 1):
        mash = obj.shape_key_add(name='Head' if end < 0 else 'Tail')
        for p in mash.data:
            x, y, z = p.co
            weight = min(1., max(0., .5+end*x))
            rough = sin(11*x+phase+8*y)
            p.co = (x+weight*(.11*x+.13*rough+.26),
                    y+weight*(.26*y+.18*sin(8*x+phase)+.12*rough),
                    z*(1+weight*(-.31+.25*rough+.22*cos(10*y))))
        if crushed:
            mash.value = 1
    return obj
