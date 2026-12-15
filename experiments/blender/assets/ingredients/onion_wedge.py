"""One eighth of a sweet onion, lying flat on its radial cut face."""

from math import cos, pi, sin

from assets.ingredients.peels import ONION_R
from core.materials import mat
from core.primitives import group, sections


def wedge(parent=None, loc=(0, 0, 0)):
    """The cut spine follows the X axis from the root to the neck."""
    piece = group('Onion wedge', loc, parent)
    rows = []
    for i in range(25):
        a = pi*(.01+.98*i/24)
        x, r = -ONION_R*cos(a), ONION_R*sin(a)
        rows.append([(x, 0, 0), *((x, r*cos(j*pi/48), r*sin(j*pi/48)) for j in range(13))])
    flesh = sections('Onion segment', rows, '#fbefca', piece, .032)
    flesh.data.materials.append(mat('#fffceb'))
    for p in flesh.data.polygons:
        if p.index < 2 or (p.index-2) % 14 in (0, 13):
            p.material_index = 1
    for a in (0, pi/4):
        for r in (1.43, 2.45, 3.01):
            rings = []
            for i in range(23):
                k = pi*(.03+.94*i/22)
                rings.append([(-s*cos(k), s*sin(k)*cos(a)-d*sin(a), s*sin(k)*sin(a)+d*cos(a))
                              for s, d in ((r, -.005), (r+.09, -.005), (r+.09, .005), (r, .005))])
            sections('Onion layer', rings, '#ceb888', piece)
    return piece
