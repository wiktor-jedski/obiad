"""The fibrous lower stalk below the tender end of a baby spinach leaf."""

from math import cos, sin

from assets.ingredients.baby_spinach import PITCH, ROWS, leaf
from core.primitives import group, tube


def untrimmed_leaf(i):
    blade = leaf(None, (0, 0, 0), i)
    stalk = group('Petiole')
    seam = -ROWS*PITCH/2
    x = .18*sin(i)
    path = [(x, seam-.011, .088)]
    for k in range(1, 21):
        u = k/20
        path.append((x+.38*sin(3*u+i)*u, seam-(3.83+.32*cos(i))*u, .148+.046*sin(5*u)**2))
    fiber = tube('Tough stalk', path, .145, '#91b843', stalk)
    fiber.data.splines[0].points[0].radius = .53
    tube('Stalk rib', [(x-.04, y, z+.123) for x, y, z in path[1:]], .026, '#c2d86c', stalk)
    return blade, stalk
