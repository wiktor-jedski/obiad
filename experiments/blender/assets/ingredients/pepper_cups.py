"""Four-lobed peppers with a through-cut below the shoulder; +Z points toward the stem."""

from math import cos, sin, tau

from core.materials import finish, mat
from core.primitives import ball, group, sections, tube

RIM = 6.48
_BASE = ((.42, .24), (1.36, .12), (1.97, 0), (2.43, 0), (2.77, .23), (2.94, .64),
         (3.04, 1.22), (3.24, 3.6), (3.35, 5.42), (3.38, RIM))
_SHOULDER = ((3.37, 6.97), (3.22, 7.59), (2.92, 8.09), (2.52, 8.38), (2.09, 8.49),
             (1.71, 8.45), (1.29, 8.22), (.87, 7.94), (.47, 7.88))
PROFILE = _BASE + _SHOULDER
_INNER = ((2.78, RIM), (2.73, 5.38), (2.65, 3.6), (2.43, 1.6), (2.24, .93),
          (1.96, .72), (1.42, .74), (.42, .84))
_RED = ('#de3624', '#fa7352', '#ffb17a')
_GOLD = ('#ffbe24', '#ffe15e', '#ffed91')
_ROAST_RED = ('#bf2a16', '#e85936', '#f69551')
_ROAST_GOLD = ('#ef8c0c', '#ffc533', '#ffd362')


def _shell(parent, index, profile, lip, roasted, top=False):
    golden = index in (1, 4, 7)
    palette = (_ROAST_GOLD if golden else _ROAST_RED) if roasted else (_GOLD if golden else _RED)
    skin = finish('Pepper skin', palette[0], .31 if roasted else .37)
    n = 48
    rings = []
    for r, z in profile:
        ring = []
        for i in range(n):
            a = tau*i/n
            radius = r*(1+.075*cos(4*a))
            height = z
            if z > 7:
                height -= .23*(1-cos(4*a))*min(1, z-7)
            elif z < 1.6:
                height += .26*(1-cos(4*a))*(1-z/1.6)*min(1, r/1.5)
            if roasted:
                radius *= 1+.017*sin(11*a+z*2+index)*sin(z*1.7)
            ring.append((radius*cos(a), radius*sin(a), height - (RIM if top else 0)))
        rings.append(ring)
    shell = sections('Saved shoulder' if top else 'Bell pepper', rings, skin, parent)
    shell.data.shade_smooth()
    shell.data.materials.append(mat(palette[1]))
    shell.data.materials.append(mat(palette[2]))
    for face in shell.data.polygons:
        j = (face.index-2)//n
        if face.index < 2:
            face.material_index = int(face.index == int(not top))
        elif j == lip:
            face.material_index = 2
            face.use_smooth = False
        elif (j < lip) == top:
            face.material_index = 1
    return shell


def cup(index, parent=None, *, roasted=False):
    root = group('Pepper cup', parent=parent)
    root['body'] = root.name
    _shell(root, index, _BASE+_INNER, len(_BASE)-1, roasted)
    return root


def cap(index, parent=None, *, roasted=False):
    root = group('Pepper cap', parent=parent)
    root['body'] = root.name
    inside = ((.47, 7.36), (1.54, 7.63), (2.15, 7.7), (2.58, 7.28), (2.78, RIM))
    _shell(root, index, inside+(_BASE[-1],)+_SHOULDER, len(inside)-1, roasted, top=True)
    green = '#635c1e' if roasted else '#44812c'
    for j in range(5):
        a = j*tau/5
        ball('Calyx', (.69*cos(a), .69*sin(a), 1.53), (.65, .34, .21), green, root, (0, -.26, a))
    tube('Stem', [(0, 0, 1.44), (0, 0, 2.37), (.14, 0, 2.94), (.56, .11, 3.6)], .37, green, root)
    ball('Stem tip', (.56, .11, 3.61), (.34, .34, .06), '#c1bf68', root, (0, .54, 0))
    return root


def seeds(parent):
    pith = group('Seed cluster', (0, 0, RIM-1.42), parent)
    pith['role'] = 'soft'
    ball('Pepper core', (0, 0, 0), (1.43, 1.35, 1.38), '#ffefc2', pith)
    for i in range(4):
        a = tau*(i+.5)/4
        ball('Membrane', (1.75*cos(a), 1.75*sin(a), .15), (1.03, .19, .94),
             '#fff6dc', pith, (0, -.32, a))
    for i in range(29):
        a = i*2.39
        lat = (i-14)*.085
        r = 1.42*cos(lat)
        ball('Pepper seed', (r*cos(a), r*sin(a), 1.38*sin(lat)), (.11, .26, .21),
             '#d59a3f' if i%4 else '#ffe177', pith, (.4*i, -lat, a))
    return pith
