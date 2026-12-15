"""Seven-litre pasta boiler with a matching full-depth lift-out colander."""

from math import cos, sin, sqrt, tau

from assets.cookware.pot import HANDLE
from core.palette import BRUSHED_STEEL, ENAMEL, STEEL, TEAL
from core.primitives import arc, group, lathe, tube

RADIUS = 12.35
FLOOR = -7.5
RIM = 7.3
GRID = FLOOR+.64
HEIGHT = RIM-GRID+.54
WIRE = 11.84


def boiler():
    pot = group('Pasta boiler')
    pot['base'] = FLOOR-.55
    pot['floor'] = FLOOR
    interior = [(11.9, FLOOR), (RADIUS, FLOOR+.46), (RADIUS, RIM)]
    profile = [(0, pot['base']), (11.72, pot['base']), (12.52, FLOOR-.26), (12.8, FLOOR+.44),
               (12.8, RIM), *reversed(interior), (0, FLOOR)]
    wall = lathe('Pasta pot wall', profile, ENAMEL, parent=pot, n=96)
    wall['cavity'] = interior
    pot['wall'] = wall.name
    tube('Rolled rim', arc(12.58, 0, tau, RIM, 96), .23, '#426066', pot)
    tube('Enamel piping', arc(12.8, 0, tau, RIM-.8, 96), .093, '#ffb077', pot)
    for side in (-1, 1):
        tube('Ear handle', [(side*(a+3.45), b, RIM-1.21+.22*(a-9)) for a, b in HANDLE],
             .47, ENAMEL, pot)
    return pot


def colander(*, folding=False):
    """Recess the rim and hinge the grips inwards for covered stock cooking."""
    height = HEIGHT-1.6 if folding else HEIGHT
    basket = group('Pasta colander')
    for i in range(-10, 11):
        x = i*1.1
        y = sqrt(WIRE**2-x*x)
        tube('Basket grid', [(x, -y, -.066), (x, y, -.066)], .066, STEEL, basket)
        tube('Basket grid', [(-y, x, -.17), (y, x, -.17)], .066, STEEL, basket)
    for i in range(36):
        a = i*tau/36
        x, y = WIRE*cos(a), WIRE*sin(a)
        tube('Basket rib', [(x, y, -.11), (x, y, height)], .073, STEEL, basket)
    for i in range(13):
        tube('Colander hoop', arc(WIRE, 0, tau, -.1+i*(height+.1)/12, 96),
             .18 if i in (0, 12) else .06, BRUSHED_STEEL, basket)
    for side in (-1, 1):
        x = side*11.6
        mount = basket
        if folding:
            mount = group('Folding grip', (x, 0, height), basket)
            mount.rotation_euler.y = -side*tau/4
            x = 0
        seat = 0 if folding else height
        tube('Lift handle', [(x, y, seat+dz) for y, dz in
                             ((-2.32, 0), (-2.32, 2.5), (-1.9, 2.9), (1.9, 2.9),
                              (2.32, 2.5), (2.32, 0))], .18, STEEL, mount)
        tube('Insulated grip', [(x, -1.84, seat+2.9), (x, 1.84, seat+2.9)], .44, TEAL, mount)
    return basket
