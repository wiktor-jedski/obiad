"""Set down a rounded portion, fold four continuous flaps, invert and uncover."""

from math import pi

import numpy as np
from mathutils import Vector

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT
from assets.cookware.plate import FLOOR as PLATE_FLOOR
from assets.cookware.plate import plate
from assets.ingredients.fried_rice import rice_ball
from assets.ingredients.omelette import CENTRE, THICKNESS, omelette
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.steam import steam
from operations.cook_omelette import egg_pan
from operations.wrap import _fold

RICE_BASE = CENTRE+THICKNESS/2
FOLDS = ((0, 1, 5, 28), (0, -1, 28, 51), (1, 1, 51, 74), (1, -1, 74, 99))


def _parcel(parent):
    egg, coords = omelette(parent)
    egg['body'] = egg.name
    egg.location.z = CENTRE
    egg.rotation_euler.x = -pi
    return egg, coords


def centre_rice(view):
    pan = egg_pan()
    _parcel(pan)
    utensil = skimmer()
    food = rice_ball(pan)
    # The slotted head carries the ball just to the left of the raised tang.
    for f in FRAMES:
        move = 1-ease(f, 9, 44)
        z = RICE_BASE+.43+8.68*(1-ease(f, 24, 58))
        x, y = 16.7*move, -4.7*move
        withdraw = ease(f, 80, 101)
        key(utensil, f, (x+.95+9.85*ease(f, 58, 76)+36*withdraw, y+21*withdraw,
                         z+8.71*ease(f, 72, 89)))
        key(food, f, (x, y, z-.43*ease(f, 65, 76)))
    pan_steam(pan, warming=True)
    camera((1.57, 5.75, 2.71), 62 if view == 'main' else 65, 42 if view == 'main' else 55, 42)


def _shape(coords, f):
    # Work in pan coordinates, undoing the flip for the shape-key data. Radius
    # falls away toward the corners as the first pair of creases nests in the
    # second. Each successive layer clears both the rice and the previous flap.
    p = coords.T.copy()
    p[1:] *= -1
    for axis, side, start, end in FOLDS:
        if f <= start:
            break
        u, v, z = p[axis], p[1-axis], p[2]
        if axis == 0:
            t = np.clip((np.abs(v)-2.55)/3.35, 0, 1)
            tuck = t*t*(3-2*t)
            radius = 1.8-1.62*tuck+.14*(side < 0)
            hinge = 3.99+1.06*tuck
        else:
            radius = 2.38+.2*(side < 0)
            hinge = 4.86
        bend = pi*ease(f, start, end)
        folded = _fold((side*u, v, z), radius, bend, hinge, radius.copy() if axis == 0 else radius)
        p[axis], p[2] = side*folded[:, 0], folded[:, 2]
    p[1:] *= -1
    return p.T.astype('f').ravel()


def enclose_rice(view):
    pan = egg_pan()
    egg, coords = _parcel(pan)
    rice_ball(pan).location.z = RICE_BASE
    egg.shape_key_add(name='Open')
    keys = egg.data.shape_keys
    keys.use_relative = False
    for i, f in enumerate(range(5, 100, 2)):
        if i:
            shape = egg.shape_key_add(name=f'Fold {f}', from_mix=False)
            shape.data.foreach_set('co', _shape(coords, f))
            shape.interpolation = 'KEY_LINEAR'
        keys.eval_time = i*10
        keys.keyframe_insert(data_path='eval_time', frame=f)
    camera((.15, 4.35, 2.31), 58 if view == 'main' else 64, 47 if view == 'main' else 61, 46)


def invert_parcel(view):
    pan = egg_pan()
    pivot = group('Turn over')
    pan['body'] = pan.name
    pan.parent = pivot
    egg, coords = _parcel(pivot)
    folded = _shape(coords, 105)
    egg.data.vertices.foreach_set('co', folded)
    egg.data.update()
    rice_ball(pivot).location.z = RICE_BASE
    serving = plate()
    serving['body'] = serving.name
    serving.parent = pivot
    seat = CENTRE-min(folded[2::3])+THICKNESS/2+PLATE_FLOOR
    table = -PLATE_HEIGHT-ELEMENT_Z-ELEMENT_WIRE_RADIUS
    for x in (-2.4, 1.37):
        trail = steam(serving, x, 1.56, seat-CENTRE, 6.72, x)
        scale_at(trail, 79, (0,)*3)
        scale_at(trail, 96, (1,)*3)
    cam = camera((0, 5.1, 5.46), 73, 36 if view == 'main' else 51, 29)
    origin = cam.location.copy()
    for f in FRAMES:
        cover = ease(f, 2, 25)
        turn = ease(f, 37, 64)
        move = ease(f, 32, 70)
        lift = 20.6*(ease(f, 25, 45)-ease(f, 57, 79))
        remove = ease(f, 79, 104)
        z = lift+(seat+table)*ease(f, 50, 79)
        key(pivot, f, (39*move, 0, z), (0, pi*turn, 0))
        key(serving, f, (18*(1-cover), 0, seat+12*(1-cover)), (0, pi, 0))
        key(pan, f, (-66*remove**1.65, 19*remove**1.65, -11*ease(f, 79, 94)))
        follow = 1-ease(f, 93, 105)
        key(cam, f, origin+Vector((39*move, -5.1*(1-follow), lift*.91-5.25*(1-follow))))
        cam.data.ortho_scale = 41+32*follow+6*lift/20.6
        cam.data.keyframe_insert('ortho_scale', frame=f)
