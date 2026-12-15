"""Shell-on crustaceans for stock, curled peeled shrimp and whole langoustines."""

from math import cos, pi, sin, tau

from core.materials import mat
from core.palette import INK
from core.primitives import ball, cutout, group, sections, tube

CORAL = '#e35129'
SHELL = '#ff9960'
RAW = '#c9bbb0'
PEARL = '#ffe1bd'


def _claw(root, x, y, angle, color):
    pincer = group('Pincer', (x, y, .64), root)
    pincer.rotation_euler.z = angle
    outline = [(-.56, 0), (-.12, -.46), (.78, -.55), (2.24, -.22), (2.76, .07),
               (.79, -.09), (.94, .08), (2.41, .47), (.68, .59), (0, .52)]
    cutout('Shell claw', outline, -.42, .42, color, pincer, .17)


def crab():
    root = group('Stock crab')
    ball('Crab shell', (0, 0, 1.46), (3.4, 2.64, 1.46), CORAL, root)
    for side in (-1, 1):
        for j in range(3):
            y = .2-1.08*j
            tube('Crab leg', [(1.74*side, y, .87), (3.84*side, y-.26, 1.5),
                              (4.62*side, y-1.61, .22)], .22, SHELL, root)
        tube('Elbow', [(2*side, .94, .93), (4.49*side, 1.02, .87),
                       (3.78*side, 2.81, .7)], .45, CORAL, root)
        _claw(root, 3.78*side, 2.81, pi/2+side*1.04, CORAL)
        ball('Crab eye', (1.45*side, 2.23, 1.84), (.27,)*3, INK, root)
        for k in range(3):
            ball('Freckle', (side*(1.71-.37*k), .68*k-.91, 2.62+.1*k),
                 (.34, .18, .07), SHELL, root)
    return root


def shrimp_head(parent=None, loc=(0, 0, 0), color=CORAL):
    root = group('Shrimp head', loc, parent)
    rings = [[(x, r*cos(j*tau/20), 1.03+.87*r*sin(j*tau/20)) for j in range(20)]
             for x, r in ((-2.27, .93), (-1.88, 1.11), (-.57, 1.18), (1.39, .87), (2.01, .4), (2.5, .04))]
    sections('Shrimp carapace', rings, color, root, .09)
    for sign in (-1, 1):
        ball('Eye', (1.18, sign*.63, 1.54), (.24,)*3, '#332c31', root)
        tube('Feelers', [(1.59, sign*.46, 1.31), (2.74, sign*.78, 1.32), (3.75, sign*.98, .42)],
             .057, SHELL, root)
        for j in range(4):
            x = -.14-.47*j
            tube('Shrimp leg', [(x, sign*.83, .78), (x+.41, sign*1.34, .17),
                                (x+.83, sign*1.28, .09)], .087, SHELL, root)
    return root


def langoustine(shell=CORAL):
    """The centreline is X, tip to tail about 17 cm. Roll around z=1.03."""
    root = group('Langoustine')
    shrimp_head(root, (.81, 0, 0), shell)
    for side in (-1, 1):
        tube('Langoustine arm', [(.36, .86*side, .7), (2.69, 1.67*side, .61),
                                (5.92, 1.12*side, .69)], .24, shell, root)
        _claw(root, 5.85, side*1.12, .09*side, shell)
        ball('Tail fan', (-7.29, .45*side, .33), (1.21, .5, .21), shell, root, (0, 0, -.33*side))
    for i in range(6):
        r = 1.08-.09*i
        ball('Lobster tail', (-1.86-i*.92, 0, r*.88), (.79, r, r*.88),
             shell if i%2 == 0 else SHELL, root)
    return root


def prawn(color=PEARL, stripe=SHELL):
    """Segmented, peeled C-shaped shrimp, open at the right and resting flat."""
    rings = []
    for i in range(43):
        t = i/42
        a = .71+4.94*t
        radius = (.94-.51*t**2)*(1-.18*abs(cos(7*pi*t))**8)
        rings.append([((1.33+radius*cos(j*pi/8))*cos(a), (1.33+radius*cos(j*pi/8))*sin(a),
                       radius*(1+sin(j*pi/8))) for j in range(16)])
    shrimp = sections('Peeled prawn', rings, color, None)
    shrimp.data.shade_smooth()
    shrimp.data.materials.append(mat(stripe))
    for p in shrimp.data.polygons:
        if p.index >= 2 and (p.index-2)//16%6 in (0, 5):
            p.material_index = 1
    return shrimp
