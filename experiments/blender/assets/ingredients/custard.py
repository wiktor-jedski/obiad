"""A raw yolk and a shallow egg and milk mixture in the dipping dish."""

from math import cos, sin

from assets.cookware.dipping_dish import FLOOR, RADIUS
from core.materials import finish
from core.primitives import ball, lathe, mesh
from effects.liquids import liquid

COLOR = '#ffd368'
# The raw egg and milk together make about 110 ml in the shallow well.
DEPTH = .65
LEVEL = FLOOR+DEPTH


def custard(parent, color=COLOR):
    # Use vertical sides in local coordinates so the top stays level as bread
    # displaces a little mixture and then absorbs it.
    profile = [(0, 0), (RADIUS, 0), (7.31, .12), (7.44, .36), (7.56, DEPTH), (7.49, DEPTH+.029)]
    surface = [(7.38*i/25, DEPTH) for i in range(25, -1, -1)]
    return liquid(lathe('Egg and milk', [*profile, *surface], finish('Custard', color, .24),
                        (0, 0, FLOOR), parent=parent))


def raw_egg(parent):
    white = liquid(ball('Albumen', (1.21, .5, LEVEL-.15), (3.95, 2.96, .28),
                        finish('Raw white', '#ffedb9', .17), parent, (0, 0, .21)))
    yolk = liquid(ball('Raw yolk', (1.83, .67, LEVEL+.08), (1.84, 1.77, 1.31),
                       finish('Yolk', '#ff9307', .18), parent))
    return white, yolk


def streak(parent, i, color):
    # Taper both ends of a marbled ribbon; longer paths follow the outer loops.
    vertices = []
    for j in range(37):
        u = j/36
        width = (.34+.21*sin(5*u+i))*sin(3.14*u)**.65
        a = (2.58+.49*cos(i))*u
        for side in (-1, 1):
            r = 1.18+.63*i+1.53*u+side*width
            vertices.append((r*cos(a), r*sin(a), 0))
    return liquid(mesh('Custard streak', vertices, [(j, j+1, j+3, j+2) for j in range(0, 72, 2)],
                       color, parent=parent, smooth=True))
