"""Butter and oil, then two successive boardfuls of aromatics for a braise."""

from math import cos, sin, tau
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.trivet import trivet
from assets.ingredients.butter import GOLD, pat
from assets.ingredients.celery import celery_leaf, stalk_piece
from assets.ingredients.citrus_peel import lemon_strip
from assets.ingredients.dice import minced_garlic, onion_dice
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import box, cyl, group
from core.timing import FRAMES, LAST
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep

BED = FLOOR+.74


def _melt(pan, adding):
    pool = liquid(cyl('Butter and oil', (0, 0, FLOOR+.071), 13.94, .14, GOLD, .04, pan, n=96))
    if not adding:
        return
    scale_at(pool, 1, (.76, .76, .44))
    scale_at(pool, 39, (1, 1, 1))
    for i, (x, y) in enumerate(((-6, 2), (-2, -4), (3, 3))):
        butter = pat(pan, (x, y, FLOOR+.61), (4.1, 3.2, 1.21))
        butter.rotation_euler.z = x
        for f in range(1, 42):
            left = 1-ease(f, 2+i, 31+i*4)
            scale_at(butter, f, (left**.4, left**.4, left))
            key(butter, f, (x, y, FLOOR+.61*left))


def _dice(layer, adding):
    poses = feed_board(layer, 13, 46, travel=13.7, height=11) if adding else None
    flesh = tint('#ecc07b', [(48, '#fff1cb'), (92, '#ecc07b')]) if adding else '#ecc07b'
    rng = Random(82)
    spots = [(r*cos(i*tau/n), r*sin(i*tau/n))
             for r, n in ((12.35, 29), (9.94, 24), (7.66, 17), (5.14, 11), (2.43, 6), (0, 1))
             for i in range(n)]
    spots.sort()
    for k in range(0, len(spots), 8):
        spots[k:k+8] = sorted(spots[k:k+8], key=lambda xy: xy[1])
    for i, (x, y) in enumerate(spots):
        row, col = divmod(i, 8)
        yaw = rng.uniform(-1.7, 1.7)
        if i%10 == 3:
            piece, height, depth = celery_leaf(layer, tier=i%3), 0, .11
        elif i%3 == 0:
            piece, height, depth = stalk_piece(layer), 0, 1
        elif i%3 == 1:
            piece, height, depth = onion_dice(layer, pulp=flesh), .56, 1.16
        else:
            piece = box('Carrot dice', (0, 0, 0), (1.15, 1.12, 1.11), '#f97c23', .16, layer)
            height, depth = .555, 1.11
        piece['role'] = 'soft'
        if adding:
            slide(piece, poses, 13+3*row+col%3, .92+row*1.25, 1.32*(col-3.5), height,
                  0, (x*.74, y*.69, FLOOR+height), yaw)
        for f in range(56, 100, 2) if adding else (1,):
            t = ease(f, 56, 98) if adding else 1
            h = 1-t*(1-min(1, (BED-FLOOR)/depth))
            angle = 4.65*t*(1-.0017*(x*x+y*y))
            px, py = x*(.74+.26*t), y*(.69+.31*t)
            key(piece, f, (px*cos(angle)-py*sin(angle), px*sin(angle)+py*cos(angle),
                           FLOOR+height*h), (0, 0, yaw+4.65*t))
            scale_at(piece, f, (1, 1, h))


def _lemon_and_garlic(layer, adding):
    if adding:
        carrier = group('Board retreat', parent=layer)
        poses = feed_board(carrier, 10, 28, height=11)
        key(carrier, 38, (0, 0, 0))
        key(carrier, 56, (63, 0, 0))
    for i in range(18):
        if i < 16:
            row, col = divmod(i, 4)
            piece = minced_garlic(layer)
            piece['role'] = 'soft'
            args = 10+2*row, 1.1+row*1.22, 1.43*(col-1.5), .325
            dest = (1.59*(row-1.5)-2, 2.88*(col-1.5), BED-.19)
            yaw = i*1.7
        else:
            piece = lemon_strip(layer)
            args = 23+5*(i-16), 8.3+2.12*(i-16), 0, 0
            dest = (1.9+3.45*(i-16), 2*(i-16)-1, BED-.06)
            yaw = .39 if i == 16 else -.15
        if adding:
            slide(piece, poses, *args, 0, dest, yaw)
        else:
            piece.location = dest
            piece.rotation_euler.z = yaw


def vegetables(pan, *, stage=None):
    _melt(pan, stage == 1)
    layer = group('Soffritto', parent=pan)
    _dice(layer, stage == 1)
    if stage != 1:
        _lemon_and_garlic(layer, stage == 2)
        if stage == 2:
            stir_layer(layer, 43, 68, 3.9)
        else:
            layer.rotation_euler.z = 3.9


def soften(view, *, stage):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)
    vegetables(pan, stage=stage)
    first = stage == 1
    sweep(None, 56 if first else 43, 96 if first else 68, 4.65 if first else 3.9, depth=FLOOR+.19)
    sizzle(pan, 17, LAST, FLOOR+.17)
    for x in (-7.1, -.8, 6.4):
        vapor = steam(pan, x, 6, BED, 9.5+sin(x), x)
        if first:
            scale_at(vapor, 42, (0,)*3)
            scale_at(vapor, 87, (1,)*3)
    cam = camera((3, 0, 5), 57 if view == 'main' else 61, 49 if view == 'main' else 64, 4)
    if not first:
        trivet(34)
        base = cam.location.copy()
        for f in FRAMES:
            move = ease(f, 76, 100)
            key(pan, f, (34*move, 0, 3*(ease(f, 71, 79)-ease(f, 97, 104))))
            key(cam, f, (base.x+19*move, base.y, base.z))
            cam.data.ortho_scale = 61+11*move
            cam.data.keyframe_insert('ortho_scale', frame=f)
