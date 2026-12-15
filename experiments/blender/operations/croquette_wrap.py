"""Press the filling out, tuck the two sides over it, then wind from the near edge."""

from math import pi

import numpy as np
from mathutils import Vector

from assets.cookware.board import board
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.crepe import THICKNESS, crepe
from assets.ingredients.croquette import RADIUS, croquette
from assets.ingredients.croquette_filling import MEAT, MUSHROOM, filling
from assets.utensils.griddle_spatula import spatula
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.wrap import _fold


def _deform(obj, samples, pose):
    basis = obj.shape_key_add(name='Start')
    basis.interpolation = 'KEY_LINEAR'
    keys = obj.data.shape_keys
    keys.use_relative = False
    # Keep the flat rest mesh as the texture reference even if the opening
    # pose of a shot is already folded.
    for i, f in enumerate(samples, 1):
        shape = obj.shape_key_add(name=f'Press {f}', from_mix=False)
        shape.data.foreach_set('co', pose(f).astype('f').ravel())
        shape.interpolation = 'KEY_LINEAR'
        keys.eval_time = i*10
        keys.keyframe_insert('eval_time', frame=f)


def _press(spec, coords, frame):
    x, y, z = coords.T
    mushroom = spec is MUSHROOM
    # The pressure front travels out from the middle in two sweeps. Short
    # grooves follow it, then soften; the bare pastry border stays visible.
    start = 46 if mushroom else 5
    t = np.clip((frame-start)/(94-start)*1.6-.41*np.abs(x)/4.86-.17*(y-spec.centre)/spec.depth, 0, 1)
    t = t*t*(3-2*t)
    sx = 1-(.35 if mushroom else .47)*(1-t)
    sy = 1-(.11 if mushroom else .36)*(1-t)
    sweep = np.exp(-((y-spec.centre-2.7*np.sin(frame*.092))/.73)**2)
    pressure = 1-.28*sweep*np.sin(pi*t)*(.68+.32*np.cos(4*x))
    rounded = np.maximum(.25, 1-.37*((y-spec.centre)/spec.depth)**2*(1-t))
    return np.column_stack((x*sx*rounded, spec.centre+(y-spec.centre)*sy,
                            THICKNESS+(z-THICKNESS)*pressure/(sx*sy*rounded)))


def spread(view, *, spec):
    board()
    crepe(radius=spec.radius)
    body, coords = filling(spec)
    _deform(body, list(range(3, 104, 3)), lambda f: _press(spec, coords, f))
    cam = camera((0, -.54, .74), 34 if view == 'main' else 41, 46 if view == 'main' else 66, 6)
    if spec is MEAT:
        return
    tool = spatula()
    home = cam.location.copy()
    for f in FRAMES:
        arrive = 1-ease(f, 2, 20)
        high = 1-ease(f, 8, 24)
        pull = ease(f, 25, 45)
        leave = ease(f, 44, 63)
        z = THICKNESS+.022+5.25*high
        key(tool, f, (-3.35+9*arrive+6.84*pull+24*leave, spec.centre, z+5*leave))
        key(body, f, (9*arrive, 0, z+.145-THICKNESS-.167*ease(f, 43, 46)))
        wide = 1-ease(f, 48, 77)
        key(cam, f, home+Vector((9.96*wide, -.44*wide, 1.57*wide)))
        cam.data.ortho_scale = (34 if view == 'main' else 41)+13*wide
        cam.data.keyframe_insert('ortho_scale', frame=f)


def _sides(spec, coords, left, right):
    x, y, z = coords.T
    z = z-THICKNESS/2
    for sign, amount in ((-1, left), (1, right)):
        if not amount:
            continue
        # Open out the fold around the broadest part of the mound. At the two
        # empty corners it tapers back to a pressed, double-thickness flap.
        height = spec.dome(spec.centre+(y-spec.centre)*.85)
        radius = .123+.56*height
        # Both arcs spend πr of sheet before returning toward the centre.
        # Keep their tips apart even across the widest chord of the crêpe.
        span = np.sqrt(np.maximum(0, (spec.radius+.18)**2-y*y))
        hinge = np.maximum(5.19-.38*height, (span-pi*radius+.15)/2)
        bent = _fold((sign*x, y, z), radius, amount*pi, hinge, radius.copy())
        x, z = sign*bent[:, 0], bent[:, 2]
    return np.column_stack((x, y, z+THICKNESS/2))


# Radius grows with each lap. Integral ds/r(s) gives a continuous turn at
# the floor contact, while the unrolled tail remains flat on the board.
_SLOPE = .031
_CORE = 1.39


