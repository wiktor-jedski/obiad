"""Reduce sliced mushrooms with the soft onion. Fold eggs, parsley and cheese off heat."""

from functools import partial
from itertools import islice
from math import cos, pi, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.skillet import hot_oil, skillet
from assets.cookware.trivet import trivet
from assets.ingredients.cooked_eggs import LENGTH, chopped_half
from assets.ingredients.salad_sections import parsley_section
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.steam import steam
from operations.crostini import frame_camera
from operations.grate_mozzarella import grated
from operations.preheat import skillet_hob
from operations.prep_sequence import sequence
from operations.saute_slices import TURN, _mushrooms, sauce
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep
from operations.sweat_onion import onions


def _pan(*, heating=False):
    root = group('Mushroom skillet')
    pan = skillet()
    pan.parent = root
    pan.rotation_euler.z = 1.07
    root['wall'] = pan['wall']
    oil, _ = hot_oil(pan)
    oil.active_material = translucent('Rapeseed oil film', '#e19c31', .23)
    filling = group('Mushroom filling', parent=root)
    filling['wall'] = pan['wall']
    base = group('Onion and mushrooms', parent=filling)
    base['wall'] = pan['wall']
    onions(base, settled=True)
    _mushrooms(base, heating)
    if heating:
        skillet_hob(pan, Heat.MEDIUM)
    else:
        trivet()
        base.rotation_euler.z = TURN
    return root, filling


def reduce_mushrooms(view):
    pan, filling = _pan(heating=True)
    sauce(pan, 'Mushroom juices', translucent('Released moisture', '#f8cc77', .68),
          lambda f: .54+.71*(ease(f, 24, 49)-ease(f, 52, 76)),
          spread=lambda f: ease(f, 21, 43)-ease(f, 64, 77))
    sizzle(pan, 1, 80, .69)
    stir_layer(filling, 55, 79, TURN)
    sweep(pan, 55, 79, TURN)
    for x in (-7.36, -.94, 6.8):
        curl = steam(pan, x, 1.2, 1.4, 9.84, x)
        for f, size in ((26, 0), (52, 1), (76, .6), (102, 0)):
            scale_at(curl, f, (size,)*3)
    trivet(38)
    cam = camera((0, 0, 0), 64)
    for f in FRAMES:
        lift = ease(f, 78, 84)-ease(f, 94, 100)
        move = ease(f, 81, 98)
        wide = ease(f, 62, 82)-ease(f, 89, 105)
        key(pan, f, (38*move, 0, 3.1*lift))
        frame_camera(cam, f, (-1.6+37*move+8*wide, .6, 3.38), 61+21*wide,
                     44 if view == 'main' else 58)


def _eggs(parent):
    for row in range(8):
        for lane in (-1, 0, 1):
            if lane:
                piece = group('Egg bite', parent=parent)
                i = (row+lane+1)%5
                half = chopped_half(lane, i)
                half.parent = piece
                half.scale = (.77,)*3
                half.location = (0, (.4-.2*i)*LENGTH*.77, .77*half['radius'])
                half.rotation_euler = (0, lane*pi/2, pi/2)
                piece['role'] = 'soft'
            else:
                piece = parsley_section((0, 0, 0), row%5, row%4)
                piece.parent = parent
                piece['role'] = 'soft'
            yield piece, 1.04+1.69*row, 2.71*lane, 0


def _cheese(parent):
    for i, piece in enumerate(islice(grated(parent, yellow=True), 56)):
        row, col = divmod(i, 7)
        yield piece, 1.29+1.67*row, (col-3)*1.48, .23*sin(i)


def _scatter(parent, *, cheese=False, source=None):
    rng = Random(213 if cheese else 6)
    board = feed_board(source, 13, 51, travel=18) if source else None
    for piece, x, y, angle in (_cheese if cheese else _eggs)(parent):
        px = (x-7.15)*1.45+rng.uniform(-.72, .72)
        py = 2.16*y+rng.uniform(-.81, .81)
        py *= .68 if abs(px) > 7 else 1
        yaw = rng.uniform(-pi, pi)
        level = .65+.19*cos(px+py)+(.8 if cheese else .13)
        target = (px, py, max(.56, level))
        if board:
            release = round(13+2.94*(x-1)+rng.uniform(0, 2))
            slide(piece, board, release, x, y, .012, angle, target, yaw, 1.42)
        else:
            piece.location = target
            piece.rotation_euler.z = yaw


def _mix(view, *, cheese=False, seasoning=False):
    pan, filling = _pan()
    combined = group('Egg and parsley', parent=filling)
    combined['wall'] = pan['wall']
    _scatter(combined, source=None if cheese or seasoning else pan)
    if seasoning or cheese:
        combined.rotation_euler.z = -TURN
        next(o for o in filling.children if o != combined).rotation_euler.z -= TURN
    if seasoning:
        sites = []
        for pepper in (False, True):
            shake(pan, sites, pepper=pepper, level=1.33)
    else:
        if cheese:
            _scatter(filling, cheese=True, source=pan)
        turn = TURN if cheese else -TURN
        sweep(pan, 63, 94, turn, depth=.71)
        stir_layer(filling, 63, 94, turn)
    camera((-.9, 1, 3.18), 61, 43 if view == 'main' else 56)


def mix_filling(view):
    sequence(view, (39, _mix), (66, partial(_mix, seasoning=True)), (105, partial(_mix, cheese=True)))
