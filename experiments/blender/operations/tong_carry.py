"""Lift, carry and roll slices from the sides with a single pair of grill tongs."""

from collections.abc import Callable
from dataclasses import dataclass
from math import pi

from assets.utensils.grill_tongs import grill_tongs
from core.motion import ease, key
from core.timing import FRAMES, LAST


@dataclass(frozen=True)
class Grip:
    piece: object
    start: int
    end: int
    # Relative frame -> lateral position, centre height, turns in half-revolutions, level wrist.
    pose: Callable[[int], tuple[float, float, float, float]]


def carry(t, duration, source, target, clearance):
    """Clear the vessel lips before travelling; approach each landing vertically."""
    x, z = source
    dx, dz = target
    u = ease(t, .21*duration, .79*duration)
    up = ease(t, 0, .34*duration)
    down = ease(t, .66*duration, duration)
    return x+(dx-x)*u, z+(clearance-z)*up+(dz-clearance)*down


def turn(t, duration, rest, lift=7.65):
    """Straighten the shafts above the rim before turning. One half-turn only."""
    level = ease(t, 0, .25*duration)-ease(t, .75*duration, duration)
    flip = ease(t, .22*duration, .78*duration)
    z = rest+lift*(ease(t, 0, .35*duration)-ease(t, .65*duration, duration))
    return z, flip, level


def grip_pair(first, second, *, closed, exit_x, exit_frame, exit_y=0, inverted=False):
    """The pieces pivot at their centres. Open the jaws before leaving a slice."""
    handle, wrist, jaws = grill_tongs('for slices')
    x1, z1, roll1, _ = first.pose(first.end-first.start)
    x2, z2, _, _ = second.pose(0)
    x3, z3, roll3, _ = second.pose(second.end-second.start)
    for grip in (first, second):
        for f in range(grip.start, grip.end+1):
            x, z, flip, _ = grip.pose(f-grip.start)
            key(grip.piece, f, (x, 0, z), (0, pi*(flip+inverted), 0))
    for f in FRAMES:
        y = 0
        if f < first.start:
            x, z, flip, level = first.pose(0)
            z += 5.3*(1-ease(f, 1, first.start-1))
            opening = 1-ease(f, first.start-2, first.start)
        elif f <= first.end:
            x, z, flip, level = first.pose(f-first.start)
            opening = 0
        elif f < second.start:
            t = f-first.end
            span = second.start-first.end
            x, z = carry(t-1, span-2, (x1, z1), (x2, z2), 8.6)
            flip, level = roll1, 0
            opening = ease(t, 0, 1.5)-ease(t, span-1.5, span)
        elif f <= second.end:
            x, z, amount, level = second.pose(f-second.start)
            flip = roll1+amount
            opening = 0
        else:
            opening = ease(f, second.end, second.end+2)
            x = x3+(exit_x-x3)*ease(f, second.end+4, exit_frame)
            y = exit_y*ease(f, second.end+4, exit_frame)
            z = z3+(7.9-z3)*ease(f, second.end+1, min(second.end+7, LAST))
            flip, level = roll1+roll3, 0
        # When inclined to clear a rim, engage the lower half of each paddle.
        incline = 1-level
        key(handle, f, (x, y, z+.51*incline), (-.318*incline, 0, 0))
        key(wrist, f, rot=(0, pi*flip, 0))
        for jaw, sign in zip(jaws, (-1, 1)):
            # The inner edge recedes slightly as the tilted paddle levels off.
            key(jaw, f, rot=(0, 0, sign*(closed+.00049*level)*(1-opening)))
