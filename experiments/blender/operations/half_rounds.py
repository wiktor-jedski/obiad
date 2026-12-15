"""Draw lengthwise, open the cut, then fan crosscuts towards the cook."""

from functools import partial
from math import cos, pi, sin

import bpy

from assets.cookware.board import board
from assets.ingredients.courgette import HALF, R, whole
from assets.ingredients.vegetable_moons import (
    COUNT,
    PITCH,
    split_mushroom,
    zucchini_moon,
)
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.aromatic_batches import chop_batches
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.cut import spread
from operations.peel import peel_aromatics
from operations.prep_sequence import sequence
from operations.rinse_produce import _hide, _wash


def _peel(view):
    peel_aromatics(view, bulbs=1, cloves=1)
    bpy.data.objects['Board'].name = 'Peeling board'


def peel_and_chop(view):
    sequence(view, (39, _peel), (105, partial(chop_batches, bulbs=1, cloves=1)))


def mushroom_halves(view):
    board()
    tool = knife()
    key(tool, 1, (-6, 6, 7.6))
    stroke(tool, 17, (-1.6, 3), 0, 3.8, 6.7, 18)
    hits = [42+13*i for i in range(5)]
    for i, hit in enumerate(hits):
        stroke(tool, hit, (-1.6, 1+i), 0, 3.1, 5.95, 12)
    key(tool, 105, (-3, 8, 6))
    for lane in (-1, 1):
        center = group('Turn halved cap')
        for f in range(17, 36):
            turn = ease(f, 22, 35)
            key(center, f, (-1.6+lane*(3.28+.57*turn), 3, 0), (0, 0, (1-turn)*pi/2))
        for side in (-1, 1):
            half = group('Half cap', parent=center)
            key(half, 17, (0, 0, 0))
            key(half, 25, (.47*side, 0, 0))
            for i in range(6):
                piece, low = split_mushroom(i, side, half)
                piece['body'] = piece.name
                piece.location.y = i-2.5
                n = 5-i
                spread(piece, hits[min(4, i)], n*1.98, min(.68, n*.32), low,
                       2 if not n else 0, (lane*1.19+side*.37)*n)
    camera((.5, 0, 3.14), 47, 37 if view == 'main' else 54, 6)


def _trim(tool, body, stem, tip):
    key(tool, 22, (-1, -HALF, 7))
    for hit, side, end, dz in ((27, -1, stem, .24), (35, 1, tip, .11)):
        stroke(tool, hit, (0, side*HALF), 0, 3.45, 5.7, 8)
        for f in range(hit, hit+8):
            t = ease(f, hit, hit+7)
            key(end, f, (-15.82*t, side*1.4*t, -dz*t))
    for f in range(38, 46):
        t = ease(f, 38, 45)
        key(body, f, (-1.4*t, 0, 0), (0, 0, pi/2*t))


def wash_trim_and_slice(view):
    board()
    root, stem, tip = whole()
    tool = knife()
    cam = camera((0, 0, 0), 47)

    def travel(f):
        return -5.7+11.4*ease(f, 2, 14)

    tap = _wash(-44, 13, .94, -3.86, travel)
    _hide(tool, 1, True)
    _hide(tool, 22, False)
    _hide(tap, 1, False)
    _hide(tap, 22, True)
    for f in range(1, 23):
        move = ease(f, 13, 22)
        x = -44*(1-move)
        key(root, f, (x, (1-move)*travel(f), -1.38+3.86*move+3.3*sin(pi*move)),
            (0, 2*pi*ease(f, 1, 16), 0))
        frame_camera(cam, f, (x, 0, 2+move), 40+7*move,
                     (27 if view == 'main' else 40)+14*move)
    body = next(obj for obj in root.children if obj.type == 'MESH')
    _trim(tool, body, stem, tip)
    hidden_at(body, 47, False)
    hidden_at(body, 48, True)
    stroke(tool, 48, (1.13, 0), 0, 1.94, 6.1, 8)
    key(tool, 54, (-4, -3, 5.2))
    hits = [60+4*i for i in range(COUNT-1)]
    for i, hit in enumerate(hits):
        stroke(tool, hit, (-1.65, 1.8-HALF+(i+1)*PITCH), 0, 2.68, 3.61, 4)
    for side in (-1, 1):
        half = group('Roll onto cut face')
        for f in range(48, 59):
            turn = ease(f, 51, 58)
            a = side*pi/2*(1-ease(f, 48, 54))
            yaw = (1-turn)*pi/2
            shift = side*(3.32*cos(a)+.11)
            key(half, f, (-1.4+shift*cos(yaw), 1.8*turn+shift*sin(yaw), R*abs(sin(a))),
                (0, a, yaw))
        for i in range(COUNT):
            piece = zucchini_moon(i, half)
            piece['body'] = piece.name
            hidden_at(piece, 47, True)
            hidden_at(piece, 48, False)
            hit = hits[min(COUNT-2, i)]
            n = COUNT-1-i
            for f in range(hit, hit+6):
                t = ease(f, hit, hit+5)
                a = -.41*t
                key(piece, f, (side*.51*n*t, (i+.5)*PITCH-HALF-.55*n*t, -PITCH/2*sin(a)),
                    (a, 0, 0))
    key(tool, 105, (-2, 10, 4.65))
