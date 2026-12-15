"""Blue mussels with pearly lips, hinged upper valves and orange flesh."""

from math import cos, sin, tau

from core.materials import finish, mat
from core.primitives import ball, group, sections, tube

HEIGHT = .94
HINGE = 1.42
OPEN = 1.18


def _valve(parent, sign):
    rings = []
    for r, h in ((.04, .94), (.44, .85), (.77, .61), (.94, .33), (1, .06),
                 (.98, 0), (.88, 0), (.76, .28), (.46, .54), (.06, .68)):
        ring = []
        for j in range(40):
            a = tau*j/40
            x = 3.21*r*cos(a)
            y = 1.39*r*sin(a)*(1+.29*r*cos(a))
            ring.append((x, y, sign*h))
        rings.append(ring)
    shell = sections('Mussel valve', rings, finish('Blue-black shell', '#192338', .26), parent)
    shell.data.shade_smooth()
    for color in ('#42597b', '#ede1c5', '#b0bacc'):
        shell.data.materials.append(mat(color))
    for face in shell.data.polygons:
        row = (face.index-2)//40
        face.material_index = 3 if face.index == 1 or row > 5 else 2 if row == 5 else int(row in (2, 4))
    return shell


def mussel(*, angle=0, cooked=False):
    root = group('Mussel')
    _valve(root, -1)
    upper = group('Hinge', (0, HINGE, 0), root)
    _valve(upper, 1).location.y = -HINGE
    upper.rotation_euler.x = -angle
    if cooked:
        ball('Mussel meat', (.51, -.06, -.13), (1.78, .82, .58), '#f59734', root)
        tube('Mantle', [(.51+1.67*cos(t), .78*sin(t), .05) for t in (tau*j/32 for j in range(33))],
             .15, '#ffcb63', root)
    return root, upper


def beard(parent):
    threads = group('Byssus', (-.87, -1.12, 0), parent)
    for i in range(-3, 4):
        tube('Beard thread', [(0, 0, 0), (.06*i, -.73, -.21), (.18*i+.1, -1.76, -.43),
                              (.29*i, -2.62+.37*cos(i*3), -.72+.06*i)], .059,
             '#8f6638' if i%2 else '#573f39', threads)
    return threads
