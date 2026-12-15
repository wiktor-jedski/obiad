"""Empty the wire colander, warm, fold in both reserved plates and serve a portion."""

from math import cos, pi, sin

import bpy

from assets.cookware import plate
from assets.cookware.pasta_pot import HEIGHT, WIRE, colander
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.cookware.trivet import trivet
from assets.ingredients.penne import RADIUS, penne
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.steam import steam
from operations.crostini import frame_camera
from operations.gyros_skillet import load, place, position, station, stir, tip_load
from operations.penne import basket_spots
from operations.skimmer_portions import PLATE_X, transfer


def _pasta(pan, *, adding=False):
    layer = group('Warmed pasta', parent=pan)
    layer['role'] = 'soft'
    tubes, targets = [], []
    for i, spot in enumerate(basket_spots()):
        tube = penne(layer)
        tubes.append(tube)
        shelf, index = divmod(i, 48)
        col, row = divmod(index, 12)
        x = (col-1.5)*4.27+.45*sin(i)+.84*cos(row*2.7)
        y = (row-5.5)*1.61+.28*cos(i)
        a = shelf*1.43+.06*sin(row*1.17)
        target = (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), FLOOR+RADIUS*(1+2*shelf))
        turn = a+.42*sin(i*1.71)
        targets.append((target, turn))
        if adding:
            x, y, z, angle = spot
            tube.location, tube.rotation_euler.z = (x, y, z), angle
        else:
            tube.location, tube.rotation_euler.z = target, turn
    if adding:
        basket = group('Draining insert')
        grid = colander()
        grid.parent = basket
        grid.rotation_euler.z = pi/2
        tip_load(basket, tubes, targets, 14, 48, radius=WIRE, height=HEIGHT, lip_z=20.1, margin=1.5)
    return tubes


def warm(view):
    pan = station(view, wide=True)
    tubes = _pasta(pan, adding=True)
    stir(pan, tubes, 62, 98, depth=.84)
    sizzle(pan, 30, 105, FLOOR+.18)
    cam = bpy.context.scene.camera
    for f in FRAMES:
        close = ease(f, 53, 73)
        frame_camera(cam, f, (6-3*close, 5, 14-9*close), 82-17*close, 42 if view == 'main' else 57, 14)


def _assembled(pan, *, adding=False):
    food = _pasta(pan)
    for veg, start, end in ((False, 13, 30), (True, 56, 73)):
        pieces = load(pan, veg, done=True)
        targets = []
        for i in range(len(pieces)):
            (x, y, z), a = position(i, veg)
            if veg:
                x, y = -y, x
                a += pi/2
            targets.append(((x, y, z+4*RADIUS), a))
        if adding:
            dish = plate.plate()
            place(pieces, veg, plated=True)
            tip_load(dish, pieces, targets, start, end, radius=plate.INTERIOR[-1][0],
                     height=plate.INTERIOR[-1][1], exit_y=47 if not veg else 0)
        else:
            for piece, (pos, turn) in zip(pieces, targets, strict=True):
                piece.location, piece.rotation_euler.z = pos, turn
        food.extend(pieces)
    return food


def combine(view):
    pan = station(view, wide=True)
    cam = bpy.context.scene.camera
    for frame, width, z in ((1, 76, 8.5), (72, 76, 8.5), (95, 65, 5)):
        frame_camera(cam, frame, (4, 5, z), width, 43 if view == 'main' else 56, 17)
    pieces = _assembled(pan, adding=True)
    stir(pan, pieces, 82, 104, depth=1.98)
    sizzle(pan, 15, 105, FLOOR+.18)


def serve(view):
    trivet()
    pan = skillet()
    hot_oil(pan)
    pan_steam(pan, warming=False)
    pieces = _assembled(pan)
    dish = plate.plate(PLATE_X)
    spoon = skimmer()
    for j, side in enumerate((-1, 1)):
        batch = []
        for piece in pieces:
            x, y, z = piece.location
            if y > -1.42 or not 0 < side*x < 9.5:
                continue
            angle = .4+.17*side
            u, v = x*.86, y+5.73+.45*side
            dest = PLATE_X+u*cos(angle)-v*sin(angle), v*cos(angle)+u*sin(angle), z+plate.FLOOR-FLOOR
            batch.append((piece, dest, piece.rotation_euler.z+angle, z-FLOOR))
        transfer(spoon, 1+47*j, 38, batch, (side*4.77, -6.31), (PLATE_X+side*3.93, 0))
        vapor = steam(dish, 3.2*side, 2.1, 4.3, 5.37, 2.7*j)
        scale_at(vapor, 30+47*j, (0,)*3)
        scale_at(vapor, 44+47*j, (1,)*3)
    key(spoon, 92, (PLATE_X+8, 24, 21), (0, 0, 0))
    key(spoon, 105, (PLATE_X+24, 43, 26), (0, 0, 0))
    cam = camera((15, 0, 4), 85)
    for f in FRAMES:
        close = ease(f, 82, 104)
        frame_camera(cam, f, (17+(PLATE_X-17)*close, 4-4*close, 4-2*close), 85-51*close,
                     47 if view == 'main' else 62, 3)
