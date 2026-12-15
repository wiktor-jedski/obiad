"""Glass kettle with a cordless base, a thumb switch and a steel pouring lip."""

from math import pi

from core.materials import finish, translucent
from core.palette import INK, STEEL, TEAL
from core.primitives import arc, box, cyl, group, lathe, mesh, tube

RADIUS = 6.35
BASE = 3.9
SPOUT = (-9.8, 0, 15.85)


def kettle(light):
    body = group('Kettle')
    metal = finish('Inox', STEEL, .34, 1)
    cyl('Power base', (0, 0, .8), 7.68, 1.6, INK, .28, body, n=96)
    cyl('Heating jacket', (0, 0, 2.74), 6.94, 2.32, metal, .26, body, n=96)
    tube('Power indicator', arc(6.89, -.93*pi, -.07*pi, 2.23, 80), .145, light, body)
    lathe('Kettle glass', [(6.52, BASE), (6.52, 14.19), (6.31, 14.91),
                           (6.17, 14.91), (RADIUS, 14.19), (RADIUS, BASE), (6.52, BASE)],
          translucent('Clear carafe', '#9fdde4', .14), parent=body, n=96)
    for i in range(5):
        tube('Volume notch', arc(6.53, -1.31, -1.17+.11*(i % 2), 5.84+i*1.98), .052, INK, body)
    tube('Glass gleam', [(-4.3, -4.92, z) for z in (5, 6, 12.69, 13.41)], .085, '#d7eff2', body)
    lathe('Top band', [(6.29, 14.1), (6.65, 14.08), (6.68, 15.1), (6.27, 15.1), (6.29, 14.1)],
          metal, parent=body)
    cyl('Fitted lid', (0, 0, 15.21), 6.34, .43, INK, .15, body, n=96)
    cyl('Lid release', (0, 0, 15.5), 1.47, .28, TEAL, .1, body)
    lip = mesh('Pouring lip', [(-6, -2.72, 15.15), (-6.39, 0, 11.48), (-6, 2.72, 15.15),
                               (-10.21, -1.61, 16.51), SPOUT, (-10.21, 1.61, 16.51)],
               [(0, 1, 4, 3), (1, 2, 5, 4)], metal, parent=body)
    lip.modifiers.new('Rolled steel', 'SOLIDIFY').thickness = .16
    tube('Kettle grip', [(5.9, 0, 14.33), (9.5, 0, 14.33), (10.66, 0, 13.83), (11.4, 0, 12.07),
                         (11.4, 0, 6.73), (10.83, 0, 5.21), (9.9, 0, 4.1), (6.14, 0, 3.38)],
         1.07, INK, body)
    tube('Grip insert', [(10.58, -.83, 13.85), (11.42, -1, 12), (11.42, -1, 6.65),
                         (10.9, -.98, 5.37)], .28, TEAL, body)
    switch = group('Switch hinge', (6.51, 0, 2.04), body)
    box('Kettle switch', (2.43, 0, 0), (5.18, 1.98, .5), TEAL, .19, switch)
    box('Switch lamp', (4.39, 0, .22), (.39, 1.44, .15), light, .07, switch)
    return body, switch
