"""A tapered breast edge, and the same diced breast with a changing spice coat."""

from math import cos, sin

from assets.ingredients.dicing_grid import FRESH, dice
from core.materials import mat, tint
from core.primitives import sections

RAW = (FRESH, '#ffb9aa')
COATED = ('#d88132', '#efa64f')
BROWNED = ('#ac4e18', '#e88b34')


def tendon():
    rings = []
    for i in range(25):
        x = i*.35-4.2
        width = .84-.4*(x/4.2)**4+.12*sin(x*2)
        top = .74+.16*cos(x*1.6)-.27*(x/4.2)**4
        rings.append([(x, y, z) for y, z in ((0, 0), (-.8*width, 0), (-width, top*.4),
                                              (-.55*width, top), (0, top-.04))])
    trim = sections('Breast trimming', rings, '#fff2d6', None, .06)
    trim.data.materials.append(mat('#f8cbae'))
    for p in trim.data.polygons:
        if p.index%5 == 0:
            p.material_index = 1
    return trim


def coat(begin, end, first, last):
    return [tint(b, [(first, a), (last, b)]) for a, b in zip(begin, end, strict=True)]


def cube(parent, i, colors=RAW):
    return dice(parent, 2+i%4, 1+i//4%2, 8, 4, 1.5, chicken=True, colors=colors)
