"""Brown sliced aromatics, then stir-fry the chicken and vegetables together."""

from math import cos, pi, sin, tau
from random import Random

import bpy

from assets.cookware.skillet import FLOOR
from assets.ingredients.dice import minced_garlic
from assets.ingredients.dicing_grid import COOKED, FRESH, dice
from assets.ingredients.fried_rice import pea, vegetable
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import LAST
from effects.frying import sizzle
from operations.slide import slide
from operations.stir_fry import feed_board, fry_station, stir_layer, sweep

FIRST_TURN = 4.42
SECOND_TURN = 4.67


def _spots():
    rng = Random(231)
    cells = [(r+rng.uniform(-.45, .45), tau*i/n+rng.uniform(-.062, .062))
             for n, r in ((17, 11.92), (13, 8.44), (8, 5.37), (2, 1.94)) for i in range(n)]
    cells.sort(key=lambda p: p[0]*cos(p[1]))
    for i in range(0, len(cells), 5):
        cells[i:i+5] = sorted(cells[i:i+5], key=lambda p: p[0]*sin(p[1]))
    return cells


def _aromatics(pan, adding=False):
    layer = group('Stir-fried aromatics', parent=pan)
    layer['role'] = 'soft'
    if adding:
        poses = feed_board(pan, 12, 42, travel=10.4)

    def brown(raw, cooked):
        return tint(cooked, [(43, raw), (97, cooked)]) if adding else mat(cooked)

    flesh = brown('#ffdfef', '#db8535')
    rings = brown('#b6638d', '#a44a17')
    garlic = brown('#fff1bf', '#f4ad40')
    green = brown('#168048', '#528a28')
    for i, (radius, theta) in enumerate(_spots()):
        row, col = divmod(i, 5)
        yaw = i*1.72
        if (row+col)%3 == 0:
            h = .231
            piece = group('Wilted shallot', parent=layer)
            cyl('Shallot flesh', (0, 0, 0), 1.16, 2*h, flesh, .066, piece, n=32)
            for r in (.51, .87, 1.09):
                tube('Shallot layers', arc(r, 0, tau, h-.02), .063, rings, piece)
        else:
            h = .325
            piece = minced_garlic(layer)
            if (row+col)%3 == 1:
                piece.name = 'Minced jalapeño'
                piece.active_material = green
            else:
                piece.active_material = garlic
        if adding:
            slide(piece, poses, 12+row*4+col%3, 1.01+row*1.78, (col-2)*2.09, h, 0,
                  (radius*cos(theta), radius*sin(theta), FLOOR+h), yaw)
        for f in range(53, LAST+1, 2) if adding else (1,):
            wilt = ease(f, 53, 98) if adding else 1
            move = ease(f, 55, 96) if adding else 1
            a = theta+FIRST_TURN*move*(.55 if radius > 9 else 1)
            key(piece, f, (radius*cos(a), radius*sin(a), FLOOR+h*(1-.32*wilt)),
                (0, 0, yaw+FIRST_TURN*move))
            scale_at(piece, f, (1-.11*wilt, 1-.17*wilt, 1-.32*wilt))
    return layer


def rice_station(view):
    pan = fry_station(view)
    if view == 'high':
        bpy.context.scene.camera.data.ortho_scale = 68
    return pan


def _stir(pan, start, end, angle):
    # Raise the idle turner clear of the higher camera until its approach.
    reach = group('Turner approach', parent=pan)
    key(reach, start-16, (0, 0, 12))
    key(reach, start-7, (0, 0, 0))
    sweep(reach, start, end, angle)


def fry_shallots(view):
    pan = rice_station(view)
    _aromatics(pan, True)
    _stir(pan, 55, 96, FIRST_TURN)
    sizzle(pan, 24, LAST, FLOOR+.13)


def _fillets(pan, adding):
    batch = group('Diced chicken', parent=pan)
    batch['inside'] = pan['wall']
    if adding:
        poses = feed_board(pan, 9, 33, height=9.95, travel=10.84)
        colors = (tint(COOKED, [(36, FRESH), (67, '#ffdcc0'), (97, COOKED)]),
                  tint('#f9c57e', [(36, '#ffb9aa'), (70, '#ffebc1'), (97, '#f9c57e')]))
    else:
        colors = (COOKED, '#f9c57e')
    for row, x in enumerate((-10.8, -7.42, -2.69, 2.69, 7.42, 10.8)):
        ys = (-8.4, -2.46, 0, 2.46, 8.4) if abs(x) < 3 else (-6.5, -3.1, 0, 3.1, 6.5)
        for col, y in enumerate(ys):
            piece = dice(batch, 1+(row+col)%6, 1+col%2, 8, 4, 1.5, chicken=True, colors=colors)
            pos = x+.15*sin(3*col), y+.11*cos(row), FLOOR
            yaw = .62*sin(3.41*col+row)
            if adding:
                slide(piece, poses, 9+row*5+col%2, 1.19+row*2.29, (col-2)*2.13, .01, 0, pos, yaw, 1.02)
            else:
                piece.location = pos
                piece.rotation_euler.z = yaw
    return batch


def _vegetables(pan, adding):
    # A second board approaches from the left, separate from the raw chicken.
    layer = group('Peas and cut vegetables', parent=pan)
    layer.rotation_euler.z = pi
    if adding:
        source = group('Vegetable board approach', parent=pan)
        source.rotation_euler.z = pi
        poses = feed_board(source, 37, 65, height=8.76, travel=11.4, approach=22)
    for i, (r, a) in enumerate(_spots()):
        row, col = divmod(i, 5)
        piece = group('Vegetable cut', parent=layer)
        piece['role'] = 'soft'
        kind = (i+row)%5
        if kind in (0, 1):
            for k, point in enumerate(((-.46, -.41, 0), (.42, -.44, 0), (.01, .41, 0), (.02, -.09, .74))):
                pea(piece, point, i+k)
        else:
            vegetable(piece, (0, 0, 0), (0, 2, 3)[kind-2])
        pos = r*cos(a), r*sin(a), FLOOR+.43
        if adding:
            slide(piece, poses, 37+row*4+col%2, 1.04+row*1.79, (col-2)*2.12, .43, 0, pos, i%3, .92)
        else:
            piece.location = pos
            piece.rotation_euler.z = i%3
    return layer


def chicken_filling(pan, adding=False):
    base = _aromatics(pan)
    meat = _fillets(pan, adding)
    veggies = _vegetables(pan, adding)
    for layer, offset, angle in ((base, 0, SECOND_TURN*.7), (meat, 0, SECOND_TURN),
                                 (veggies, pi, SECOND_TURN*.83)):
        if adding:
            if not offset:
                stir_layer(layer, 72, 101, angle)
            else:
                # The last peas finish falling as the turner reaches this side.
                for f in range(76, 102):
                    key(layer, f, rot=(0, 0, offset+angle*ease(f, 76, 101)))
        else:
            layer.rotation_euler.z = offset+angle
    return base, meat, veggies


def fry_chicken(view):
    pan = rice_station(view)
    chicken_filling(pan, True)
    _stir(pan, 72, 101, SECOND_TURN)
    sizzle(pan, 1, LAST, FLOOR+.17)
