"""Sloping, rolled-lip 24 cm pie tin."""

from math import tau

from core.materials import finish
from core.primitives import arc, group, lathe, tube

FLOOR = .32
RADIUS = 10.4
RIM = 3.78


def pie_tin():
    owner = group('Pie tin')
    interior = [(RADIUS, FLOOR), (10.72, .51), (11.93, RIM)]
    profile = [(0, 0), (10.51, 0), (10.91, .21), (12.27, 3.45), (12.82, 3.51),
               (12.97, 3.71), (12.89, 3.88), (12.32, 3.91), *reversed(interior), (0, FLOOR)]
    wall = lathe('Pie tin wall', profile, finish('Anodized steel', '#476175', .35, .29),
                 parent=owner, n=112)
    wall['cavity'] = interior
    owner['wall'] = wall.name
    tube('Rolled tin edge', arc(12.88, 0, tau, 3.79, 112), .131, '#a3bfca', owner)
    return owner
