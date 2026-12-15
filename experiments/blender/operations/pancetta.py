"""Crosscut the cured belly and slowly render the fat in hot oil."""

from math import cos, pi, sin

import bpy

from assets.appliances.hob import DIAL_INCREMENT, Heat
from assets.cookware.board import board
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.pancetta import COLS, PITCH, ROWS, layers, slab
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.simmer import ripple
from operations.crosscuts import stroke
from operations.preheat import heat_skillet, skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board


def _show(piece, start, end=None):
    for child in piece.children:
        hidden_at(child, start-1, True)
        hidden_at(child, start, False)
        if end:
            hidden_at(child, end-1, False)
            hidden_at(child, end, True)


def dice(view):
    board()
    tool = knife()
    camera((.5, 0, 3.14), 47, 42 if view == 'main' else 59, 7)
    key(tool, 1, (-5, 4, 5.3))
    for i, hit in enumerate((13, 27)):
        stroke(tool, hit, (-.7, (i-.5)*PITCH), 0, 3.4, 4.65, 14)
    key(tool, 39, (-1, 8, 6.35))
    cuts = (56, 68, 80, 92)
    for i, hit in enumerate(cuts):
        stroke(tool, hit, (-.7, 2+(i-1.5)*PITCH), 0, 3.4, 4.65, 12)
    key(tool, 105, (-1, 8, 5.2))
    colors = layers()
    batch = group('Turn the strips')
    key(batch, 32, (0, 0, 0), (0, 0, 0))
    key(batch, 49, (0, 2, 0), (0, 0, pi/2))
    for i, hit in enumerate((1, 13, 27)):
        if i < ROWS-1:
            rest = slab(batch, colors, i, 0, ROWS-i, COLS)
            rest.location.y = i*PITCH/2
            _show(rest, hit, hit+14 if i else 13)
        lane = group('Pancetta strip', (0, (i-1)*PITCH, 0), batch)
        split = 13 if not i else 27
        key(lane, split, lane.location)
        key(lane, split+7, (0, (i-1)*3.58, 0))
        for j, first in enumerate((split, *cuts)):
            last = cuts[j] if j < COLS-1 else None
            if last:
                rest = slab(lane, colors, i, j, cols=COLS-j)
                rest.location.x = j*PITCH/2
                _show(rest, first, last)
            die = slab(lane, colors, i, j)
            strike = last or first
            _show(die, strike)
            x = (j-2)*PITCH
            key(die, strike, (x, 0, 0), (0, 0, 0))
            key(die, strike+9, (x-1.14*(4-j), .24*sin(j+i), 0), (0, 0, .17*sin(j*3-i)))


def olive_oil(view):
    heat_skillet(view, heat=Heat.TO_MEDIUM_HIGH, dose=1.5)


def skillet_fat(*, cooking=False, heat=Heat.LOW):
    pan = skillet()
    if heat:
        skillet_hob(pan, heat)
    if cooking:
        key(bpy.data.objects['Heat knob'], 12, rot=(0, 0, -DIAL_INCREMENT))
    pool, glints = hot_oil(pan)
    for f in (FRAMES if cooking else (105,)):
        amount = 1.5+1.26*ease(f, 45, 98)
        key(pool, f, (0, 0, FLOOR+.035*amount))
        scale_at(pool, f, (1, 1, amount))
        for glint in glints:
            key(glint, f, (0, 0, .07*(amount-1)))
    return pan


def cubes(pan, *, cooking=False, serving=None):
    colors = layers(cooked=True, browning=cooking)
    if cooking:
        poses = feed_board(pan, 17, 55, travel=13.8)
    for i in range(ROWS):
        for j in range(COLS):
            n = i*COLS+j
            piece = slab(pan, colors, i, j)
            if n != serving:
                piece['inside'] = pan['wall']
            target = (-9+4.07*j+.31*sin(n), (i-1)*6.37+.93*cos(n), FLOOR)
            angle = .48*sin(2*n)
            if cooking:
                release = 17+9*j+i
                slide(piece, poses, release, 1.69+2.74*j, 3.64*(i-1), .013, 0, target, angle, 1.57)
            else:
                piece.location = target
                piece.rotation_euler.z = angle
            yield piece


def render_fat(view):
    pan = skillet_fat(cooking=True, heat=Heat.TO_LOW)
    for i, piece in enumerate(cubes(pan, cooking=True)):
        x, y, _ = piece.location
        edge = group('Sizzling edges', (x, y, .71), pan)
        for f in (45+i*2, 76+i):
            ripple(edge, (0, 0), f, 2.45)
    pan_steam(pan, warming=True)
    camera((4, 5, 2.5), 68, 39 if view == 'main' else 46, 9)
