"""Lengthwise red pepper halves, local Y toward the stem, open side up."""

from itertools import pairwise
from math import cos, pi, sin

from assets.ingredients.pepper_cups import PROFILE
from core.materials import finish, mat
from core.primitives import ball, group, mesh, tube

HEIGHT = max(r for r, z in PROFILE)*1.075
_INSIDE = ((.97, 7.28), (1.5, 7.61), (2, 7.74), (2.54, 7.53), (2.73, 7.04),
           (2.78, 6.48), (2.73, 5.38), (2.65, 3.6), (2.43, 1.6), (2.24, .93),
           (1.96, .72), (1.42, .74), (.42, .84), (0, .87))


def half(name, pos=(0, 0, 0)):
    # Revolve a continuous wall through half a turn. Closing the two meridians
    # gives a pale section from the blossom scar to the trimmed stem socket.
    profile = ((0, .26), *PROFILE[:-1], *_INSIDE)
    outer = len(PROFILE)
    n = 32
    verts, faces, rings = [], [], []
    for r, y in profile:
        ring = []
        for i in range(n+1 if r else 1):
            a = pi*i/n
            radius = r*(1+.075*cos(4*a))
            ring.append(len(verts))
            h = y-.23*(1-cos(4*a))*min(1, max(0, y-7))
            verts.append((radius*cos(a), h-4.25, HEIGHT-radius*sin(a)))
        rings.append(ring if r else ring*(n+1))
    for left, right in pairwise(rings):
        for i in range(n):
            faces.append(tuple(dict.fromkeys((left[i], left[i+1], right[i+1], right[i]))))
    for edge in (0, n):
        faces.append(tuple(row[edge] for row in rings))
    shell = mesh(name, verts, faces, finish('Red pepper skin', '#de3624', .32), pos, smooth=True)
    shell.data.materials.append(mat('#f35a32'))
    shell.data.materials.append(mat('#ff9658'))
    for face in shell.data.polygons:
        if face.index >= len(faces)-2 or face.index//n == outer-1:
            face.material_index = 2
            face.use_smooth = False
        elif face.index//n >= outer:
            face.material_index = 1
    return shell


def pith(parent):
    core = group('Seed cluster', (0, 0, HEIGHT), parent)
    # Split the spongy placenta and stalk in the same plane as the shell.
    core['role'] = 'soft'
    for label, y, width, length, color in (
        ('Pepper core', 2.26, 1.33, 1.65, '#fff0bd'),
        ('Calyx', 3.86, 1.24, .43, '#6d992b'),
        ('Stem', 4.8, .45, 1.16, '#437d2a'),
    ):
        part = ball(label, (0, y, 0), (width, length, width), color, core)
        for v in part.data.vertices:
            v.co.z = min(0, v.co.z)
            if label == 'Stem':
                v.co.x += .17*(v.co.y+1)**2
    for side in (-1, 1):
        tube('White rib', [(side*x, y, -z) for x, y, z in (
            (.6, 2.3, .46), (1.6, 2.56, 1.62), (1.71, 1.5, 1.71),
            (1.65, -.81, 1.65), (1.43, -2.63, 1.43))], .225, '#ffdda3', core)
        for i in range(10):
            y = .96+.168*i
            ball('Pepper seed', (side*(.83+.41*sin(1.7*y-1.6)), y, -.12-.22*(i%2)),
                 (.22, .16, .095), '#ffd371', core, (0, 0, side*.53))
    return core
