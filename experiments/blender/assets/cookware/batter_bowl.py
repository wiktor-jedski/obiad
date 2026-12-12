"""Deep one-litre prep bowl with a broad foot for a stick blender."""

from math import tau

from core.materials import finish, mat
from core.primitives import arc, group, lathe, tube

FLOOR = .58
RADIUS = 7.64
RIM = 7.3
INTERIOR = [(7.11, FLOOR), (7.47, .77), (RADIUS, 1.21), (RADIUS, RIM)]
FILL = [(0, FLOOR), *INTERIOR, (0, RIM)]


def batter_bowl():
    body = group('Batter bowl')
    profile = [(0, .13), (6.28, .13), (6.43, 0), (6.87, 0), (7.67, .39),
               (8.02, .87), (8.08, 1.51), (8.08, 7.08), (8.02, 7.31), (7.82, 7.39),
               *reversed(INTERIOR), (0, FLOOR)]
    glaze = finish('Bottle green glaze', '#358580', .27)
    shell = lathe('Blending vessel', profile, glaze, parent=body, n=96)
    shell['cavity'] = INTERIOR
    body['wall'] = shell.name
    shell.data.materials.append(mat('#ecf3dc'))
    for face in shell.data.polygons:
        if face.index >= 9*96:
            face.material_index = 1
    for z, size in ((6.12, .095), (5.81, .052)):
        tube('Cream band', arc(8.06, 0, tau, z, 96), size, '#c2ead5', body)
    return body
