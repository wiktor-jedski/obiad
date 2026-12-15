"""Scatter crisp strips from a moving board; settle on the actual folded grains."""

from math import cos, pi, sin
from random import Random

import bpy
from mathutils import Vector

from assets.cookware.salad_bowl import FLOOR
from assets.ingredients.onion_strip import onion_strip
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key
from operations.crostini import frame_camera
from operations.fold_grains import portions
from operations.slide import slide


def _sweep(dish):
    board = transfer_board(dish)
    poses = {}
    for f in range(1, 106):
        reach, leave = ease(f, 1, 17), ease(f, 72, 94)
        tilt = .38*reach+.28*ease(f, 19, 73)-.64*leave
        x = -3.27+16*(1-reach)+.204*max(0, min(55, f-18))+30*leave
        lip = Vector((x, 0, 10.77+.64*leave))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def scatter(view):
    contents = portions()
    dish = contents[0].parent
    rng = Random(1413)
    poses = _sweep(dish)
    strips = []
    for row in range(7):
        for lane in (-1, 1):
            strip = onion_strip(2*row+int(lane > 0))
            strip['body'] = strip.name
            strip['inside'] = dish['wall']
            strip.rotation_mode = 'ZYX'
            release = 18+row*8+2*(lane > 0)
            x = poses[release][0].x-2.37+rng.uniform(-.24, .24)
            y = lane*(3.28+1.15*sin(3.42*row+lane))
            strip.location = x, y, 0
            strip.rotation_euler.z = pi/2+.63*cos(4.77*row+lane)
            strips.append((strip, release, lane, row))
    graph = bpy.context.evaluated_depsgraph_get()
    settled = [Surface.evaluated(obj, graph) for obj in contents]
    for strip, release, lane, row in strips:
        x, y, _ = strip.location
        z = Surface.evaluated(strip, graph).drop(FLOOR, settled)
        slide(strip, poses, release, 1.15+row*1.91, lane*2.72, .247, pi/2, (x, y, z),
              strip.rotation_euler.z, clearance=.98)
    cam = camera((0, 0, 5), 46)
    for f in range(1, 106):
        close = ease(f, 71, 105)
        frame_camera(cam, f, (6.6-6.6*close, 0, 6.56-2.16*close), 48-5*close,
                     53 if view == 'main' else 68)
