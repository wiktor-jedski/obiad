"""Crack one egg into each prepared well, set the whites and finish the hot pan."""

from math import cos, hypot, sin

from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.ingredients.herbs import parsley
from assets.ingredients.poached_egg import egg, shell
from assets.ingredients.tomato_reduction import LEVEL, WELLS, hollow, texture
from core.materials import finish, linear
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from effects.steam import steam
from operations.slide import slide
from operations.stir_fry import feed_board
from operations.tomato_skillet import _spots, base


def _crack(pan, index, white, yolk, pool):
    start = 1+index*25
    x, y = WELLS[index]
    halves = group('Cracking egg', (x, y, 0), pan)
    for side in (-1, 1):
        part = shell(halves, side)
        part['body'] = part.name
        for f in range(26):
            open_up = ease(f, 5, 14)
            above = 1-ease(f, 0, 5)+ease(f, 16, 25)
            height = 11.6+43*above
            discard = (12 if x > 0 else -12)*ease(f, 16, 25)
            key(part, start+f, (side*open_up*3.47+discard, 0, height), (0, -side*.93*open_up, 0))
    for item in (white, yolk):
        hidden_at(item, start+5, True)
        hidden_at(item, start+6, False)
    for f in range(6, 25):
        fall = ease(f, 8, 19)
        spread = ease(f, 16, 23)
        yoke = ease(f, 9, 20)
        key(white, start+f, (x, y, 11.6-8.5*fall-1.42*spread))
        key(yolk, start+f, (x+.27*sin(index)*spread, y+.22*cos(index)*spread, 11.6-9.49*yoke))
        pool.value = spread
        pool.keyframe_insert('value', frame=start+f)


def _poach(pan, stage):
    for i, (x, y) in enumerate(WELLS):
        white, yolk, pool = egg(pan, i)
        if stage == 19:
            _crack(pan, i, white, yolk, pool)
        else:
            pool.value = 1
            white.location = x, y, 1.68
            yolk.location = x+.27*sin(i), y+.22*cos(i), 2.11
        albumen = finish('Egg white', '#ffedca', .21)
        white.active_material = albumen
        shader = albumen.node_tree.nodes['Principled BSDF'].inputs
        for f in ((20, 45, 70, 95) if stage == 20 else (1,)):
            cooked = stage > 20 or stage == 20 and f >= 70
            if stage == 20 and f == 45:
                color, alpha = '#fff6db', .69
            else:
                color = '#fffdf1' if cooked else '#ffe6ad'
                alpha = 1. if cooked else .43
            for name, value in (('Alpha', alpha), ('Base Color', linear(color)),
                                ('Roughness', .43 if cooked else .21)):
                shader[name].default_value = value
                if stage == 20:
                    shader[name].keyframe_insert('default_value', frame=f+2*i)


def _cover(pan, opening):
    lid = skillet_lid()
    for f in range(1, 41):
        lift = 1-ease(f, 22, 38)
        travel = -61 if opening else 53
        key(lid, 41-f if opening else f, (travel*(1-ease(f, 1, 23)), 0, SKILLET_SEAT+8.45*lift))
    curl = steam(lid, -8.225, 5.95, 2, 6.37, .82)
    for f, s in ((1, 1), (12, 0)) if opening else ((38, 0), (64, 1)):
        scale_at(curl, f, (s,)*3)
    for j in range(3):
        curl = steam(pan, -7+j*6, 4.3, LEVEL+1.23, 8.67, j*1.94)
        for f, s in ((2, 0), (23, 1)) if opening else ((19, 1), (36, 0)):
            scale_at(curl, f, (s,)*3)


def _parsley(pan):
    transfer = group('Parsley board approach', parent=pan)
    key(transfer, 36, (14, 0, 0))
    key(transfer, 48, (0, 0, 0))
    poses = feed_board(transfer, 54, 87, travel=17.9, approach=36)
    points = [p for p in _spots(43, .23) if min(hypot(p[0]-x, p[1]-y) for x, y in WELLS) > 2.45]
    for i, (x, y) in enumerate(points):
        row, col = divmod(i, 6)
        d = min(hypot(x-u, y-v) for u, v in WELLS)
        z = LEVEL+texture(x, y)+hollow(d)+.056
        if d < 3.65:
            z = max(z, 2.28)
        leaf = parsley(transfer, (0, 0, 0), 0)
        leaf['role'] = 'soft'
        slide(leaf, poses, 54+row*6+col%2, 1.1+row*2.03, (col-2.5)*1.75, .064,
              0, (x, y, z), i*1.43%6.28, .96)


def poach(view, *, stage):
    pan = base(view, stage=stage)
    _poach(pan, stage)
    if stage >= 20:
        _cover(pan, stage == 21)
    if stage == 21:
        _parsley(pan)
