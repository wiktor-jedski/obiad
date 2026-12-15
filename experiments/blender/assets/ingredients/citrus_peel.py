"""Wide citrus peel with a shallow curl and a sliver of white pith."""

from math import sin

from core.materials import mat
from core.primitives import sections


def lemon_strip(parent):
    rings = []
    for i in range(17):
        u = i/16
        y = 6.46*(u-.5)
        z = .17+.32*(2*u-1)**2+.21*sin(7*u)
        w = .71-.37*(2*u-1)**6
        x = .35*sin(4*u)
        rings.append([(x-w, y, z-.04), (x, y, z-.11), (x+w, y, z-.04),
                      (x+w, y, z+.15), (x, y, z+.1), (x-w, y, z+.15)])
    peel = sections('Lemon peel', rings, '#ffdc16', parent, .064)
    peel.data.materials.append(mat('#fff3bc'))
    for face in peel.data.polygons:
        if face.index < 2 or (face.index-2)%6 in (0, 1, 2, 5):
            face.material_index = 1
    peel['role'] = 'soft'
    return peel