def _turn(spec, t):
    tuck = ease(t, 0, .39)
    advance = ease(t, .35, 1)
    heel = -4.85
    front = heel+(spec.radius+.19-heel)*advance
    radius = _CORE+_SLOPE*(front+spec.radius)
    return tuck, advance, front, radius


def _spiral(spec, folded, t):
    tuck, advance, front, radius = _turn(spec, t)
    x, y, z = folded.T
    # Tightening the parcel packs the doubled edges inward. The high arched
    # areas tuck over the two ends of the filling rather than winding through it.
    overlap = np.clip((z-.4)/.61, 0, 1)
    x = x*(1-.073*tuck)+np.sign(x)*np.maximum(0, 4.93-np.abs(x))*overlap*tuck
    z = z-THICKNESS/2
    packed = np.minimum(z, .32)+np.minimum(.91, np.maximum(0, z-.32))
    z = z+(packed-z)*tuck
    r = _CORE+_SLOPE*(np.minimum(y, front)+spec.radius)
    sweep = np.log(radius/r)/_SLOPE
    bend = np.minimum(sweep, tuck*5.2+advance*11)
    local = radius*np.exp(-bend*_SLOPE)
    remaining = (local-r)/_SLOPE
    a, b = np.sin(bend), np.cos(bend)
    v = np.maximum(y, front)-(local-z)*a-remaining*b
    h = radius-(local-z)*b+remaining*a
    return np.column_stack((x, v-3.8*advance, h+THICKNESS/2))


def _gather(spec, coords, t):
    tuck, advance, front, radius = _turn(spec, t)
    x, y, z = coords.T
    # The broad half-oval of filling is pressed into the core as the leading
    # edge comes up. Turn this core in place with the wrapped inner layer.
    u = (y-spec.centre)/spec.depth
    v = 2*(z-THICKNESS)/spec.height-np.sqrt(np.maximum(0, 1-u*u))
    norm = np.maximum(1, np.hypot(u, v))
    inner = _CORE+_SLOPE*(spec.radius-4.85)
    a = np.log(radius/inner)/_SLOPE
    y1 = front-3.8*advance+1.26*(u*np.cos(a)+v*np.sin(a))/norm
    z1 = radius+THICKNESS/2+1.26*(v*np.cos(a)-u*np.sin(a))/norm
    mix = ease(tuck, 0, .65)
    return np.column_stack((x*(1-.06*mix), y+(y1-y)*mix, z+(z1-z)*mix))


def _batch():
    tray = platter('Completed rolls', (34.22, 0, -2.16))
    for i in range(7):
        row, side = divmod(i, 2)
        piece = croquette('plain', seed=i)
        piece.parent = tray
        piece['body'] = piece.name
        piece.location = (-6.14+12.28*side, 8.7-row*5.81, FLOOR+RADIUS)
        piece.rotation_euler.x = .27*i


def fold(view, *, spec, sides=True, roll=True):
    board()
    sheet = crepe(radius=spec.radius)
    body, food = filling(spec)
    body.parent = sheet
    coords = np.empty((len(sheet.data.vertices), 3), dtype='f')
    sheet.data.vertices.foreach_get('co', coords.ravel())
    side_end = 48 if roll else 97
    start = side_end if sides else 4
    end = 101 if sides else 78
    folded = _sides(spec, coords, 1, 1)

    def parcel(frame):
        if sides and frame <= side_end:
            return _sides(spec, coords, ease(frame, 4, side_end*.54), ease(frame, side_end*.48, side_end))
        return _spiral(spec, folded, (frame-start)/(end-start)) if roll else folded

    _deform(sheet, list(range(3, (end if roll else side_end)+3, 2)), parcel)
    if roll:
        _deform(body, list(range(start, end+3, 2)), lambda f: _gather(spec, food, (f-start)/(end-start)))
    cam = camera((0, -.41, 1.45), 36 if view == 'main' else 42, 48 if view == 'main' else 64, 10)
    if not roll:
        return
    batch = not sides
    if batch:
        _batch()
    home = cam.location.copy()
    for f in FRAMES:
        wind = ease(f, start+.34*(end-start), end)
        reveal = ease(f, 80, 105) if batch else 0
        key(cam, f, home+Vector((20.8*reveal, 8.42*wind-5.8*reveal, 0)))
        cam.data.ortho_scale = (36 if view == 'main' else 42)-15*wind+43*reveal
        cam.data.keyframe_insert('ortho_scale', frame=f)
