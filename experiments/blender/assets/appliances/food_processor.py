"""Clear work bowl and locking motor cap of a two-litre pull-apart food chopper."""

from math import tau

from core.materials import finish, translucent
from core.palette import INK, STEEL, TEAL
from core.primitives import arc, box, cutout, cyl, group, lathe, tube

FLOOR = .85
RIM = 10.4
RADIUS = 10.84


def processor():
    body = group('Food processor')
    cavity = [(10, FLOOR), (10.46, 1.01), (10.59, 1.34), (RADIUS, RIM)]
    glass = translucent('Pressed glass', '#aad9ed', .18)
    outer = [(0, .34), (10.1, .34), (10.79, .64), (11.01, 1.23), (11.27, RIM), (11.17, RIM+.08)]
    shell = lathe('Chopping bowl', [*outer, *reversed(cavity), (0, FLOOR)], glass, parent=body)
    shell['cavity'] = cavity
    body['wall'] = shell.name
    lathe('Rubber foot', [(0, 0), (10.38, 0), (10.59, .16), (10.47, .46), (0, .46)], INK, parent=body)
    for z, r in ((.84, 10.88), (1.55, 11.02), (RIM, 11.05)):
        tube('Glass bead', arc(r, 0, tau, z, 90), .112, '#bde7ef', body)
    for sign in (-1, 1):
        tube('Ear grip', [(sign*x, y, 8.33) for x, y in
                          ((10.8, -2.52), (13.39, -2.13), (13.72, -1.6), (13.72, 1.6),
                           (13.39, 2.13), (10.8, 2.52))], .54, TEAL, body)
    blades = group('Rotor', parent=body)
    cyl('Spindle', (0, 0, 5.73), .75, 9.76, '#e2e7d5', .1, blades)
    for sign in (-1, 1):
        path = [(-.38, -.85), (1.51, -1.42), (3.77, -1.52), (6.65, -.62), (8.35, 1.04),
                (9.17, 2.62), (6.64, 1.18), (4.72, .79), (2.12, .92), (.12, 1.25)]
        z = 1.22 if sign < 0 else 1.64
        cutout('Curved chopping blade', [(sign*x, sign*y) for x, y in path], z, z+.13,
               STEEL, blades, .048)
    return body, blades


def drive_cap():
    cap = group('Motor lid')
    melt = finish('Mint enamel', '#388e8b', .24)
    lathe('Safety lid', [(0, .2), (10.8, .2), (11.31, .26), (11.43, .64), (11.16, 1.03),
                         (6.34, 1.41), (4.3, 1.87), (0, 1.87)],
          translucent('Smoke glass', '#8db6ce', .33), parent=cap)
    tube('Lid gasket', arc(11.04, 0, tau, .29, 90), .15, INK, cap)
    lathe('Motor casing', [(0, 1.46), (5.03, 1.46), (5.66, 1.91), (5.65, 2.82), (4.99, 7.12),
                           (4.61, 8.02), (4.11, 8.29), (0, 8.29)], melt, parent=cap)
    for z, r in ((2.34, 5.64), (2.88, 5.61), (7.94, 4.65)):
        tube('Chrome band', arc(r, 0, tau, z), .105, STEEL, cap)
    button = cyl('Pulse switch', (0, 0, 8.41), 3.55, .91, INK, .28, cap)
    for x in (-.81, 0, .81):
        box('Thumb rib', (x, 0, .45), (.25, 3.36, .12), '#afccd0', .053, button)
    return cap, button
