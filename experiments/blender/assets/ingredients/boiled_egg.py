"""One quadrant of a hard-boiled egg. Both radial faces expose the yolk."""

from math import cos, pi, sin, sqrt

from core.primitives import group, sections

RADIUS = 2.2


def _quadrant(name, parent, radius, length, offset, shade, reveal):
    rings = []
    for j in range(33):
        u = .999*(j-16)/16
        r = radius*sqrt(1-u*u)*(1-.105*u if not reveal else 1)
        y = offset+u*length/2
        arc = [(r*cos(i*pi/32)-reveal, y, r*sin(i*pi/32)-reveal) for i in range(17)]
        rings.append([(-reveal, y, -reveal), *arc])
    sections(name, rings, shade, parent, .016)


def egg_quarter(parent=None, loc=(0, 0, 0)):
    """Seat a lengthwise wedge along Y. Its flat faces point down and to the left."""
    egg = group('Egg quarter', loc, parent)
    _quadrant('Egg white', egg, RADIUS, 5.6, 0, '#fff9e9', 0)
    _quadrant('Set yolk', egg, 1.39, 2.87, -.28, '#ffb324', .012)
    return egg
