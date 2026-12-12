"""Balloon whisk with five wire loops."""

from math import cos, pi, sin, tau

from core.materials import finish
from core.palette import STEEL, TEAL
from core.primitives import arc, group, lathe, tube


def whisk():
    tool = group('Balloon whisk')
    steel = finish('Brushed steel', STEEL, .3, .46)
    wire = finish('Whisk wire', '#68838a', .32, .55)
    for j in range(5):
        a = j*pi/5
        path = []
        for i in range(49):
            t = pi*(i/24-1)
            r = 1.32*sin(t)*(1+.37*cos(t)) + .18*t/pi
            path.append((r*cos(a), r*sin(a), .046*j + (2.66-.023*j)*(1-cos(t))))
        tube('Whisk loop', path, .066, wire, tool)
    lathe('Ferrule', [(0, 5.19), (.46, 5.19), (.53, 5.24), (.53, 5.99), (.49, 6.05),
                      (0, 6.05)], steel, parent=tool)
    lathe('Whisk grip', [(0, 5.93), (.54, 5.93), (.61, 6), (.63, 6.17), (.55, 7.18),
                         (.55, 9.82), (.66, 11.63), (.63, 12.02), (.54, 12.25), (.38, 12.34),
                         (0, 12.36)], TEAL, parent=tool)
    for z, r in ((5.48, .521), (6.37, .612), (11.79, .64)):
        tube('Handle trim', arc(r, 0, tau, z, 48), .045, '#d6e7dc', tool)
    tube('Hanging loop', [(.38*cos(t), 0, 12.28+.57*sin(t)) for t in (i*pi/24 for i in range(25))],
         .078, steel, tool)
    return tool
