"""Penne rigate: fluted exterior, round bore and oblique cut ends, axis along X."""

from math import cos, sin, tau

from core.materials import mat
from core.primitives import mesh

GOLD = '#ffcd65'
RADIUS = .575


def penne(parent=None, *, color=GOLD):
    n = 36
    vertices, faces = [], []
    profile = ((-1.6, .39), (-1.6, .54), (-1.56, RADIUS),
               (1.56, RADIUS), (1.6, .54), (1.6, .39), (1.56, .36), (-1.56, .36))
    for j, (x, r) in enumerate(profile):
        for i in range(n):
            a = tau*i/n
            radius = r-(.036 if i % 2 and j in (2, 3) else 0)
            z = radius*sin(a)
            vertices.append((x+.64*z, radius*cos(a), z))
            k = j*n
            m = (j+1) % len(profile)*n
            b = (i+1) % n
            faces.append((k+i, k+b, m+b, m+i))
    tube = mesh('Penne rigate', vertices, faces, color, parent=parent, smooth=True)
    tube.data.materials.append(mat('#bd7026'))
    tube.data.materials.append(mat('#ffe496'))
    for face in tube.data.polygons:
        ring = face.index//n
        if ring == 6:
            face.material_index = 1
        elif ring in (0, 4):
            face.material_index = 2
        if ring in (0, 2, 4):
            face.use_smooth = False
    return tube
