"""Pour cream, scatter herbs, dispense vinegar and retrieve a bay leaf."""

from math import atan, cos, pi, sin

from assets.cookware.mixing_bowl import BOWL_INNER, CREAM_LEVEL, mixing_bowl
from assets.cookware.saucer import saucer
from assets.ingredients.herbs import parsley
from assets.ingredients.vinegar import vinegar_bottle, vinegar_drop
from assets.utensils.herb_board import herb_board
from assets.utensils.herb_tongs import herb_tongs
from core.motion import ease, key, scale_at
from core.palette import SOUR_CREAM
from core.timing import FRAMES, LAST
from effects.liquids import horizontal_cut, set_level
from effects.simmer import ripple, swirl
from operations.pan_ingredients import COOKED
from operations.pour import flow, tip

BAY = (-2.32, -3.68, .035)
YAW = -.52


def pour_cream(surface, level_at):
    vessel = mixing_bowl()
    radius, height = BOWL_INNER[-1]
    plane = horizontal_cut('Cream to pour', [(0, BOWL_INNER[0][1]), *BOWL_INNER, (0, height)], SOUR_CREAM, vessel)
    start, end = 19, 53
    contact = atan((height-CREAM_LEVEL)/radius)
    lip = (-4.8, -.41, 10.8)
    angles = tip(vessel, plane, BOWL_INNER, lip, contact, start, end,
                 approach=1, retreat=(end, 76), offset=-3.46)
    flow('Sour cream stream', SOUR_CREAM, lip, 2.42, level_at, 1.41, angles, 5)
    for i in range(3):
        swirl(surface, i)


def scatter(surface, sprigs):
    tray = herb_board()
    for i, xy in enumerate([(-3.79, 1.32), (3.39, -3.38), (.09, 4.19)]):
        sprigs.append(parsley(surface, (*xy, .02), i*1.46))
    # Carry the board's tilt into the free flight, then flatten each sprig on landing.
    for f in FRAMES:
        tilt = .49*(ease(f, 2, 22)-ease(f, 48, 76))
        edge = -5.15-1.6*(1-ease(f, 2, 22)+ease(f, 48, 76))
        key(tray, f, (edge, 0, 10.04), (0, tilt, 0))
    for i, herb in enumerate(sprigs):
        # Turn in the board's plane before applying its tilt.
        herb.rotation_mode = 'ZYX'
        landing = herb.location.copy()
        angle = herb.rotation_euler.z
        lane = (1.75, -1.76, 0)[i%3]
        start = 8+i*5
        for f in FRAMES:
            tilt = .49*ease(f, 2, 22)
            u, fall = ease(f, start, start+15), max(0, min(1, (f-start-15)/16))
            d = (2.42+3.89*(i//3))*(1-u)-1.12*u
            x = -5.15-1.6*(1-ease(f, 2, 22))-d*cos(tilt)
            z = 10.04 + .14 + d*sin(tilt)
            sink = .26*ease(f, 67+i*2, 80+i*2) if i >= 3 else 0
            key(herb, f, (x+(landing.x-x)*fall+.91*sin(pi*fall), lane+(landing.y-lane)*fall,
                          (z-COOKED)*(1-fall*fall)+landing.z*fall*fall-sink),
                (.73*sin(pi*fall), tilt*(1-fall), angle+pi*fall))


def pour_vinegar(surface):
    bottle, plane = vinegar_bottle()
    for f in FRAMES:
        t = ease(f, 3, 29)-ease(f, 57, 78)
        theta = 1.96*t
        x = -15.68+12.88*t
        z = 14.13-2.67*t
        key(bottle, f, (x, 0, z), (0, theta, 0))
        set_level(plane, f, z-.73*sin(theta)-5.46*(1-t))
    for j in range(3):
        begin = 29+j*10
        drop = vinegar_drop()
        for f in range(begin, begin+13):
            t = max(0, (f-begin-2)/10)
            size = ease(f, begin, begin+3)*(1-ease(f, begin+11, begin+12))
            scale_at(drop, f, (size,)*3)
            key(drop, f, (-2.83+1.45*t, 0, 10.77-6.49*t*t))
        ripple(surface, (-1.41, 0), begin+10, 2.22)


def retrieve_bay(leaf):
    target = 18.7
    saucer((target, 0, 0))
    tongs, arms = herb_tongs()
    # The gripping pads pivot about a common axle. They stay closed through the transfer.
    for sign, arm in arms:
        for f in FRAMES:
            gap = 1-ease(f, 19, 29)+ease(f, 88, 98)
            key(arm, f, rot=(sign*.129*gap, 0, 0))
    for f in FRAMES:
        rise, carry, lower = ease(f, 30, 48), ease(f, 46, 74), ease(f, 72, 90)
        x = BAY[0]+(target-BAY[0])*carry
        y = BAY[1]*(1-carry)
        z = COOKED+BAY[2]+6.18*rise-(COOKED+BAY[2]+6.18-1.42)*lower
        yaw = YAW+.72*carry
        key(leaf, f, (x, y, z-COOKED-.93*ease(f, 88, 96)), (0, 0, yaw))
        key(tongs, f, (x, y, z+4.81*(1-ease(f, 2, 20)+ease(f, 97, LAST))), (0, 0, yaw))
