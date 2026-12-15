"""Whole soup legs with a skin flap, paired knuckle and detachable fat seam."""

from math import cos, pi, sin, tau

from assets.ingredients.peels import skin
from assets.ingredients.poached_chicken import BONE, MEAT, SKIN
from core.materials import tint
from core.primitives import ball, group, sections, tube

# Longitudinal samples carry the bone from the thick end to the ankle.
STATIONS = ((-6.2, .62), (-5.85, 1.53), (-5, 2.12), (-3.82, 2.24), (-2.4, 2.24),
            (-.81, 1.97), (.43, 1.63), (1.76, 1.12), (3.3, .81), (4.8, .74), (5.14, .56))
HEIGHT = 4.48


def leg_bone(parent):
    root = group('Leg bone', parent=parent)
    tube('Shin', [(-5.4, 0, 0), (-1, 0, .04), (3.7, 0, -.07), (5.55, 0, 0)], .42, BONE, root)
    for side in (-1, 1):
        for x, r in ((-5.31, .75), (5.66, .64)):
            ball('Knuckle', (x, side*.37, 0), (r+.06, r*.75, r), BONE, root)
    return root


def leg_skin(parent, color):
    def position(t, s):
        i = min(int(t*10), 9)
        u = t*10-i
        x, r = STATIONS[i]
        x1, r1 = STATIONS[i+1]
        radius = r+(r1-r)*u
        a = s*pi*.92
        return x+(x1-x)*u, (radius+.024)*sin(a), HEIGHT/2+(radius+.024)*cos(a)
    sheet, uv = skin('Chicken skin', parent, (color, color, color), position, rows=30, columns=16)
    return sheet, uv


def drumstick(parent=None, *, cooked=False, boiling=False):
    leg = group('Chicken drumstick', parent=parent)
    leg['body'] = leg.name
    pink, golden = '#eda08b', '#e4b686'
    meat = tint(pink, [(70, pink), (102, golden)]) if boiling else golden if cooked else pink
    cover = tint(SKIN, [(70, '#ffccb0'), (102, SKIN)]) if boiling else SKIN if cooked else '#ffccb0'
    rings = [[(x, r*sin(a), HEIGHT/2+r*cos(a)) for a in (j*tau/32 for j in range(32))]
             for x, r in STATIONS]
    flesh = sections('Drumstick meat', rings, meat, leg)
    flesh.data.shade_smooth()
    bone = leg_bone(leg)
    bone.location.z = HEIGHT/2
    sheet, uv = leg_skin(leg, cover)
    for index in range(3):
        a = -.63+index*.47
        pts = [(x, (r+.065)*sin(a+.09*sin(x)), HEIGHT/2+(r+.065)*cos(a+.09*sin(x)))
               for x, r in STATIONS[1:9]]
        tube('Skin fold', pts, .042, MEAT[index], sheet)
    return leg, flesh, bone, sheet, uv


def excess_fat(parent=None):
    seam = group('Excess fat', parent=parent)
    seam['body'] = seam.name
    rings = []
    for i, d in enumerate((.33, .71, 1.04, .82, .96, .52, .32)):
        x = -5.44+i*.66
        rings.append([(x, -2.29-d*v, .05+d*z) for v, z in
                      ((0, 0), (.74, 0), (1.25, .48), (1.31, 1.41), (.74, 2.11), (0, 2.46))])
    sections('Fat seam', rings, '#ffda87', seam, .11)
    return seam
