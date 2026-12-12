"""Tapered amarillo shells with a pale removable seed-bearing rib."""

from math import cos, pi, sin

from core.materials import mat
from core.primitives import ball, group, sections

SKIN = '#ff9904'
INNER = '#ffd041'
RADIUS = 1.74
# Longitudinal stations, outside radius. Both cut lips meet in the same plane.
PROFILE = ((-5.3, .92), (-5.1, 1.34), (-4.2, 1.71), (-3.22, RADIUS), (-1.6, 1.7),
           (.1, 1.64), (1.84, 1.53), (3.4, 1.24), (4.72, .79), (5.6, .36), (5.92, .12))


def pepper_half():
    root = group('Ají half')
    rings = []
    n = 16
    for x, r in PROFILE:
        ring = []
        for radius, direction in ((r, range(n+1)), (max(.05, r-.32), reversed(range(n+1)))):
            for i in direction:
                a = pi*i/n
                ring.append((x, radius*cos(a), -radius*sin(a)))
        rings.append(ring)
    shell = sections('Yellow ají', rings, SKIN, root, .024)
    shell.data.materials.append(mat(INNER))
    shell.data.materials.append(mat('#ffeb79'))
    for face in shell.data.polygons:
        side = (face.index-2)%(2*n+2)
        if face.index < 2 or side in (n, 2*n+1):
            face.material_index = 2
        elif side > n:
            face.material_index = 1
    pith = group('Pepper core', parent=root)
    pith['role'] = 'soft'
    ball('Pale rib', (-1.35, 0, -.99), (3.19, .56, .42), '#fff3bb', pith)
    for i in range(13):
        x = -3.64+.32*i
        y = (-1)**i*(.43+.17*cos(i))
        ball('Ají seed', (x, y, -.68+.08*sin(i)), (.27, .23, .105),
             '#d09829' if i%3 else '#fff9cb', pith, (.18*i, .4, i))
    return root, pith


def pepper_die(parent, loc):
    """A slightly curved diced strip with contrasting skin on one face."""
    rings = [[(x, y, z) for x, z in ((-.4, .14), (.33, 0), (.41, .47), (-.34, .62))]
             for y in (-.38, .38)]
    cut = sections('Chopped ají', rings, INNER, parent, .069)
    cut.location = loc
    cut.data.materials.append(mat(SKIN))
    cut.data.polygons[4].material_index = 1
    return cut
