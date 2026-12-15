"""Oblate tomatoes with four detachable skin panels and crosscut halves."""

from math import cos, pi, sin, sqrt

from assets.ingredients.peels import skin
from assets.ingredients.tomato_pulp import RED
from core.materials import finish, mat
from core.motion import ease
from core.primitives import ball, group, sections, tube

RADIUS = 3.72
HEIGHT = 5.24
HALF = HEIGHT/2
PITCH = 2*RADIUS/3


def tomato(parent=None, *, peeled=False, scored=True):
    root = group('Fresh tomato', parent=parent)
    root['body'] = root.name
    fruit = ball('Peeled tomato' if peeled else 'Ripe tomato', (0, 0, HALF),
                 (RADIUS, RADIUS, HALF), finish('Blanched pulp' if peeled else 'Tomato',
                                              '#ff7042' if peeled else RED, .34), root)
    for vertex in fruit.data.vertices:
        vertex.co.z -= .088*max(0, vertex.co.z/HALF)**14
    if not peeled and scored:
        for k in range(2):
            cross(root, k)
    return root


def cross(parent, axis):
    points = []
    for i in range(-10, 11):
        a = i*.061
        r = RADIUS*sin(a)
        z = HALF*(1+cos(a))-.088*cos(a)**14
        points.append((r*axis, r*(1-axis), z-.008))
    return tube('Scored cross', points, .083, '#ffb060', parent)


def panel(parent, index, side):
    angle = pi/2*(index+.5)

    def surface(t, s, phase=0.):
        a = pi*(.009+.975*t)
        b = angle+s*(pi/2-.078*(1-ease(t, .11, .26)))
        r = (RADIUS+.051)*sin(a)
        x, y = r*cos(b), r*sin(b)
        z = max(.045, HALF+(HALF+.043)*cos(a)-.088*max(0, cos(a))**14)
        open_up = ease(phase, t*.49, t*.49+.38)
        fold = sin(pi*open_up)
        settle = ease(phase, .85, 1)
        reach = 4.07+7.13*(1-t)+.37*sin(7*t+index)
        dx = side*reach
        dy = 1.94*sin(angle)+.98*cos(angle)+3.6*s*sin(a)+.47*sin(5*t+index)
        # Unzip from the score first, then lay the freed flap down beside the fruit.
        lift = 5.8*fold*(1-t)+1.2*fold
        return (x+(dx-x)*open_up, y+(dy-y)*open_up,
                z+(1.42+.54*s*s+.32*cos(7*t+index)+.13*index-z)*open_up+lift-1.08*settle)

    sheet, uv = skin('Tomato peel', parent, (RED, '#de301e', '#e9381e'), surface, 24, 12)
    return sheet, uv, surface


def cell(parent, row, col):
    """Nine intersecting planar cuts of a cut-face-down hemisphere."""
    rings = []
    for i in range(9):
        y = (row-1.5+.007+.986*i/8)*HEIGHT/3
        radius = RADIUS*sqrt(1-(y/HALF)**2)
        left = max(-radius, (col-1.49)*PITCH)
        right = min(radius, (col-.51)*PITCH)
        if right <= left:
            continue
        arc = []
        for j in range(9):
            x = left+(right-left)*(.005+.99*j/8)
            arc.append((x, y, sqrt(max(0, radius*radius-x*x))))
        rings.append([(arc[0][0], y, 0), *arc, (arc[-1][0], y, 0)])
    die = sections('Tomato dice', rings, '#f8673e', parent, .037)
    die.data.materials.append(mat('#df331b'))
    die.data.materials.append(mat('#ffad58'))
    for p in die.data.polygons:
        if p.index < 2 or (p.index-2) % 11 in (0, 9, 10):
            p.material_index = 2 if (p.index+row+col)%9 == 0 else 1
    return die
