"""Large 28 cm enamel stockpot and removable shellfish basket."""

from math import cos, sin, sqrt, tau

from assets.cookware.pot import HANDLE, POT_FLOOR
from core.materials import mat
from core.palette import BRUSHED_STEEL, ENAMEL, STEEL, TEAL
from core.primitives import arc, group, lathe, tube

RADIUS = 14
RIM = 11.6
INTERIOR = [(13.49, POT_FLOOR), (13.92, .76), (RADIUS, 1.13), (RADIUS, RIM)]
MESH_Z = .82


def kettle():
    body = group('Large stockpot')
    wall = lathe('Stockpot wall', [(0, 0), (13.22, 0), (13.96, .24), (14.39, .87),
                                   (14.39, RIM), *reversed(INTERIOR), (0, POT_FLOOR)], ENAMEL, parent=body)
    wall['cavity'] = INTERIOR
    wall.data.materials.append(mat('#ffe6bd'))
    for face in wall.data.polygons:
        if face.index >= 5*80:
            face.material_index = 1
    body['wall'] = wall.name
    tube('Rolled rim', arc(14.2, 0, tau, RIM, 112), .22, '#426066', body)
    tube('Enamel piping', arc(14.38, 0, tau, RIM-.79, 112), .09, '#ffb077', body)
    for sign in (-1, 1):
        tube('Ear handle', [(b, sign*(a+5.25), RIM-1+.22*(a-9)) for a, b in HANDLE], .47, ENAMEL, body)
    return body


def stock_basket():
    insert = group('Stock basket')
    radius = 13.47
    for i in range(-10, 11):
        x = i*1.28
        y = sqrt(radius**2-x*x)
        for axis in (0, 1):
            h = MESH_Z-.061-.12*axis
            tube('Basket grid', [(x, -y, h), (x, y, h)] if axis else [(-y, x, h), (y, x, h)],
                 .06, STEEL, insert)
    for j in range(24):
        x, y = radius*cos(j*tau/24), radius*sin(j*tau/24)
        tube('Basket rib', [(x, y, MESH_Z-.13), (x, y, RIM)], .06, STEEL, insert)
    for j in range(8):
        tube('Basket rim', arc(radius, 0, tau, MESH_Z-.14+1.56*j, 96),
             .12 if j in (0, 7) else .053, BRUSHED_STEEL, insert)
    for sign in (-1, 1):
        x = sign*13.35
        tube('Lift handle', [(x, -1.82, RIM), (x, -1.82, 14), (x, 1.82, 14),
                             (x, 1.82, RIM)], .16, STEEL, insert)
        tube('Insert grip', [(x, -1.65, 14), (x, 1.65, 14)], .36, TEAL, insert)
    return insert
