"""Cross sections of a curved, stemmed fresh chile, with pale ribs and seeds."""

from math import cos, sin

from core.materials import mat
from core.primitives import ball, group, lathe

PITCH = 1.21
RADII = (.1, .53, .78, .94, 1.06, 1.12, 1.18, 1.22, 1.21, .94)


def chile_ring(index, parent=None):
    piece = group('Chile section', parent=parent)
    piece['body'] = piece.name
    a, b = RADII[index:index+2]
    h = PITCH/2-.012
    profile = [(a-.04, -h), (a, .047-h), (b, h-.047), (b-.04, h)]
    profile += [(max(0, b-.36), h), (max(0, a-.36), -h), (a-.04, -h)]
    pod = lathe('Jalapeño skin', profile, '#21853a', parent=piece, n=24)
    pod.data.materials.append(mat('#a2da59'))
    pod.data.materials.append(mat('#69b239'))
    for face in pod.data.polygons:
        side = face.index//24
        face.material_index = 2 if side == 4 else int(side != 1)
    # The point curves slightly sideways but the lower tangent stays on the board.
    for v in pod.data.vertices:
        x, y, z = v.co
        t = .5+z/(2*h)
        r = a+(b-a)*t
        v.co = x+1.09*(1-(index+t)/9)**4, z, max(0, r-y)
    if index >= 3:
        r = (a+b)/2
        turn = .72+.56*cos(index)
        for j in range(2):
            angle = turn+.74*j
            d = r-.42
            ball('Chile seed', (d*cos(angle), -.38+.21*j, r+d*sin(angle)), (.186, .092, .137),
                 '#fff1aa', piece, (0, -angle, .26))
    return piece
