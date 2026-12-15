"""A portion of vegetable rice with ground meat, from sample to plate."""

from math import cos, sin, sqrt

from assets.ingredients.broccoli import floret
from assets.ingredients.dice import onion_dice
from assets.ingredients.mince import crumble
from assets.ingredients.red_pepper_dice import red_die
from assets.ingredients.rice import WHITE, rice_surface
from core.primitives import ball, group, lathe


def heaped(parent, *, tasting=False):
    root = group('Rice spoonful', parent=parent)
    root['role'] = 'soft'
    size = (1.51, 1.48, .61) if tasting else (2.43, 1.61, 1.08)
    ball('Scooped grains', (0, 0, -.03), size, WHITE, root)
    for i in range(19 if tasting else 33):
        a, r = i*2.39, sqrt((i+.15)/(19 if tasting else 33))
        x, y = size[0]*r*cos(a), size[1]*r*sin(a)
        z = size[2]*sqrt(1-r*r)
        ball('Carried grain', (x, y, z), (.31, .14, .14), '#fbe8bc' if i%2 else WHITE, root,
             (0, 0, a*.7))
    crumble(root, (-.41, -.17, size[2]+.12), 3)
    red_die(root, (.59, .36, size[2]-.1))
    return root


def serving(parent, index):
    serving = group('Warm rice', (0, 0, .6), parent)
    serving['role'] = 'soft'

    def level(r):
        return 2.43-.033*r*r

    profile = [(0, 0), (8.26, 0), *[(r, level(r)) for r in range(8, -1, -1)]]
    lathe('Rice serving', profile, WHITE, parent=serving)
    rice_surface(serving, 7.98, 677, level)
    for i in range(71):
        r = 7.61*sqrt((i+.5)/71)
        a = i*2.4+.66*index
        x, y = r*cos(a), r*sin(a)
        z = level(r)
        if abs(x+2)<2.64 and abs(y)<2.5:
            continue
        if i%4 == 0:
            piece = red_die(serving, (x, y, z-.04))
        elif i%4 == 1:
            piece = onion_dice(serving)
            piece.location = (x, y, z+.12)
        else:
            piece = crumble(serving, (x, y, z+.25), i)
        piece.rotation_euler.z = a
    for side in (-1, 1):
        crown = floret(serving, side, index*2+side, cooked=False)
        crown.location = (1.4, side*1.52, 1.27)
        crown.rotation_euler.z = -1.02 if side < 0 else .19
    return serving
