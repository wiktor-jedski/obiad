"""A dressed bird with paired breasts, folded wings and tapered drumsticks."""

from math import cos, pi, sin, tau

from core.materials import tint
from core.primitives import ball, group, sections, tube

SKIN = '#f4cd94'
MEAT = ('#ffe7c0', '#f4cba0', '#eab985', '#ffedca')
BONE = '#fff6db'
# Longitudinal stations: y, half breadth, keel height, back height.
BODY = ((-5.22, 1.53, 4.33, 1.47), (-4.78, 2.71, 5.09, .66), (-3.58, 3.43, 6.51, .1),
        (-1.35, 4.37, 7.91, 0), (1.1, 4.96, 8.64, 0), (3.13, 4.54, 8.42, .24),
        (4.78, 3.66, 7.37, .88), (5.83, 2.36, 5.88, 1.74), (6.14, 1.1, 4.68, 2.54))


def _skin(name, root, rings, color):
    obj = sections(name, rings, color, root)
    obj.data.shade_smooth()
    return obj


def chicken(parent, *, cooking=False):
    body = group('Whole chicken', parent=parent)
    skin = tint(SKIN, [(23, '#ed9f8b'), (78, SKIN)]) if cooking else SKIN
    gold = tint(SKIN, [(23, '#df8c7c'), (78, '#eab879')]) if cooking else '#eab879'
    for side in (-1, 1):
        half = group('Chicken side', parent=body)
        half['body'] = half.name
        rings = []
        for y, w, top, base in BODY:
            ring = []
            for i in range(19):
                a = pi*i/18
                z = base+(top-base)*(.5-.5*cos(a))-.24*max(0, -cos(a))**18
                ring.append((side*w*sin(a), y, z))
            rings.append(ring)
        _skin('Breast', half, rings, skin)
        # The folded wing wraps down the side and back under its leading joint.
        ball('Wing joint', (side*4.68, 2.69, 3.58), (1.54, 2.71, 1.7), gold, half,
             (.09, 0, side*.27))
        ball('Wing tip', (side*5.31, 1.76, 4.46), (.82, 2.61, .84), skin, half,
             (-.36, 0, -side*.18))
        ball('Thigh', (side*3.89, -2.13, 2.95), (2.54, 2.8, 2.69), gold, half)
        leg = []
        for x, y, z, radius in ((1.38, -7.01, 5.92, .57), (1.66, -6.73, 5.79, .75),
                                (2.12, -6.1, 5.62, .68), (3.2, -4.83, 5.28, 1.14),
                                (3.96, -3.64, 4.94, 1.84), (4.2, -2.43, 4.7, 2.01),
                                (4.09, -1.15, 4.3, 1.63), (4, -.44, 3.95, .6)):
            leg.append([(side*(x+radius*cos(a)), y-.37*radius*cos(a), z+radius*sin(a))
                        for a in (i*tau/24 for i in range(24))])
        _skin('Drumstick', half, leg, skin)
        ball('Ankle', (side*1.35, -7, 5.88), (.52, .65, .56), BONE, half)
        for offset in (-.22, .22):
            ball('Knuckle', (side*1.1+offset, -7.38, 6.07), (.39, .44, .4), BONE, half)
    return body


def carcass(parent):
    """Exposed central keel and curved ribs, seated on the board."""
    bones = group('Stripped bones', parent=parent)
    ball('Backbone', (0, .4, .44), (.53, 5.32, .44), '#e2bb90', bones)
    for side in (-1, 1):
        for i in range(6):
            y = -2.9+1.23*i
            w = 2.84-.18*abs(3-i)
            tube('Rib', [(side*w*sin(a), y-.42*sin(a), .38+1.47*(1-cos(a)))
                         for a in (j*.19 for j in range(15))], .18, BONE, bones)
        tube('Leg bone', [(side*.34, -2, .46), (side*2.35, -4.25, .46),
                          (side*1.15, -7.29, .46)], .31, BONE, bones)
        for x, y in ((2.35, -4.25), (1.15, -7.29)):
            ball('Joint', (side*x, y, .49), (.57, .6, .49), BONE, bones)
    return bones


def shred(parent, loc, index, *, length=3.55, width=.97, color=None):
    """A short, irregular strip with lengthwise grain and a frayed end."""
    rings = []
    for k, fraction in enumerate((.15, .81, 1, .84, .56, .12)):
        x = length*(k/5-.5)
        w = width*fraction*(.46+.05*sin(index+k))
        y = .19*width*sin(3*index+.94*k)
        rings.append([(x, y+w*cos(a), w*(.76+.76*sin(a))) for a in (j*tau/8 for j in range(8))])
    strip = _skin('Pulled chicken', parent, rings, color or MEAT[index%len(MEAT)])
    strip.location = loc
    if index%3 == 0:
        points = [ring[2] for ring in rings]
        points[-1] = (length*.53, .2*width, .27*width)
        tube('Fibre', points, width*.047, '#fff1cf', strip)
    return strip
