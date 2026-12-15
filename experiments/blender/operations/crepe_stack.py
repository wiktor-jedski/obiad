"""Draw a crêpe off a tipped pan over the growing stack. Cover or dress the plate."""

from functools import partial
from math import cos, sin

import bpy
import numpy as np

from assets.cookware.crepe_pan import RIM
from assets.cookware.glass_lid import wide_lid
from assets.cookware.plate import FLOOR, INTERIOR, plate
from assets.ingredients.crepe import THICKNESS, crepe
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.baked_toppings import _walnuts
from operations.crepe_heat import BASE, oil_film, warm_pan
from operations.crepe_pour import pour
from operations.crepe_turn import cook
from operations.crostini import frame_camera
from operations.french_toast import COUNTER
from operations.pastry import shape_poses
from operations.prep_sequence import sequence

PLATE = -30.4
PITCH = THICKNESS+.002


def _dish(x, radius, count, spinach):
    dish = plate(x, glaze='#d4ece6')
    dish.location.z = COUNTER
    if count:
        bottom = crepe(dish, radius=radius, spinach=spinach)
        bottom.location.z = FLOOR
        bottom['body'] = bottom.name
        # Carry the outer few millimetres of the wider crêpe up the plate slope.
        for v in bottom.data.vertices:
            v.co.z += _edge(v.co.x, v.co.y)
        for i in range(1, count):
            layer = bottom.copy()
            bpy.context.scene.collection.objects.link(layer)
            layer['body'] = layer.name
            layer.location.z += i*PITCH
            layer.rotation_euler.z = 2.4*i
    return dish


def _edge(x, y):
    return np.interp(np.hypot(x, y), *zip(*INTERIOR))-FLOOR


def _slide(view, *, diameter, count, covered=False):
    r = diameter/2
    radius = r-2
    _dish(PLATE, radius, count, covered)
    rest = COUNTER+FLOOR+count*PITCH
    pan = warm_pan(diameter)
    pivot = group('Pan tilt')
    pan.parent = pivot
    pan.rotation_euler.z = -.16
    oil_film(pan, radius+.23)
    sheet = crepe(radius=radius, spinach=covered)
    xyz = np.empty((len(sheet.data.vertices), 3), dtype=np.float32)
    sheet.data.vertices.foreach_get('co', xyz.ravel())
    xyz[:, 2] += BASE
    sheet.data.vertices.foreach_set('co', xyz.ravel())
    x, y = xyz[:, :2].T
    rim_x = -np.sqrt(r*r-y*y)
    seat = rest+_edge(x, y)
    cam = camera((0, 0, 0), 74)
    end = 60 if covered else 84
    if covered:
        lid = wide_lid(13.94)

    def movement(f):
        approach = ease(f, 6, 24)
        return_pan = ease(f, end, end+19)
        tipped = approach-return_pan
        angle = .62*tipped
        shift = (2*r+9)*ease(f, 24, end)
        # Draw the lip back as the leading edge lays down. The moving pan
        # never crosses the deposited part of the sheet or the plate rim.
        lip = PLATE-r+2.7+shift
        px = tipped*(lip+r*cos(angle)+RIM*sin(angle))
        lift = 4*(ease(f, 1, 7)-ease(f, 11, 24)+ease(f, end, end+6)-ease(f, end+13, end+19))
        pz = tipped*(rest+2.96+r*sin(angle)-RIM*cos(angle))+lift
        return px, pz, angle, shift

    # Keep a common rigid pose through the lift, even when the sequence
    # samples the motion between frames. Unroll in that final local frame.
    release_x, release_z, tilt, _ = movement(24)
    c, s = cos(tilt), sin(tilt)

    def pose(f):
        px, pz, a, shift = movement(f)
        u = x-shift
        q = u-rim_x
        # The sheet runs up the flared wall, bends round the polished edge,
        # then hangs down from each point on the curved lip to the plate.
        rho = np.hypot(np.maximum(u, rim_x), y)
        bend = np.clip((rho-r+1.84)/1.66, 0, 1)
        h = BASE+(RIM+.29-BASE)*bend*bend*(3-2*bend)
        on_pan = px+u*cos(a)-h*sin(a)
        z = pz+u*sin(a)+h*cos(a)
        fall = np.minimum(q, 0)
        z += (.79-sin(a))*fall
        blend = np.clip(-fall*.79/np.maximum(.05, z-.79*fall-seat), 0, 1)
        xx = on_pan+(PLATE+x-on_pan)*blend
        zz = np.where(q < 0, np.maximum(z, seat), z)
        # Solidify offsets along the sheet normal, which turns from the pan's
        # normal to the upward plate normal as each section lands.
        dx = xx-release_x-THICKNESS*s*(1-blend)
        dz = zz-release_z+THICKNESS*(c*(1-blend)+blend)
        return np.column_stack((c*dx+s*dz, y, -s*dx+c*dz))

    # Keep neighbouring shapes within a centimetre of travel: at higher
    # speed a chord between two poses would cut through the rolled rim.
    peak_speed = 1.5*(2*r+9)/(end-24)
    samples = int(np.ceil(peak_speed))
    frames = [k/samples for k in range(24*samples, end*samples+1)]
    shape_poses(sheet, frames, pose, 'Slide')
    for f in FRAMES:
        px, pz, angle, _ = movement(f)
        key(pivot, f, (px, 0, pz), (0, -angle, 0))
        if f <= 24:
            key(sheet, f, (px, 0, pz), (0, -angle, 0))
        close = ease(f, end+14, min(end+28, 105))
        follow = ease(f, 5, 23)-ease(f, 36, end)
        frame_camera(cam, f, (-11-19*close-9*follow, 3-3*close, 8-5*close),
                     82-40*close, (33 if view == 'main' else 45)+7*close)
        if covered:
            lower = ease(f, 86, 102)
            key(lid, f, (PLATE-47*(1-ease(f, 71, 87)), 0, COUNTER+1.9+7*(1-lower)))


def _topping(view):
    dish = _dish(0, 11.5, 3, False)
    surface = group('Serving surface', (0, 0, FLOOR+3*PITCH), dish)
    _walnuts(surface, scatter=True)
    cam = camera((0, 0, 0), 49)
    for f in FRAMES:
        zoom = ease(f, 86, 105)
        frame_camera(cam, f, (3*(1-zoom), 0, 3-2*zoom), 47-11*zoom, 42 if view == 'main' else 58)


def serve(view):
    sequence(view, (51, partial(_slide, diameter=27, count=2)), (105, _topping))


def stack(view, *, diameter, count, level=None, covered=False):
    if covered:
        _slide(view, diameter=diameter, count=count, covered=True)
        return
    sequence(view, (28, partial(_slide, diameter=diameter, count=0)),
             (50, partial(pour, diameter=diameter, level=level)),
             (74, partial(cook, diameter=diameter, setting=True, turning=True)),
             (105, partial(_slide, diameter=diameter, count=count)))
