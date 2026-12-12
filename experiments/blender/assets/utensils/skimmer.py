"""Oval perforated spoon. The flat pickup surface is at local z=0."""

from math import cos, sin, sqrt, tau

from core.palette import BRUSHED_STEEL, STEEL, TEAL
from core.primitives import ball, cutout, group, tube


def skimmer():
    body = group('Slotted spoon')
    # The ribs overlap the surrounding continuous rim. The slots are open through the head.
    rim = [(4.25*cos(i*tau/80), 2.48*sin(i*tau/80), -.15) for i in range(81)]
    tube('Skimmer rim', rim, .15, BRUSHED_STEEL, body)
    for i in range(-5, 6):
        x = i*.75
        xs = [x-.25+j*.0625 for j in range(9)]
        edge = [(u, 2.48*sqrt(1-(u/4.25)**2)) for u in xs]
        cutout('Draining rib', edge+[(u, -y) for u, y in reversed(edge)], -.24, 0, STEEL, body, .055)
    tube('Skimmer tang', [(3.67, 0, -.14), (4.39, 0, .05), (5.39, 0, 3.5), (7.02, 0, 6.31),
                          (15.83, 0, 10.74)], .24, BRUSHED_STEEL, body)
    tube('Skimmer grip', [(9.62, 0, 7.61), (16.15, 0, 10.9)], .63, TEAL, body)
    ball('Handle end', (16.15, 0, 10.9), (.63,)*3, TEAL, body)
    return body
