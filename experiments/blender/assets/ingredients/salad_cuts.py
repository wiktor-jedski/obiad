"""Prepared vegetable cuts, each built around its parent’s local origin."""

from math import cos, sin, tau

from core.materials import mat
from core.primitives import ball, cutout, cyl, lathe, tube


def cucumber(p):
    cyl('Cucumber rind', (0, 0, .35), 1.83, .7, '#237341', .07, p)
    cyl('Cucumber flesh', (0, 0, .375), 1.64, .69, '#b8e271', .05, p)
    cyl('Cucumber core', (0, 0, .705), 1.15, .06, '#e1f3a5', .02, p)
    for i in range(3):
        a = i*tau/3
        for off in (-.26, .26):
            ball('Pip', (.69*cos(a+off), .69*sin(a+off), .729), (.34, .114, .026), '#fef6cb', p, (0, 0, a))
    return .755


def onion(p):
    for r in (.64, 1.16, 1.69):
        profile = [(r-.18, 0), (r+.13, 0), (r+.17, .055), (r+.17, .42),
                   (r+.13, .47), (r-.16, .47), (r-.18, .42), (r-.18, 0)]
        ring = lathe('Red onion', profile, '#922857', parent=p, n=40)
        ring.data.materials.append(mat('#ffd7eb'))
        for face in ring.data.polygons[4*40:]:
            face.material_index = 1
    return .47


def tomato(p):
    shape = [(-1.68, -.27), (-1.32, -1.14), (-.34, -1.65), (.79, -1.52),
             (1.55, -.91), (1.7, -.16), (.68, 1.37), (-.46, 1.54)]
    wedge = cutout('Tomato', shape, 0, 2.16, '#db3423', p, .37)
    wedge.data.materials.append(mat('#ff6643'))
    wedge.data.polygons[1].material_index = 1
    for side in (-1, 1):
        ball('Seed pocket', (.68*side, -.19, 2.14), (.44, .75, .052), '#c52312', p, (0, 0, -side*.29))
        for j in range(3):
            ball('Tomato seed', (side*(.57+j*.091), -.53+j*.35, 2.18), (.157, .08, .03), '#ffbf67', p,
                 (0, 0, side*(j-.9)*.5))
    return 2.21


def pepper(p):
    shape = [(-1.36, .86), (-1.67, -.32), (-1.21, -1.03), (.32, -1.45),
             (1.36, -.98), (1.58, .63), (.77, 1.2), (-.28, .59)]
    cutout('Bell pepper', shape, 0, 1.37, '#549f32', p, .28)
    tube('Pepper rib', [(-1.02, .38, 1.31), (-.57, -.27, 1.32), (.18, -.56, 1.35),
                        (.79, -.35, 1.34), (1., .42, 1.31)], .135, '#afd54f', p)
    return 1.485
