"""Dry the steaks, cut lengthwise, turn the strips and cut across."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.stew_beef import PITCH, THICKNESS, chuck_finish, chunk, steak
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke
from operations.pat_dry import pat_dry

CENTERS = (-9.6, 9.6)


def blot_steaks(view):
    board()
    for i, x in enumerate(CENTERS):
        steak((x, 0, THICKNESS/2), chuck_finish(variant=i))
    pat_dry((0, 0, THICKNESS), 32, 13)
    camera((0, .8, 3.3), 47, 44 if view == 'main' else 64, 3)


def _replace(mesh, start, end=None):
    if start > 1:
        hidden_at(mesh, start-1, True)
        hidden_at(mesh, start, False)
    if end:
        hidden_at(mesh, end-1, False)
        hidden_at(mesh, end, True)


def _cut_steak(tool, x, side):
    material = chuck_finish(variant=side)
    first, cross = 7+side*22, 61+side*22
    whole = steak((x, 0, THICKNESS/2), material)
    _replace(whole, 1, first)
    for n in (1, 2):
        remainder = steak((x, n*PITCH/2, THICKNESS/2), material, rows=4-n)
        _replace(remainder, first+(n-1)*6, first+n*6)
    bundle = group('Turn strips', (x, 0, 0))
    for f in range(47, 57):
        key(bundle, f, rot=(0, 0, pi/2*ease(f, 47, 56)))
    for i in range(3):
        for start in (first, cross):
            stroke(tool, start+i*6, (x-.24, (i-1)*PITCH), 0, 2.7, 4.12, 6)
    for i in range(4):
        row = group('Steak baton', (0, (i-1.5)*PITCH, 0), bundle)
        strip = steak((0, 0, THICKNESS/2), material, rows=1)
        strip.parent = row
        hit = first+min(i, 2)*6
        _replace(strip, hit, cross)
        for n in (1, 2):
            remainder = steak((n*PITCH/2, 0, THICKNESS/2), material, rows=1, columns=4-n)
            remainder.parent = row
            _replace(remainder, cross+(n-1)*6, cross+n*6)
        key(row, hit, row.location)
        key(row, hit+5, (0, (i-1.5)*PITCH-.17*(3-i), 0))
        for j in range(4):
            index = 16*side+4*i+j
            piece = chunk(index, material, row)
            _replace(piece.children[0], cross+min(j, 2)*6)
            lane = (j-1.5)*PITCH
            hit = cross+min(j, 2)*6
            key(piece, hit, (lane, 0, 0), (0, 0, 0))
            key(piece, hit+7, (lane-.95*(3-j), (i-1.5)*.51, 0), (0, 0, .13*sin(index)))


def cube_steaks(view):
    board()
    tool = knife()
    key(tool, 1, (-12, -3, 5))
    for i, x in enumerate(CENTERS):
        _cut_steak(tool, x, i)
    key(tool, 105, (7, 5, 4.72))
    camera((2.3, 0, 2.8), 59, 38 if view == 'main' else 60, 2)
