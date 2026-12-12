"""Lift-out insert for the enamel pot. The support grid ends at local z=0."""

from math import cos, sin, sqrt, tau

from core.palette import BRUSHED_STEEL, STEEL, TEAL
from core.primitives import arc, group, tube

RADIUS = 8.82


def basket():
    body = group('Draining basket')
    for i in range(-9, 10):
        x = i*.91
        y = sqrt(RADIUS**2-x*x)
        tube('Basket grid', [(x, -y, -.066), (x, y, -.066)], .066, STEEL, body)
        tube('Basket grid', [(-y, x, -.17), (y, x, -.17)], .066, STEEL, body)
    for i in range(32):
        a = i*tau/32
        x, y = RADIUS*cos(a), RADIUS*sin(a)
        tube('Basket rib', [(x, y, -.11), (x, y, 5.57)], .067, STEEL, body)
    for i in range(8):
        tube('Insert rim', arc(RADIUS, 0, tau, -.1+i*.81, 96), .109 if i in (0, 7) else .055,
             BRUSHED_STEEL, body)
    for side in (-1, 1):
        x = side*8.62
        tube('Lift handle', [(x, -1.88, 5.55), (x, -1.88, 8), (x, -1.57, 8.36),
                            (x, 1.57, 8.36), (x, 1.88, 8), (x, 1.88, 5.55)], .17, STEEL, body)
        tube('Insulated grip', [(x, -1.5, 8.36), (x, 1.5, 8.36)], .37, TEAL, body)
    return body
