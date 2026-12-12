"""Porcelain dinner plate with a flat well, celadon rim and narrow foot."""

from math import tau

from core.primitives import arc, group, lathe, tube

FLOOR = .6
REST_RADIUS = 11.6
INTERIOR = [(REST_RADIUS, FLOOR), (12.36, .74), (13.73, 1.81)]


def plate(x=0, y=0, *, glaze='#fff1d2'):
    body = group('Dinner plate', (x, y, 0))
    section = [(0, .23), (7.7, .23), (7.82, 0), (8.12, 0), (8.26, .22), (11.7, .26),
               (12.51, .41), (14.07, 1.56), (14.1, 1.72), (13.96, 1.85),
               *reversed(INTERIOR), (0, FLOOR)]
    wall = lathe('Porcelain well', section, glaze, parent=body, n=112)
    wall['cavity'] = INTERIOR
    body['wall'] = wall.name
    for r, h, width in ((13.92, 1.79, .112), (13.42, 1.59, .052)):
        tube('Celadon piping', arc(r, 0, tau, h, 112), width, '#559594', body)
    return body
