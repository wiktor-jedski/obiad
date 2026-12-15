"""Water on half the rim, then a standing fold and seven front-edge pleats."""

from math import cos, pi, sin

import numpy as np

from assets.cookware.saucer import saucer
from assets.ingredients.gyoza import T, gyoza, pleats, sheet
from assets.ingredients.pierogi import ANGLES, RADIUS, THICKNESS, pastry, strip
from assets.ingredients.pork_filling import filled_centre
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import lathe
from core.timing import FRAMES
from effects.liquids import liquid
from operations.pastry import flour_board, shape_poses


def _wet(dough):
    tray = saucer((-9.35, 0, 0))
    liquid(lathe('Sealing water', [(0, .42), (3.33, .42), (3.99, 1.02), (0, 1.02)],
                 WATER, parent=tray))
    brush = pastry_brush()
    radius = RADIUS-.24
    for f in FRAMES:
        a = pi*ease(f, 19, 53)
        travel = ease(f, 8, 18)
        rise = ease(f, 5, 10)-ease(f, 14, 19)+ease(f, 53, 59)
        depart = ease(f, 56, 70)
        z = .57+(THICKNESS-.57)*travel+1.93*rise
        key(brush, f, (-9.35*(1-travel)-radius*cos(a)*travel+12*depart, -radius*sin(a), z))
    # The wet edge travels with the inside surface as both flaps turn up.
    n = 2*T.size
    for i in range(18):
        f = 19+34/pi*np.arccos(1-2*(i+.5)/18)
        wet = tint('#ffdb91', ((f-2, '#ffdb91'), (f, '#74bfd2'), (70, '#74bfd2'), (98, '#f3c375')))
        dough.data.materials.append(wet)
    for face in dough.data.polygons[:-2]:
        rib, across = divmod(face.index, n)
        if across >= n-5:
            face.material_index = 1+min(17, int(18*ANGLES[rib, 0]/pi))


def wet_fold(view):
    flour_board()
    dough = strip('Folding wrapper', sheet(0), pastry(), (0, 0, 0), None)
    _wet(dough)
    shape_poses(dough, range(61, 104, 2), lambda f: sheet(ease(f, 61, 103)), 'Fold')
    filling = filled_centre()
    filling['role'] = 'soft'
    for f in FRAMES:
        wrap = ease(f, 67, 102)
        height = 1-.18*wrap
        key(filling, f, (0, .29*wrap, THICKNESS+1.51*height), (pi, 0, 0))
        scale_at(filling, f, (1+.42*wrap, 1-.36*wrap, height))
    cam = camera((-4.39, .1, 4.14), 26.8, 48 if view == 'main' else 58, 10)
    key(cam, 59, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=59)
    cam.location.x += 4.39
    cam.location.z -= 2.98
    cam.data.ortho_scale = 13.36
    key(cam, 88, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=88)


def pinch_seam(view):
    flour_board()
    dough = strip('Gathered edge', pleats(0), pastry(), (0, 0, 0), None)
    shape_poses(dough, range(3, 74, 2), lambda f: pleats((f-3)/10, True), 'Pinch')
    for i in range(3):
        other = gyoza((-7.78+7.78*i, 5, 0))
        other.rotation_euler.z = .07*cos(i*3)
    cam = camera((0, .16, 1.34), 10.96, 23 if view == 'main' else 43, 5)
    key(cam, 72, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=72)
    cam.location.y += 2.56
    key(cam, 105, cam.location)
    cam.data.ortho_scale = 25.5
    cam.data.keyframe_insert('ortho_scale', frame=105)
