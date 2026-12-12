"""Dip in custard, brown in a skillet and serve two slices in a single layer."""

from functools import partial

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT, Heat
from assets.cookware import dipping_dish, plate, skillet
from assets.ingredients.bread import THICKNESS, crumb, crust, slice_bread
from assets.ingredients.custard import DEPTH, custard
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import arc, group, tube
from core.timing import FRAMES, LAST
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.preheat import skillet_hob
from operations.tong_carry import Grip, carry, grip_pair, turn

HALF = THICKNESS/2
LANE = 5.47
WELL = plate.FLOOR+HALF
COUNTER = -(PLATE_HEIGHT+ELEMENT_Z+ELEMENT_WIRE_RADIUS)
PAN = skillet.FLOOR+HALF
DIP = dipping_dish.FLOOR+HALF+.085
DISH_X = 14.41
PLATE_X = -9.6
SERVE_X = 33.65
CLOSED = .05435
SOAKED = ((1, 1),)
GOLDEN = ((1, 1),)
HALF_BROWN = .51


def _piece(i, *, upper, lower, skin=None, wall=None):
    # The second side dipped becomes the first side fried; preserve its pores
    # and both face colours across cuts while keeping the pivot mid-slice.
    root = group('Slice '+str(i+1))
    bread = slice_bread(root, (0, 0, -HALF), seed=i, bottom=lower, top=upper, side=skin)
    if wall:
        bread['inside'] = wall
    return root


def _dip(x, t):
    if t < 14:
        x, z = carry(t, 10, (x, WELL), (DISH_X, DIP), 6.05)
        return x, z, 0, 0
    if t < 33:
        return DISH_X, *turn(t-14, 15, DIP)
    x, z = carry(t-33, 10, (DISH_X, DIP), (x, WELL), 6.05)
    return x, z, 1, 0


def soak_slices(view):
    plate.plate(PLATE_X)
    dish = dipping_dish.dipping_dish(DISH_X)
    bath = custard(dish)
    grips = []
    for i, start in enumerate((4, 54)):
        x = PLATE_X+(1-2*i)*LANE
        upper = crumb(i, soak=((start+29, 0), (start+33, 1)))
        lower = crumb(i, soak=((start+10, 0), (start+14, 1)))
        root = _piece(i, upper=upper, lower=lower)
        grips.append(Grip(root, start, start+43, partial(_dip, x)))
    grip_pair(*grips, closed=CLOSED, exit_x=PLATE_X-LANE, exit_y=-7.65, exit_frame=105)
    waves = [liquid(tube('Dip ripple', arc(6, a, a+.95, 0), .085, '#fff3bb', dish))
             for a in (.86, 2.45, 4.18, 5.57)]
    # A slice covers about 45% of the well. Displacement lifts the surrounding
    # custard; each wet face carries away about 18 ml after the lift.
    for f in FRAMES:
        depth = DEPTH
        gap = 10
        wave = 0
        for grip in grips:
            t = f-grip.start
            depth -= .106*(ease(t, 10, 15)+ease(t, 29, 34))
            if 7 <= t <= 36:
                gap = grip.pose(t)[1]-HALF-dipping_dish.FLOOR
                wave = ease(t, 9, 17) if t < 24 else ease(t, 28, 36)
        h = depth+.82*max(0, depth-gap)
        scale_at(bath, f, (1, 1, h/DEPTH))
        for ripple in waves:
            key(ripple, f, (0, 0, dipping_dish.FLOOR+h))
            scale_at(ripple, f, (.88+.31*wave,)*3)
            ripple.data.bevel_depth = .4*wave*(1-wave)
            ripple.data.keyframe_insert('bevel_depth', frame=f)
    camera((0, 0, 2.25), 51.2, 55 if view == 'main' else 41)


def _greased_pan():
    pan = skillet.skillet()
    skillet_hob(pan, Heat.MEDIUM_LOW)
    skillet.hot_oil(pan)
    return pan


def _fried(i, first, second=(), wall=None):
    skin = tuple((f, amount*HALF_BROWN) for f, amount in first)
    if second:
        skin += tuple((f, HALF_BROWN+(1-HALF_BROWN)*amount) for f, amount in second)
    return _piece(i, upper=crumb(i, first, soak=SOAKED), lower=crumb(i, second, soak=SOAKED),
                  skin=crust(i, skin), wall=wall)


def _warmth(pan, x, start, end):
    patch = group('Contact oil', (x, 0, 0), pan)
    sizzle(patch, start, end, skillet.FLOOR+.085)
    curl = steam(patch, -.9, 3.45, PAN+HALF, 5.7, x)
    if start > 1:
        scale_at(curl, start, (0,)*3)
        scale_at(curl, start+17, (1,)*3)
    if end < LAST:
        scale_at(curl, end-5, (1,)*3)
        scale_at(curl, end, (0,)*3)


def _cross(source, target, t):
    return *carry(t, 22, source, target, 8.45), 0, 0


def fry_slices(view):
    plate.plate(-SERVE_X).location.z = COUNTER
    pan = _greased_pan()
    grips = []
    for i, start in enumerate((7, 48)):
        x = (1-2*i)*LANE
        end = start+22
        root = _fried(i, ((end, 0), (end+32, 1)))
        grips.append(Grip(root, start, end, partial(_cross, (x-SERVE_X, WELL+COUNTER), (x, PAN))))
        _warmth(pan, x, end, LAST+1)
    grip_pair(*grips, closed=CLOSED, exit_x=-SERVE_X, exit_frame=96, inverted=True)
    camera((-15, 5, 2.65), 72, 43 if view == 'main' else 53)


def _flip(x, t):
    return x, *turn(t, 30, PAN, 8.9)


def flip_slices(view):
    pan = _greased_pan()
    grips = []
    for i, start in enumerate((8, 52)):
        x = (1-2*i)*LANE
        end = start+30
        root = _fried(i, GOLDEN, ((end, 0), (end+22, 1)), wall=pan['wall'])
        grips.append(Grip(root, start, end, partial(_flip, x)))
        _warmth(pan, x, 1, start)
        _warmth(pan, x, end, LAST+1)
    grip_pair(*grips, closed=CLOSED, exit_x=-16, exit_frame=104, inverted=True)
    camera((0, 5.2, 2.6), 61.5 if view == 'main' else 74, 39 if view == 'main' else 55)


def plate_slices(view):
    pan = _greased_pan()
    plate.plate(SERVE_X).location.z = COUNTER
    grips = []
    for i, start in enumerate((9, 56)):
        x = (1-2*i)*LANE
        root = _fried(i, GOLDEN, GOLDEN)
        grips.append(Grip(root, start, start+22, partial(_cross, (x, PAN), (x+SERVE_X, WELL+COUNTER))))
        sizzle(group('Contact oil', (x, 0, 0), pan), 1, start, skillet.FLOOR+.085)
        steam(root, -.9, 3.45, HALF, 5.7, x)
    grip_pair(*grips, closed=CLOSED, exit_x=0, exit_frame=104)
    camera((15, 5, 2.65), 72, 43 if view == 'main' else 53)
