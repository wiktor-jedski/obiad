"""Boneless centre-cut loin with a removable edge and a worked, thinner shape."""

from math import cos, sin, sqrt

from assets.ingredients.pork_fillet import PINK
from core.materials import mat, tint
from core.primitives import group, sections

HEIGHT = 3.5
THIN = 2.04
SEAM = -2.91


def _profile(index, flat):
    height = THIN if flat else HEIGHT
    for j in range(33):
        u = j/16-1
        x = u*(4.6 if flat else 3.99)
        arc = sqrt(1-.99*u**4)
        ripple = (.075*sin(2*x+index)+.16*cos(x-index))*arc
        back = (4.72 if flat else 3.74)*arc+ripple
        front = (-4.65*arc if flat else max(SEAM, -3.72*arc))-.05*ripple*flat
        ripple *= 1-u**4
        middle = -.41*arc+.15*sin(index+x)
        vein = 1.31*arc+.17*sin(index-2*x)
        rim = [(front+.19, 0), (back-.27, 0), (back, .28), (back, height-.38),
               (back-.16, height-.13), (back-.39, height-.04), (vein+.17, height),
               (vein, height-.032), (middle, height), (front+.73*arc, height-.04),
               (front+.55*arc, height-.075), (front+.14, height-.15),
               (front, height-.42), (front, .22)]
        yield [(x, y, z) for y, z in rim]


def cutlet(i, parent=None, *, flat=True, cooked=False, baking=False):
    root = group(f'Cutlet {i+1}', parent=parent)
    root['body'] = root.name

    def shade(raw, roast):
        if baking:
            return tint(raw, ((38, raw), (67, roast)))
        return mat(roast if cooked else raw)

    flesh = sections('Boneless pork', list(_profile(i, flat)), shade(PINK, '#bd6b39'), root, .091)
    flesh.data.materials.append(shade('#ffe5c7', '#eea751'))
    flesh.data.materials.append(shade('#c75b57', '#944123'))
    for p in flesh.data.polygons:
        part = (p.index-2)%14
        if part in (4, 6, 9):
            p.material_index = 1
        elif part in (2, 11, 12):
            p.material_index = 2
    return root


def compressed(meat, i):
    flesh, = meat.children
    flesh.shape_key_add(name='Unworked')
    key = flesh.shape_key_add(name='Pounded')
    for point, co in zip(key.data, (v for ring in _profile(i, True) for v in ring), strict=True):
        point.co = co
    return key


def edge_fat(i):
    rings = []
    for j in range(19):
        u = j/9-1
        d = (.93+.11*sin(i+8*u))*(1-.83*u**4)
        h = HEIGHT-.23-.18*u*u
        rings.append([(3.12*u, SEAM+y, z) for y, z in
                      ((0, .22), (-.18*d, .03), (-.77*d, .19), (-d, .64),
                       (-d, h-.47), (-.73*d, h), (0, h))])
    fat = sections('Fat trimming', rings, '#fff0d8', None, .093)
    fat.data.materials.append(mat('#ecb59b'))
    for face in fat.data.polygons[2:]:
        if (face.index-2)%7 == 4:
            face.material_index = 1
    return fat
