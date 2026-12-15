"""Peel and rinse at the tap, then cross-cut stacked slabs of the rinsed root."""

from math import cos, pi

import bpy

from assets.cookware.board import board
from assets.ingredients.peels import POTATO
from assets.ingredients.roots import PITCH, column
from assets.utensils.knife import knife
from assets.utensils.peeler import peeler
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.peel import _ribbon
from operations.wash_produce import rinse_row


def _sink():
    tool = peeler()
    root = POTATO.peeled(6, .36)
    for side in (-1.5, -.5, .5, 1.5):
        _ribbon(root, POTATO, side, 3, 21)
    key(tool, 1, (6, 5, 9.7))
    for i in range(31):
        t = .065+.87*i/30
        _, z, y = POTATO.cross_section(t)
        crown = POTATO.cross_section(t+max(-.006, min(.006, .5-t)))[0]
        key(tool, 3+i/2, (6, .36+y, z+crown+.092), (-.31+.25*t, 0, 0))
    key(tool, 23, (7, -4, 10.1), (.31, 0, -.36))
    key(tool, 35, (28, -5, 11), (.31, 0, -.36))
    for f in range(22, 50):
        t = ease(f, 22, 30)
        key(root, f, (6*(1-t), .36+2.18*cos(.32*f)*t, -.81*t))
    rinse_row(24, 42, lambda f: 6.34-.39*cos(.32*f)**2)


def peel_rinse_dice(view):
    cam = camera((1, 0, 4), 35)
    # Match cut from sink to board. The blade never works in the wet station.
    frame_camera(cam, 49, (1, 0, 8.1), 42, 38 if view == 'main' else 54, 6)
    frame_camera(cam, 50, (.5, 0, 3), 46, 41 if view == 'main' else 57, 7)
    _sink()
    wet = set(bpy.context.scene.objects)
    board()
    tool = knife()
    key(tool, 50, (-4, -2, 5.2))
    for i in range(3):
        stroke(tool, 55+6*i, (-1.87, (i-1)*PITCH), 0, 3.2, 4.77, 6)
        stroke(tool, 81+6*i, (-1.87, 2.6+(i-1)*PITCH), 0, 3.2, 4.77, 6)
    key(tool, 105, (-1, 7, 5.33))
    turn = group('Turn potato batons')
    key(turn, 70, (-1.87, 0, 0), (0, 0, 0))
    key(turn, 78, (-1.87, 2.6, 0), (0, 0, pi/2))
    for i in range(4):
        for row in range(4):
            x, y = PITCH*(row-1.5), (i-1.5)*PITCH
            piece, top = column((x, y, 0), i, row)
            piece.parent = turn
            hit = 55+6*min(i, 2)
            key(piece, hit, piece.location)
            y -= .18*(3-i)
            key(piece, hit+3, (x, y, 0))
            # The columns follow the common pivot until the edge hits.
            hit = 81+6*min(row, 2)
            key(piece, hit, (x, y, 0))
            key(piece, hit+5, (x-2.37*(3-row), y-.81*(1.5-i), 0))
            direction = 1 if row == 3 else -1
            key(top, hit+3, top.location)
            key(top, hit+7, (direction*1.98, 0, PITCH))
            key(top, hit+12, (direction*2, .14*cos(i+row), 0))
    for obj in bpy.context.scene.objects:
        if obj.type in ('MESH', 'CURVE'):
            hidden_at(obj, 49, obj not in wet)
            hidden_at(obj, 50, obj in wet)
