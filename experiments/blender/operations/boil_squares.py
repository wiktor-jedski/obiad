"""Salt the boiler, soften short pasta, lift the colander and let the runoff subside."""

from math import cos, sin, tau

import bpy

from assets.ingredients.square_pasta import pasta_colors, squares
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.simmer import simmer
from operations.crostini import frame_camera
from operations.seasoning import shake
from operations.slide import slide
from operations.spaghetti import COOKED, WATER, kettle, lift
from operations.stir_fry import feed_board


def drained_sites():
    return sorted((r*cos(a), r*sin(a)) for n, r in ((13, 8.44), (8, 5.19), (3, 1.81))
                  for a in (i*tau/n+.12*n for i in range(n)))


def _position(i, x, y, f):
    a = 1.16*ease(f, 84, 105)*(1+.17*sin(i))
    return (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), COOKED-2.14-.52*cos(.16*f+2.4*i))


def boil_squares(view):
    pan, _, surface = kettle(lambda f: WATER+(COOKED-WATER)*ease(f, 47, 86))
    simmer(surface, gentle=False)
    shake(pan, [], pepper=False, level=WATER, first=16, duration=11)
    handoff = group('Withdraw salt', parent=pan)
    bpy.data.objects['Salt shaker'].parent = handoff
    key(handoff, 28, (0, 0, 0))
    key(handoff, 43, (0, 34, 0))
    board = feed_board(None, 49, 74, travel=12.8, height=13.7, approach=35)
    palette = pasta_colors(True)
    for i, (x, y) in enumerate(drained_sites()):
        row, col = divmod(i, 4)
        release = 49+row*5
        piece = squares(None, i, count=8, palette=palette, boil_at=release+9)
        end = _position(i, x, y, release+10)
        slide(piece, board, release, 1.37+row*2.39, (col-1.5)*2.71, 0, 0, end, i*.7, 1.47)
        for f in range(release+10, 106):
            key(piece, f, _position(i, x, y, f), (0, 0, i*.7+.055*(f-release-10)))
    camera((4.64, 0, 5), 54, 51 if view == 'main' else 67, 8)


def drain_squares(view):
    _, basket, _ = kettle(lambda f: COOKED-1.12*ease(f, 36, 64), stop=27)
    track = lift(basket, 7, 93)
    for i, (x, y) in enumerate(drained_sites()):
        piece = squares(None, i, count=8)
        px, py, z = _position(i, x, y, 105)
        yaw = i*.7+.055*(46-5*(i//4))
        for f, grid in track.items():
            key(piece, f, (px, py, max(grid, z-1.12*ease(f, 36, 64))), (0, 0, yaw))
    cam = camera((0, 0, 6), 55)
    for f in FRAMES:
        t = ease(f, 22, 89)
        frame_camera(cam, f, (0, 0, 3.2+9.3*t), 52+23*t, (64 if view == 'high' else 48)-15*t, -7)
