"""Roll the skillet onto its low lip and distribute the fruit across the copper roaster."""

from math import cos, sin

from mathutils import Vector

from assets.cookware.roaster import roaster
from assets.cookware.skillet import FLOOR, skillet
from assets.cookware.trivet import trivet
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.apple_skillet import LAYER, PITCH, eighths, fold_onion, onion_layers
from operations.crostini import frame_camera

BASE = .65
FRUIT_Z = BASE+LAYER


def _tilt(f):
    # The low lip travels across the dish. Start and finish on a full cork mat.
    up = ease(f, 1, 13)-ease(f, 93, 105)
    reach = ease(f, 12, 27)-ease(f, 79, 94)
    angle = .97*(ease(f, 13, 30)-ease(f, 79, 94))
    x = PITCH*((f-30)/7-3.5)+3.03
    cx = 39+(x+17.32*cos(angle)+4.37*sin(angle)-39)*reach
    cz = 9.47*up+17.32*sin(angle)+4.37*(1-cos(angle))
    return cx, cz, angle


def _transfer(piece, lane, x, y, depth, yaw=0, stagger=0):
    start = 30+7*lane+stagger
    # Keep adjacent eighths a full pitch apart going up the sloping side.
    for f in range(1, start+1):
        cx, cz, angle = _tilt(f)
        dx = max(0, (f-15)/(start-15))
        local = x-(19.2+x)*dx**1.19
        rise = ease(-local, 11.46, 16.27)
        z = FLOOR+depth+4.71*rise
        pose = Vector((cx+local*cos(angle)-z*sin(angle), y, cz+local*sin(angle)+z*cos(angle)))
        key(piece, f, pose, (0, -angle, yaw))
    target = Vector((x, y, BASE+depth))
    for dt in range(1, 10):
        t = dt/9
        p = pose.lerp(target, t)
        p.z = pose.z+(target.z-pose.z)*(.25*t+.75*t*t)
        key(piece, start+dt, p, (0, -angle*(1-t), yaw))


def apple_bed(*, loading=False, baking=False):
    dish = roaster()
    for strip, lane, col, x, y, a in onion_layers(dish, baking=baking):
        if col in (1, 5):
            x, y = fold_onion(strip, col, lane)
            if loading:
                _transfer(strip, lane, x, y, LAYER)
            else:
                strip.location = (x, y, FRUIT_Z)
            continue
        if loading:
            _transfer(strip, lane, x, y, .23, a, -2+col%2)
        else:
            strip.location = (x, y, BASE+.23)
            strip.rotation_euler.z = a
    for fruit, lane, side, x, y in eighths(dish, baking=baking):
        if loading:
            _transfer(fruit, lane, x, y, LAYER)
        else:
            fruit.location = (x, y, FRUIT_Z)
    return dish


def spread_apples(view):
    pan = skillet()
    trivet(39)
    apple_bed(loading=True)
    cam = camera((0, 0, 0), 86)
    for f in FRAMES:
        x, z, angle = _tilt(f)
        key(pan, f, (x, 0, z), (0, -angle, 0))
        focus = ease(f, 11, 29)-ease(f, 77, 93)
        close = ease(f, 90, 105)
        frame_camera(cam, f, ((1-close)*(19-14*focus), (1-close)*7.4, 5+14*focus),
                     87+4*focus-45*close, (43 if view == 'main' else 54)+27*close, -6+7*close)
