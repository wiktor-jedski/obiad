"""Longitudinally striped courgette; cut faces are perpendicular to Y."""

from math import cos, sin, tau

from core.materials import mat
from core.primitives import cyl, group, sections

LENGTH = 16.4
HALF = LENGTH/2
R = 2.48


def _segment(parent, stations, name, *, start=True, end=True):
    n = 48
    rings = []
    for y, r in stations:
        rings.append([(r*cos(i*tau/n), y, r*sin(i*tau/n)) for i in range(n)])
    flesh = sections(name, rings, '#295832', parent)
    flesh.data.materials.append(mat('#477632'))
    flesh.data.materials.append(mat('#ecf3b2'))
    for face in flesh.data.polygons:
        if face.index < 2:
            if (start, end)[face.index]:
                face.material_index = 2
        else:
            face.use_smooth = True
            face.material_index = int((face.index-2)%6 == 1)
    return flesh


def trimmed(parent, *, feeding=False):
    offset = 0 if feeding else HALF
    return _segment(parent, [(offset-y, r) for y, r in
                             ((LENGTH, 2.24), (13, 2.31), (8, R), (5, R), (0, 2.37))], 'Zucchini')


def whole():
    root = group('Whole courgette')
    trimmed(root)
    stem = group('Stem end', parent=root)
    stem['body'] = stem.name
    _segment(stem, [(-9.24, .81), (-8.96, 1.77), (-8.65, 2.08), (-HALF, 2.24)],
             'Stem collar', start=False)
    cyl('Stalk', (0, -9.83, 0), .71, 1.52, '#77913d', .11, stem, (tau/4, 0, 0), n=7)
    tip = group('Blossom end', parent=root)
    tip['body'] = tip.name
    _segment(tip, [(HALF, 2.37), (8.75, 2.18), (9.17, 1.63), (9.46, .74), (9.5, .28)],
             'Blossom cap', end=False)
    return root, stem, tip


def shred(parent, i, loc=(0, 0, 0), *, cheese=False):
    """Curled ribbon; only some of the squash strips carry a green outer edge."""
    length = (1.1 if cheese else 1.51)+.33*sin(i*1.41)
    rings = []
    for j in range(5):
        u = j/2-1
        y = .2*sin(2.4*u+i)
        z = .15*u*u
        rings.append([(length*u, y+dy, z+dz) for dy, dz in
                      ((-.21, -.13), (-.18, .13), (.19, .13), (.21, -.13))])
    color = '#fff1be' if cheese else ('#538335' if i%4 == 0 else '#d3e984')
    strip = sections('Mozzarella shred' if cheese else 'Grated zucchini', rings, color, parent)
    strip.location = loc
    strip['role'] = 'soft'
    strip.data.shade_smooth()
    return strip
