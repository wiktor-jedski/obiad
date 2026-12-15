"""Track a moving low lip; conserve the initial charge until liquid reaches it."""

from math import cos, pi, sin

import bpy

from assets.cookware.trivet import trivet
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import CUTTER_HALF_HEIGHT, horizontal_cut
from operations.pour import flow, tip_angles, volume


def _limit(amount, upper, remaining):
    lo = 0.
    for _ in range(18):
        mid = (lo+upper)/2
        if remaining(mid) > amount:
            lo = mid
        else:
            upper = mid
    return upper


def from_pan(source, name, color, ml, impact, surface, start, end, *, width=.83, flight=5):
    """Pour to the right, returning the pan upright beside the receiving dish."""
    rest_x = -43
    trivet(rest_x)
    source.rotation_euler.z = pi/2
    axis = group('Pour axis')
    source.parent = axis
    cavity = list(bpy.data.objects[source['wall']]['cavity'])
    radius, height = cavity[-1]
    plane = horizontal_cut(name, [(0, cavity[0][1]), *cavity, (0, height)], color, source)
    profile = [(r, h-height) for r, h in cavity]
    contact = _limit(ml, pi/2, lambda a: volume(profile, a, 0))
    angles = tip_angles(profile, start, end, contact)

    def lip(f):
        x, y = impact(f)
        return x-3.1, y, 16

    for f in FRAMES:
        reach, leave = ease(f, 1, start), ease(f, end+2, end+18)
        tilt = angles.get(f, contact*reach if f < start else pi/2*(1-leave))
        x, y, z = lip(f)
        move = ease(f, .38*start, start)-leave
        raised = ease(f, 1, .52*start)-ease(f, end+12, end+18)
        z = height+(z-height)*raised
        cx = rest_x+(x-rest_x-radius*cos(tilt)-height*sin(tilt))*move
        cz = z+radius*sin(tilt)-height*cos(tilt)
        key(axis, f, (cx, y*move, cz), (0, tilt, 0))
        head = _limit(ml, height+radius, lambda h, a=tilt: volume(profile, a, h)) if f < start else 0
        level = z-head if f < end else -2
        key(plane, f, (cx, y*move, level-CUTTER_HALF_HEIGHT))
    flow(name+' stream', color, lip, 3.1, surface, width, angles, flight, ripples=False)
