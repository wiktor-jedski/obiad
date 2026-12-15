"""Oil, brown and turn pork cubes, then add separated sweet onion crescents."""

from math import cos, pi, sin, tau

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.onion_strip import onion_strip
from assets.ingredients.pork_fillet import PINK, SEARED, fillet
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key, scale_at
from core.primitives import group
from effects.frying import pan_steam, sizzle
from operations.oil import drizzle
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep


def station(view, heat=Heat.MEDIUM, *, heating=False, wide=False):
    pan = skillet()
    skillet_hob(pan, heat)
    pan_steam(pan, warming=heating)
    camera((3 if wide else 1, 4.7, 4), 78 if wide else 65, 41 if view == 'main' else 53,
           11 if heat in (Heat.TO_LOW, Heat.TO_MEDIUM) else 27)
    layer = group('Stew ingredients', parent=pan)
    layer['inside'] = pan['wall']
    return pan, layer


def _transfer(layer):
    # The board and its load share the approach so their contact is preserved
    # even between keyed frames. Only the empty board withdraws.
    approach = group('Bring loaded board', parent=layer.parent)
    key(approach, 17, (58, 0, 0))
    key(approach, 31, (0, 0, 0))
    layer.parent = approach
    pivot = group('Pork board', parent=approach)
    pivot['body'] = pivot.name
    carrier = board()
    carrier.parent = pivot
    carrier.location.x = 13
    carrier.rotation_euler.z = -pi/2
    poses = {}
    for f in range(1, 88):
        reach, leave = ease(f, 17, 31), ease(f, 70, 87)
        tilt = .42*reach+.12*ease(f, 37, 70)-.52*leave
        lip = Vector((-4.8+18.47*ease(f, 37, 70)+58*leave, 0, 9.71))
        key(pivot, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _roll(cube, points, start, x, y, yaw):
    # Roll about the long axis, seating on the current low edge at each angle.
    for f in range(start, 104):
        t = ease(f, start, 103)
        angle = tau*t
        c, s = cos(angle), sin(angle)
        height = -min(b*s+z*c for _, b, z in points)
        shift = 1.77*s
        key(cube, f, (x-shift*sin(yaw), y+shift*cos(yaw), FLOOR+height+.2*sin(t*pi)),
            (angle, 0, yaw))


def meat(layer, *, poses=None):
    if poses:
        blank = fillet(None, 1, 1)
        bpy.context.view_layer.update()
        points = Surface.evaluated(blank, bpy.context.evaluated_depsgraph_get()).points.tolist()
        bpy.data.objects.remove(blank, do_unlink=True)
    for i in range(15):
        col, row = divmod(i, 3)
        release = 37+8*col+row-1
        cube = fillet(layer, 1, 1, color=PINK if poses else SEARED, index=i,
                      browning=release+16 if poses else None)
        cube['body'] = cube.name
        # Leave a channel for the wooden paddle just in front of centre.
        x = (col-2)*4.91+.24*cos(i*3)
        y = (row-1)*6.66+.43*sin(i) if i != 6 else -10.73
        yaw = .39*sin(2.1*i+.71)
        if poses:
            slide(cube, poses, release, 3.87+3.76*col, (row-1)*5.31, .06, 0,
                  (x, y, FLOOR), yaw, 1.77)
            _roll(cube, points, release+12, x, y, yaw)
        else:
            cube.location = x, y, FLOOR
            cube.rotation_euler.z = yaw


def sear(view):
    pan, layer = station(view, Heat.TO_MEDIUM, heating=True, wide=True)
    oil, gleams = hot_oil(pan)
    bottle = drizzle((3, 0, 16.8), lambda f: FLOOR+.07*ease(f, 12, 30),
                     start=7, end=23, width=.83, ripples=True)
    # Pour from the left so the cruet clears the approaching board.
    bottle.parent = group('From left')
    bottle.parent.rotation_euler.z = pi
    bpy.data.objects['Oil stream'].parent = bottle.parent
    key(bottle.parent, 24, (0, 0, 0))
    key(bottle.parent, 35, (-48, 0, 9))
    for f in range(1, 40):
        spread = ease(f, 12, 37)**.5
        for obj in (oil, *gleams):
            scale_at(obj, f, (spread,)*3)
    meat(layer, poses=_transfer(layer))
    sizzle(pan, 44, 105, .58)


def moons(layer, *, poses=None, level=.78):
    for i in range(24):
        col, row = divmod(i, 4)
        strand = onion_strip(i, strips=False, cooking=(44, 105) if poses else None)
        strand.parent = layer
        strand['role'] = 'soft'
        x = (col-2.5)*3.76
        y = (row-1.5)*(6.02+.4*cos(col))
        yaw = .67*sin(i*2.42)
        if poses:
            strand.rotation_mode = 'ZYX'
            slide(strand, poses, 18+6*col+row, 1.28+2.42*col, (row-1.5)*2.65,
                  .24, pi/2, (x, y, level), yaw, 1.21)
        else:
            strand.location = x, y, level
            strand.rotation_euler.z = yaw


def fry_onion(view):
    pan, layer = station(view, wide=True)
    hot_oil(pan)
    meat(layer)
    moons(layer, poses=feed_board(pan, 15, 52, travel=16))
    sizzle(pan, 4, 105, .58)
    stir_layer(layer, 74, 97, 2.57)
    sweep(pan, 74, 97, 2.57, depth=1.86)
    paddle = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    board_path = next(obj for obj in pan.children if obj.name == 'Maple board')
    for obj, first, last, offset in ((paddle, 58, 68, (0, 0, 19)),
                                     (board_path, 74, 62, (19, 0, 0))):
        path = group('Utensil travel', parent=pan)
        obj.parent = path
        key(path, first, offset)
        key(path, last, (0, 0, 0))
