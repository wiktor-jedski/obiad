"""Tapered, open-bottom box grater. Front teeth stand proud of the steel sheet."""

from math import cos, sin, tau

from core.materials import finish
from core.palette import INK, TEAL
from core.primitives import box, group, mesh, tube

SLOPE = .08
LIP = .18


def _panel(root, side, steel):
    # Bridge square cells to flared punched ovals. Only the lower cutting
    # edge projects to the contact plane, so food clears on the upstroke.
    verts, faces = [], []
    cols, rows = (7, 11) if not side else (5, 14)
    for i in range(cols):
        for j in range(rows):
            index = len(verts)
            for layer in range(3):
                for k in range(16):
                    a = tau*k/16
                    u, v = cos(a), sin(a)
                    extent = (1/max(abs(u), abs(v)), .76, .59)[layer]
                    z = .5+16.5*(j+.5+.5*extent*v)/rows
                    x = (2*(i+.5+.5*extent*u)/cols-1)*(4-SLOPE*z if side else 5.25)
                    depth = LIP*(1-v)/2 if layer == 2 else 0
                    y = -5.25 if side else -4+z*SLOPE
                    verts.append((-y+depth, x, z) if side else (x, y-depth, z))
                    if layer:
                        p, q = index+k, index+(k+1)%16
                        faces.append((p, q, q+16, p+16))
                index += 16 if layer else 0
    return mesh('Fine teeth' if side else 'Coarse teeth', verts, faces, steel, parent=root)


def box_grater(loc=(0, 0, 0)):
    root = group('Box grater', loc)
    steel = finish('Drawn steel', '#b6d0d5', .39, .36)
    _panel(root, False, steel)
    _panel(root, True, steel)
    for sign in (-1, 1):
        for x in (-5.25, 5.25):
            tube('Rolled seam', [(x, sign*(4-SLOPE*z), z) for z in (.38, 17)], .13, steel, root)
        z, depth, width = (.34, 3.9, .34) if sign < 0 else (17, 2.64, .25)
        corners = [(5.22*x, depth*y, z) for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))]
        tube('Grater trim', corners, width, INK if sign < 0 else steel, root)
    mesh('Grater back', [(x, 4-SLOPE*z, z) for z in (.5, 17) for x in (-5.25, 5.25)],
         [(0, 1, 3, 2)], steel, parent=root)
    mesh('Slicing face', [(-5.25, s*(4-SLOPE*z), z) for z in (.5, 17) for s in (-1, 1)],
         [(0, 1, 3, 2)], steel, parent=root)
    for z in (5, 9, 13):
        box('Slicer lip', (-5.34, 0, z), (.23, 4.7, .52), INK, .09, root, (.15, 0, 0))
    tube('Handle bow', [(-4.8, 0, 17), (-4.65, 0, 19.3), (-4.1, 0, 20.25),
                        (4.1, 0, 20.25), (4.65, 0, 19.3), (4.8, 0, 17)], .42, steel, root)
    box('Grater grip', (0, 0, 20.25), (8.6, 1.8, 1.5), TEAL, .73, root)
    return root
