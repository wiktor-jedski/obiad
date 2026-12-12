"""Porcelain soup bowl with celadon rim. The foot rests at local Z=0."""

from math import pi, tau

from core.primitives import arc, group, lathe, tube

INTERIOR = [(3.7, .65), (6.6, 4.8)]
FILL_PROFILE = [(0, .66), (3.69, .66), (6.58, 4.8), (0, 4.8)]


def porcelain(x):
    bowl = group('Serving bowl', (x, 0, 0))
    wall = lathe('Bowl wall', [(0, 0), (3.6, 0), (3.92, .17), (4.02, .48),
                               (6.96, 4.56), (6.98, 4.78), (6.8, 4.92),
                               *reversed(INTERIOR), (0, .65)], '#fff1d2', parent=bowl)
    wall['cavity'] = INTERIOR
    bowl['wall'] = wall.name
    tube('Celadon rim', arc(6.78, 0, tau, 4.85, 96), .108, '#6aa7a1', bowl)
    for r, z, size in ((6.37, 3.78, .17), (6.12, 3.41, .063)):
        tube('Celadon band', arc(r, 0, tau, z, 96), size, '#52928c', bowl)
    return bowl


def fill_height(received):
    """Invert the frustum volume in ml to get the surface height in cm."""
    (base, floor), (rim, top) = INTERIOR
    slope = (rim-base)/(top-floor)
    return floor+((base**3+3*slope*received/pi)**(1/3)-base)/slope
