"""Juice vesicles, albedo and separated radial wedges of citrus fruit."""

from math import cos, pi, sin, sqrt

from core.materials import mat
from core.primitives import cyl, group, lathe, sections, tube

RADIUS = 3.26
WIDTH = RADIUS*2/5


def orange_bite(i, parent=None):
    root = group('Orange quarter slice', (0, (i-2)*WIDTH, 0), parent)
    root['body'] = root.name
    for n in range(3):
        rows = []
        for k in range(10):
            dy = (k/9-.5)*(WIDTH-.018)
            r = sqrt(RADIUS**2-(root.location.y+dy)**2)
            arc = [(r*cos(a), dy, r*sin(a)) for a in
                   (pi/6*(n+.008+.984*j/6) for j in range(7))]
            rows.append([(.04*cos((n+.5)*pi/6), dy, .04*sin((n+.5)*pi/6)), *arc])
        flesh = sections('Orange flesh', rows, ('#ff8722', '#ff9d20', '#fb7917')[n], root, .025)
        flesh.data.materials.append(mat('#ffcf7e'))
        flesh.data.materials.append(mat('#ffe3a3'))
        for face in flesh.data.polygons[2:]:
            face.material_index = 2 if (face.index-2)%8 in (0, 7) else 1
    return root


def lemon_half():
    half = group('Lemon half')
    half['role'] = 'soft'
    profile = [(0, 0), *((3.25*cos(k*pi/32), 3.67*sin(k*pi/32)) for k in range(16)), (0, 3.88)]
    lathe('Lemon rind', profile, '#ffcb13', parent=half)
    cyl('Lemon pith', (0, 0, 0), 3.02, .11, '#fff3bb', .048, half)
    cyl('Lemon pulp', (0, 0, -.048), 2.71, .103, '#ffdc54', .045, half)
    for i in range(10):
        a = i*pi/5
        tube('Lemon septum', [(0, 0, -.1), (2.76*cos(a), 2.76*sin(a), -.1)], .068, '#fff3bb', half)
    return half
