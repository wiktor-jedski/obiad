"""Scatter chopped nuts between bakes, finish with parsley and cool on cork."""

from math import cos, hypot, pi, sin

import bpy
from mathutils import Vector

from assets.cookware.trivet import trivet
from assets.ingredients.herbs import parsley
from assets.ingredients.walnut import walnut_piece
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.geometry import Surface
from core.materials import mat, tint
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.set_custard import FINAL_LEVEL, SET_LEVEL, pie
from operations.slide import slide


def _paddle(surface, first, period, count):
    board = transfer_board(surface)
    last = first+period*(count-1)
    poses = {}
    for f in FRAMES:
        enter = 1-ease(f, first-14, first)
        leave = ease(f, last+4, last+19)
        travel = min(1, max(0, (f-first)/(last-first)))
        x = -2.54+14.28*travel+(8 if first < 30 else 58)*enter+24*leave
        lip = Vector((x, 0, 7.72))
        tilt = .43*(1-enter-leave)
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _walnuts(surface, *, scatter=False, baking=False):
    cuts = []
    caramel = ('#aa622c', '#ba7533', '#a35427')
    for row in range(8):
        for col in range(7):
            i = row*7+col
            x = (row-3.5)*2.04+.16*sin(4*i)
            y = (col-3)*2.28+.34*cos(i*4.11)
            if hypot(x, y) > 8.86:
                continue
            root = group('Walnut piece', parent=surface)
            root['body'] = root.name
            root['inside'] = surface.parent['wall']
            sign = -1 if i%2 else 1
            nut = walnut_piece(i, sign, sign)
            nut.parent = root
            nut.location = (-.79*sign, -.52*sign, -min(v.co.z for v in nut.data.vertices))
            angle = .59*sin(4.5*i)
            root.location = (x, y, 0)
            root.rotation_euler.z = angle
            cuts.append((row, col, root, nut, angle))
            if baking:
                raw = nut.active_material
                nut.active_material = tint(raw, [(40, raw.name), (69, caramel[i%3])])
            elif not scatter:
                nut.active_material = mat(caramel[i%3])
    # Lower the kernels to the actual high points of the fractured curds.
    graph = bpy.context.evaluated_depsgraph_get()
    floor = surface.matrix_world.translation.z
    bed = [Surface.evaluated(o, graph) for o in surface.children if o.type == 'MESH']
    poses = _paddle(surface, 17, 9, 8) if scatter else None
    for row, col, root, nut, angle in cuts:
        root.location.z = Surface.evaluated(nut, graph).drop(floor, bed)
        if scatter:
            slide(root, poses, 17+row*9+col%2, .99+1.79*row, (col-3)*1.47, .017,
                  0, root.location.copy(), angle, clearance=.98)


def _herbs(surface, *, scatter=False):
    poses = _paddle(surface, 58, 6, 6) if scatter else None
    for row in range(6):
        for col in range(5):
            i = row*5+col
            x, y = (row-2.5)*2.75+.48*sin(i*3), (col-2)*2.98+.46*cos(4.16*i)
            if hypot(x, y) > 8.94:
                continue
            # Herb fragments rest either on exposed custard or on a kernel.
            on_nut = abs(x/2.04-round(x/2.04)) > .24 and abs(y/2.28-round(y/2.28)) < .22
            z = .87 if on_nut else .21
            leaf = parsley(surface, (x, y, z), i*1.52)
            leaf['role'] = 'soft'
            if poses:
                slide(leaf, poses, 58+6*row+col%2, 1.16+row*2.35, (col-2)*2.01, .07,
                      0, (x, y, z), i*1.52 % (2*pi), clearance=.94)


def scatter_nuts(view):
    pan, surface = pie(stage=1)
    trivet()
    heat_curls(pan, SET_LEVEL, strength=.72)
    _walnuts(surface, scatter=True)
    cam = camera((0, 0, 4), 52)
    for f in FRAMES:
        closer = ease(f, 86, 105)
        frame_camera(cam, f, (6*(1-closer), 0, 4-2*closer), 55-5*closer, 41 if view == 'main' else 56)


def bake_again(view):
    pan, surface = pie(stage=2, baking=True)
    _walnuts(surface, baking=True)
    bake(view, pan, retrieve=False)


def finish_pie(view):
    pan, surface = pie(stage=2)
    _walnuts(surface)
    bake(view, pan, load=False, size=56)
    heat_curls(pan, FINAL_LEVEL, start=25)
    _herbs(surface, scatter=True)


def cool_pie(view):
    pan, surface = pie(stage=2)
    _walnuts(surface)
    _herbs(surface)
    trivet()
    heat_curls(pan, FINAL_LEVEL, end=98)
    key(pan, 1, (0, 5, 6))
    key(pan, 21, (0, 0, 0))
    camera((0, 0, 3.8), 57, 41 if view == 'main' else 55)
