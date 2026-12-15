"""Straight-sided glass jar and removable knurled cap."""

from math import cos, sin, tau

from core.materials import finish, translucent
from core.palette import TEAL
from core.primitives import arc, box, cyl, group, lathe, tube

RADIUS = 2.45
BASE = .42
RIM = 8.33
PROFILE = [(RADIUS, BASE), (RADIUS, RIM)]


def dressing_jar(*, with_cap=False):
    body = group('Dressing jar')
    glass = translucent('Pressed glass', '#b4e0e9', .108)
    shell = lathe('Clear jar', [(0, 0), (2.47, 0), (2.69, .17), (2.72, .43),
                                (2.72, 7.31), (2.64, 7.67), (2.64, 8.21), (2.59, RIM),
                                *reversed(PROFILE), (0, BASE)], glass, parent=body)
    shell['cavity'] = PROFILE
    body['wall'] = shell.name
    for z in (.24, 7.77, 8.11):
        tube('Glass ridge', arc(2.68, 0, tau, z, 64), .094, glass, body)
    for a in (-2.47, -.58):
        tube('Jar gleam', [(2.71*cos(a), 2.71*sin(a), z) for z in (1, 5.94, 6.71)], .042,
             translucent('Glint', '#eeffff', .47), body)
    if with_cap:
        cap = group('Twist cap', parent=body)
        cap['body'] = cap.name
        metal = finish('Enamel cap', TEAL, .34, .27)
        lathe('Jar lid', [(0, .35), (2.79, .35), (3, .24), (3, -.83), (2.91, -.91),
                          (2.82, -.81), (2.82, 0), (0, 0)], metal, parent=cap)
        cyl('Lid inset', (0, 0, .36), 2.17, .066, '#95cec5', .053, cap)
        for i in range(40):
            a = tau*i/40
            box('Lid grip', (3*cos(a), 3*sin(a), -.31), (.09, .12, .73), metal, .04, cap, (0, 0, a))
        return body, cap
    return body
