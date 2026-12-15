"""A 25 cm gilt-head on its side. The belly incision faces the cook."""

from itertools import pairwise
from math import cos, pi, sin, sqrt

from core.materials import finish, mat, tint
from core.motion import ease
from core.primitives import ball, cutout, group, sections, tube

# Longitudinal stations: x, transverse radius and half thickness. The broad
# middle rests on z=0. Its ventral incision folds down to a shelf at z=1.76.
STATIONS = ((-12.5, .28, .36), (-12, 1, .77), (-10.5, 2.45, 1.4), (-8.5, 3.64, 1.89),
            (-6, 4.35, 2.14), (-5.5, 4.5, 2.2), (-.5, 4.5, 2.2), (1.5, 4.16, 2.06),
            (4, 3.11, 1.67), (6.6, 1.61, .94), (8, 1.05, .6), (8.85, 1.14, .44))


def radii(x):
    for (a, r, h), (b, s, k) in pairwise(STATIONS):
        if x <= b:
            t = (x-a)/(b-a)
            return r+(s-r)*t, h+(k-h)*t
    return STATIONS[-1][1:]


def _opening(x, y):
    taper = ((x+2.18)/3.52)**4
    along = ease(x, -6.5, -5.5)-ease(x, 1, 2.5)
    if not along:
        return 0
    return along*(1-ease(abs(y+2.76)+.32*taper, .77, 1.24))


def surface(x, y):
    r, h = radii(x)
    outer = 2.2+h*sqrt(max(0, 1-(y/r)**2))
    return outer+(1.76-outer)*_opening(x, y)


def roast(raw, brown, state):
    if state == 'baking':
        return tint(raw, [(43, raw), (66, brown)])
    return mat(brown if state == 'baked' else raw)


def _skin(root, state):
    rings = []
    for i in range(87):
        x = min(8.85, -12.5+.25*i)
        r, h = radii(x)
        # Sample the same number of meridians at each station. Cluster several
        # around each lip only where the incision opens.
        if not -6.5 <= x <= 2.5:
            ys = [-r*cos(j*pi/38) for j in range(39)]
        else:
            ys = sorted([-r*cos(j*pi/32) for j in range(33)] +
                        [y*r/4.5 if r < 4.1 else y for y in (-4.09, -3.83, -3.58, -1.95, -1.71, -1.47)])
        rings.append([(x, y, surface(x, y)) for y in ys] +
                     [(x, r*cos(j*pi/20), 2.2-h*sin(j*pi/20)) for j in range(1, 20)])
    shades = [('#b3c2c0', '#ce873c'), ('#dae0ce', '#efbb69'), ('#6a9299', '#a65429'),
              ('#385964', '#653521'), ('#cb7770', '#edb585'), ('#863e40', '#a55233'),
              ('#98b1b1', '#bd7234')]
    skin = sections('Bream flank', rings, roast(*shades[0], state).copy(), root)
    skin.data.shade_smooth()
    for pair in shades[1:]:
        skin.data.materials.append(roast(*pair, state).copy())
    for material in skin.data.materials:
        shader = material.node_tree.nodes['Principled BSDF']
        shader.inputs['Roughness'].default_value = .43 if state == 'dry' else .23
        shader.inputs['Metallic'].default_value = .29 if state not in ('baked', 'baking') else .09
    for face in skin.data.polygons:
        x, y, z = face.center
        u = y/radii(x)[0]
        if z > 1.7 and _opening(x, y) > .12:
            face.material_index = 5 if z < 2 else 4
        elif u > .72:
            face.material_index = 3
        elif u > .36:
            face.material_index = 2
        elif u < -.34:
            face.material_index = 1
        elif x > -6.7 and (int(x*2)+int(y*4))%4 == 0:
            face.material_index = 6
    return skin


def bream(parent=None, *, state='dry'):
    root = group('Gilthead', parent=parent)
    root['body'] = root.name
    _skin(root, state)
    dark = roast('#304d57', '#663624', state)
    ray = roast('#8c9c94', '#d79959', state)
    fin = roast('#566e73', '#924825', state)
    tail = [(7.89, -.84), (9.1, -1.38), (11.94, -3.34), (12.52, -3.46),
            (11.7, -1.75), (10.62, 0), (11.72, 1.79), (12.5, 3.56), (11.8, 3.4),
            (9.24, 1.51), (7.89, .82)]
    cutout('Forked caudal fin', tail, 2.04, 2.36, fin, root, .105)
    for sign in (-1, 1):
        for i in range(6):
            tube('Caudal ray', [(8.47, sign*(.17+.13*i), 2.36),
                                (10.5+.34*i, sign*(.13+.59*i), 2.36)], .039, ray, root)
    dorsal = [(-2.44, 4.15), (-1.84, 5.62), (-.6, 5.24), (1.32, 4.96), (3.4, 4.1),
              (5.82, 2.33), (4.72, 2.45), (.41, 3.73)]
    cutout('Dorsal fin', dorsal, 2.07, 2.33, dark, root, .09)
    for i in range(10):
        x = -2.25+i*.64
        tube('Dorsal ray', [(x, radii(x)[0]-.09, 2.32), (x+.5, radii(x+.5)[0]+.76, 2.32)], .045, ray, root)
    cutout('Anal fin', [(2.5, -3.46), (4.83, -3.55), (6.4, -1.63), (4.3, -2.44)],
           2.09, 2.31, fin, root, .08)
    for i in range(2):
        points = []
        for j in range(23):
            y = -3.2+j*.29
            x = -6.85-.108*(y+.22)**2-.22*i
            points.append((x, y, surface(x, y)))
        tube('Gill cover', points, .094, dark if not i else ray, root)
    ball('Gill spot', (-7.68, 2.39, surface(-7.68, 2.39)), (.55, .81, .15), dark, root, (-.38, -.14, .4))
    tube('Jaw', [(x, y, surface(x, y)) for x, y in ((-12.47, -.11), (-11.81, -.56), (-11.13, -.81),
                                                      (-10.67, -1.21))], .097, dark, root)
    gold = finish('Golden brow', '#ebb137', .32, .33)
    tube('Gold blaze', [(x, y, surface(x, y)) for x, y in ((-10.32, 2.5), (-10.55, 2.01),
                                                             (-10.69, 1.43), (-10.86, .73))], .22, gold, root)
    eye = group('Eye socket', (-9.8, 1.14, surface(-9.8, 1.14)-.05), root)
    eye.rotation_euler = (-.23, -.28, 0)
    ball('Orbit', (0, 0, 0), (.91, .9, .34), dark, eye)
    ball('Iris', (0, 0, .13), (.76, .75, .32), gold, eye)
    ball('Bream eye', (-.12, 0, .28), (.52, .55, .28), roast('#122434', '#b8af98', state), eye)
    ball('Catchlight', (-.23, .18, .53), (.119, .119, .052), '#fffbed', eye)
    return root
