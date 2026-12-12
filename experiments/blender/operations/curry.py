"""Build successive states of a single skillet of tomato curry."""

from math import cos, sin

from assets.ingredients.tikka import chicken_tikka
from core.materials import tint
from core.motion import ease, key
from core.palette import WATER
from core.primitives import group
from core.timing import LAST
from effects.frying import sizzle
from operations.slide import slide
from operations.spice_mix import add_spoonful, sauce_pool, small_pour
from operations.stir_fry import aromatics, feed_board, fry_station, stir_layer, sweep

PASTE, PASTE_Z = '#b33d15', .83
STIR = 4.28


def loosen_pastes(view):
    pan = fry_station(view)
    layer = aromatics(pan)
    for i in range(4):
        label, color = ('Curry paste', '#e3a221') if i < 2 else ('Tandoori paste', '#982414')
        add_spoonful(layer, label, color, (-1)**i*2.39, 6.86-i*4.86, 11+i*12, .72, 81+i*3)
    small_pour('Water', WATER, (-4.2, -.12, 12.21), lambda f: .76, 49, 64, height=1.42, width=.68)
    sauce = tint(PASTE, [(54, '#e58d29'), (89, PASTE)])
    sauce_pool(pan, sauce, PASTE_Z, 13.82, 54, 91)
    stir_layer(layer, 67, 94, 4.13)
    sweep(pan, 67, 94, 4.13)
    sizzle(pan, 12, 101, PASTE_Z)


def tikka_batch(pan, *, adding=False):
    pieces = group('Cooked tikka', parent=pan)
    pieces['inside'] = pan['wall']
    if adding:
        poses = feed_board(pan, 15, 41, travel=11.6, height=9.39)
    for i in range(12):
        col, row = divmod(i, 3)
        piece = chicken_tikka(pieces, i)
        x = (-9.41, -4.74, 2.06, 7.79)[col]+.51*cos(i*2.4)
        y = (row-1)*5.82+.61*sin(i*1.52)
        loc = x, y, .76
        yaw = .63*sin(i*3.48)
        if adding:
            slide(piece, poses, 15+8*col+row, 1.94+col*3.59, 3.74*(row-1), .016, 0, loc, yaw, 1.74)
        else:
            piece.location = loc
            piece.rotation_euler.z = yaw
    if adding:
        stir_layer(pieces, 56, 95, STIR)
    else:
        pieces.rotation_euler.z = STIR
    return pieces


def heat_tikka(view):
    pan = fry_station(view)
    layer = aromatics(pan)
    layer.rotation_euler.z = 4.13
    sauce_pool(pan, PASTE, PASTE_Z, 13.82, 0, 1)
    tikka_batch(pan, adding=True)
    for f in range(56, 96):
        key(layer, f, rot=(0, 0, 4.13+STIR*ease(f, 56, 95)))
    sweep(pan, 56, 95, STIR)
    sizzle(pan, 4, LAST, PASTE_Z)
