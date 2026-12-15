"""Scarlet globe radishes, with detachable serrated greens and white taproots."""

from math import pi, sin

from core.materials import mat
from core.primitives import box, group, lathe, mesh, tube

RADIUS = 1.58
CROWN = 1.48
SCARLET = '#cf163d'
ROASTED = '#ad3947'


def radish(loc, color=SCARLET, parent=None, *, trimmed=False):
    root = group('Red radish', loc, parent)
    root['body'] = root.name
    profile = [(0, -1.96), (.058, -1.96), (.14, -1.62), (.44, -1.48), (.93, -1.28),
               (1.34, -.91), (1.53, -.49), (RADIUS, 0), (1.53, .59), (1.36, 1.01),
               (.98, 1.33), (.5, CROWN), (0, CROWN)]
    bulb = lathe('Radish skin', profile, color, parent=root, n=40)
    bulb.rotation_euler.x = -pi/2
    bulb.data.materials.append(mat('#fff1da'))
    for p in bulb.data.polygons:
        if p.index < 4*40 or (trimmed and p.index >= 11*40):
            p.material_index = 1
    return root


def greens(parent):
    crown = group('Radish tops', (0, CROWN, 0), parent)
    crown['role'] = 'soft'
    for j in range(3):
        leaf = group('Radish leaf', parent=crown)
        leaf.rotation_euler = (-.19 if j != 1 else -.07, (j-1)*.52, (j-1)*.26)
        length = (7.4, 9.2, 6.37)[j]
        col = ('#57a333', '#388135', '#65ad47')[j]
        stalk = '#afd45d'
        points, faces, midrib = [], [], [(0, 0, 0)]
        for k, width in enumerate((.1, .61, .28, .93, .66, 1.2, .89, 1.1, .74, .11)):
            y = 2.1+(length-2.1)*k/9
            z = .41*sin(k*.54)+.21
            midrib.append((0, y, z))
            for i in (-1, 0, 1):
                points.append((i*width, y+i*i*.17, z+abs(i)*.27+.12*i*sin(k)))
            if k:
                for i in range(3*k-3, 3*k-1):
                    faces.append((i, i+1, i+4, i+3))
        mesh('Radish greens', points, faces, col, parent=leaf, smooth=True)
        tube('Stem', midrib[:2], .119, stalk, leaf)
        tube('Central rib', midrib[1:], .045, stalk, leaf)
    return crown


def diced_radish(parent=None, *, color='#ffe4c7', peel=ROASTED):
    die = box('Roasted radish cube', (0, 0, 0), (1.08, .98, 1.01), color, .13, parent)
    die['role'] = 'soft'
    die.data.materials.append(mat(peel))
    for face in die.data.polygons:
        if face.normal.y < -.9:
            face.material_index = 1
    return die
