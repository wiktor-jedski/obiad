"""Slotted 22 cm basket, transparent catch bowl and crank-driven lid."""

from math import cos, sin, sqrt, tau

from core.materials import translucent
from core.palette import MINT, TEAL
from core.primitives import arc, box, cyl, group, lathe, tube

RADIUS = 10.36
HEIGHT = 9.35
SEAT = 1.21


def salad_basket():
    basket = group('Spinner basket')
    for i in range(-9, 10):
        x = i*1.04
        y = sqrt(RADIUS**2-x*x)
        tube('Basket lattice', [(x, -y, -.094), (x, y, -.094)], .094, MINT, basket)
        tube('Basket lattice', [(-y, x, -.24), (y, x, -.24)], .094, MINT, basket)
    cyl('Spindle seat', (0, 0, -.54), 1.05, 1.08, TEAL, .1, basket)
    for i in range(52):
        a = i*tau/52
        r = RADIUS+.18
        box('Basket slat', (r*cos(a), r*sin(a), HEIGHT/2-.14), (.22, .45, HEIGHT+.14),
            MINT if i%13 else TEAL, .09, basket, (0, .051, a))
    for i in range(5):
        tube('Lattice hoop', arc(RADIUS-.08+.12*i, 0, tau, -.18+2.35*i, 96), .14, MINT, basket)
    lathe('Spinner rim', [(10.5, 8.82), (11.01, 8.82), (11.11, 9.11), (11, HEIGHT),
                          (10.59, HEIGHT), (10.5, 9.23), (10.5, 8.82)], TEAL, parent=basket)
    return basket


def spinner_shell():
    clear = translucent('Clear tritan', '#a8d7e3', .089)
    shell = group('Catch bowl')
    wall = lathe('Transparent bowl', [(0, -1.65), (10.21, -1.65), (10.91, -1.44), (11.27, -.82),
                                      (11.98, 9.33), (11.91, 9.5), (11.61, 9.5), (11.56, 9.27),
                                      (10.94, -.61), (10.38, -SEAT), (0, -SEAT)], clear, parent=shell)
    wall['cavity'] = [(10.38, -SEAT), (10.94, -.61), (11.56, 9.27), (11.61, 9.5)]
    tube('Non-slip base', arc(9.79, 0, tau, -1.66, 96), .238, TEAL, shell)
    cyl('Axle cup', (0, 0, -1.14), 1.18, .12, MINT, .044, shell)
    lid = group('Spinner lid')
    lathe('Clear cover', [(0, 9.73), (11.61, 9.73), (11.69, 10.11), (8, 10.36), (0, 10.39)],
          clear, parent=lid)
    lathe('Lid seal', [(11.43, 9.5), (12.02, 9.5), (12.18, 9.77), (12.08, 10.21),
                       (11.1, 10.21), (11.04, 9.76), (11.43, 9.5)], MINT, parent=lid)
    crank = group('Drive shaft', parent=lid)
    cyl('Spindle', (0, 0, 10.43), 1.39, 1.73, TEAL, .17, crank)
    box('Basket drive', (0, 0, 9.53), (21.84, .39, .36), TEAL, .082, crank)
    box('Crank arm', (3.12, 0, 11.47), (8.47, 1.76, .77), MINT, .38, crank)
    cyl('Spinner knob', (6.41, 0, 12.87), 1.19, 2.92, TEAL, .34, crank)
    cyl('Knob insert', (6.41, 0, 14.33), .7, .07, '#fac160', .04, crank)
    return wall, lid, crank
