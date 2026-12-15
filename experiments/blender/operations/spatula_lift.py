"""Slip the spatula under each outer edge, for a flip or a side-entry probe."""

from math import atan, pi, tan

from assets.ingredients.beef_patty import CENTRES, HALF, SEARED
from assets.utensils.griddle_spatula import spatula
from assets.utensils.thermometer import thermometer
from core.camera import camera
from core.motion import ease, key
from operations.patty_cooking import (
    PAN_Z,
    RIM_BROWN,
    drippings,
    hot_pan,
    seasoned,
    warmth,
)

TRAVEL = (0, 1, 3, 2)


def _engage(t, lift):
    slide = ease(t, 0, 5)
    d = 5.55-8.49*slide
    angle = .84*(1-slide)
    # The far edge remains grounded while the near edge rides up the blade.
    slope = max(0, (4.99-d)*tan(angle)/10)
    h = .187*ease(t, .14, 1.22)+4.99*slope
    return d, angle, lift+h, -atan(slope)


def _working_pose(t, test):
    up = 6.18*ease(t, 5, 9)
    if test:
        lift = up-6.18*ease(t, 15, 19)
        d, tilt, z, turn = _engage(min(t, 24-t), lift)
        return d, tilt, lift, z, turn
    if t <= 9:
        d, tilt, z, turn = _engage(t, up)
        return d, tilt, up, z, turn
    # An underhand flick imparts a half-turn, the blade leaving below the meat.
    u = min(1., (t-9)/10)
    amount = ease(t, 9, 15)
    return (-2.94+8.49*amount, .84*amount, up-2.45*amount,
            6.367*(1-u)+25*u*(1-u), -pi*ease(t, 9, 19))


def _lift(view, test):
    pan = hot_pan()
    blade = spatula()
    if test:
        probe, needle, hand = thermometer()
        needle['insertions'] = {f'Patty {i+1}': [7+26*j, 18+26*j] for j, i in enumerate(TRAVEL)}
    for j, i in enumerate(TRAVEL):
        x, y = CENTRES[i]
        side = 1 if x > 0 else -1
        start = 1+26*j if test else 1+23*j
        upper = SEARED if test else ((start+19, RIM_BROWN), (start+32, 1))
        root = seasoned(i, upper=upper, pan=pan)
        drippings(pan, x, y)
        warmth(pan, x, y, PAN_Z+HALF, end=start+7)
        warmth(pan, x, y, PAN_Z+HALF, start=start+21)
        for k in range(49 if test else 39):
            t = k*.5
            f = start+t
            d, tilt, lift, z, turn = _working_pose(t, test)
            if test or t <= 15:
                key(blade, f, (x+side*d, y, PAN_Z-HALF+.012+lift),
                    (0, -tilt, 0 if side == 1 else -pi))
            key(root, f, (x, y, PAN_Z+z), (0, side*turn, 0))
            if test:
                push = ease(t, 7.5, 11)-ease(t, 13, 16.5)
                key(probe, f, (x, y-6.29*(1-push), PAN_Z+6.367), (pi/2, 0, 0))
                key(hand, f, rot=(0, 0, 1.75-2.8*ease(t, 10, 13)))
        if j != 3:
            # Unloaded return above the food. Turn the handle toward the cook
            # while changing sides, never through the skillet handle.
            nx, ny = CENTRES[TRAVEL[j+1]]
            a = 0 if x > 0 else -pi
            b = 0 if nx > 0 else -pi
            begin, end = (24, 26) if test else (15, 23)
            for k in range(1, (end-begin)*2):
                t = begin+k*.5
                # On a flip, the airborne patty must finish falling before the
                # edge can cross its lane. Keep the empty blade at lift height.
                u = ease(t, begin+.5 if test else 19, end-.5)
                height = (4.1*ease(t, begin, begin+1) if test else 3.73)*(1-ease(t, end-1, end))
                key(blade, start+t, ((x*(1-u)+nx*u)*(1+5.55/abs(x)), y+(ny-y)*u,
                                     PAN_Z-HALF+.012+height), (0, -.84, a+(b-a)*u))
    camera((0, 3.3, 5.94), 66 if view == 'main' else 74, 35 if view == 'main' else 49, 11)


def flip_patties(view):
    _lift(view, False)


def check_patties(view):
    _lift(view, True)
