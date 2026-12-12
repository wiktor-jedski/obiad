"""Transfer board and scoop with origins at the pouring edge."""

from math import pi

from core.palette import STEEL
from core.primitives import box, cutout, cyl, group, tube

MAPLE = '#de9e66'


def transfer_board(parent=None):
    board = group('Maple board', parent=parent)
    board['body'] = board.name
    box('Maple', (7.35, 0, -.53), (14.7, 11.6, 1.06), MAPLE, .42, board)
    for y in (-5.06, 5.06):
        tube('Carving groove', [(.86, y, -.01), (13.81, y, -.01)], .057, '#ac6a43', board)
    cyl('Hanging inset', (13.36, -4.02, .002), .46, .035, '#7b4630', .01, board)
    return board


def grain_scoop(parent=None):
    # The open end keeps the stream visible as the scoop rolls forward.
    scoop = group('Grain scoop', parent=parent)
    scoop['body'] = scoop.name
    box('Scoop floor', (4.72, 0, -.17), (9.44, 6.82, .34), STEEL, .16, scoop)
    for sign in (-1, 1):
        rail = cutout('Scoop side', [(0, -.16), (9.39, -.16), (9.39, 1.29),
                                     (2.73, 1.29), (.98, .83)], -.13, .13, STEEL, scoop, .083)
        rail.rotation_euler.x = pi/2
        rail.location.y = 3.32*sign
    box('Scoop end', (9.29, 0, .55), (.28, 6.66, 1.56), STEEL, .13, scoop)
    box('Scoop grip', (12.68, 0, .28), (6.86, 1.72, 1.04), MAPLE, .42, scoop)
    return scoop
