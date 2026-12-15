"""Wash and trim small bunches, then drizzle the whole roots in a glazed dish."""

from math import cos, sin, sqrt

from assets.appliances.refrigerator import refrigerator
from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.fixtures.faucet import faucet
from assets.ingredients.red_radish import (
    CROWN,
    RADIUS,
    ROASTED,
    SCARLET,
    greens,
    radish,
)
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from effects.liquids import liquid
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.cut import draw, station
from operations.oil import GOLD, drizzle


def wash(view):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    batch = group('Radish bunch')
    for i in range(-1, 2):
        bulb = radish((i*3.86, 0, 0), finish('Wet skin', SCARLET, .25), batch)
        greens(bulb)
    heights, tracks = {}, [{}, {}, {}]
    for f in FRAMES:
        x = 3.86*(1-ease(f, 19, 39)-ease(f, 47, 68))+1.8*ease(f, 86, 105)
        y = .36+.74*sin(f*.22)
        z = -.51+.59*cos(.13*f)
        key(batch, f, (x, y, z), (.31*sin(f*.15), 0, 0))
        dx = min(abs(x+3.86*i) for i in range(-1, 2))
        heights[f] = z+sqrt(max(.02, RADIUS**2-dx**2-(y-.36)**2))
        for i in range(3):
            tracks[i][f] = (x+(i-1)*3.86, y-.5, z-1.42)
    leaf_spray(heights)
    for i, track in enumerate(tracks):
        runoff(track, 9+25*i, 47+25*i)
    camera((-1.4, 2.81, 3.38), 34, 29 if view == 'main' else 39, 3)


def trim(view):
    knife = station()
    row = -2.6
    draw(knife, [(36, row+CROWN, 40)], 5.3)
    key(knife, 58, (-1.9, 6, 6.5))
    key(knife, 105, (-1.9, 6, 6.5))
    for i in range(-1, 2):
        x = -2+i*4.04
        root = radish((x, row, RADIUS), trimmed=True)
        top = greens(root)
        for f in range(36, 97):
            cut = ease(f, 36, 51)
            discard = ease(f, 52, 94)
            key(top, f, (-42*discard, CROWN+2*cut+6*discard, 1.7*cut+4*discard),
                (.11*cut, 0, i*.12*cut-.28*discard))
            key(root, f, (x+.63*i*cut, row-1.22*cut, RADIUS), (0, 0, -.16*i*cut))


def roasting_dish(*, pour=False, bake=False):
    dish = dipping_dish()
    skin = (tint(ROASTED, [(37, SCARLET), (68, ROASTED)]) if bake
            else finish('Radish skin', SCARLET if pour else ROASTED, .29))
    oil = finish('Olive oil', GOLD, .16)
    pool = liquid(cyl('Oil in dish', (0, 0, FLOOR+.055), 7.12, .11, oil, .045, dish))
    for i in range(9):
        x, y = (i%3-1)*3.67, (i//3-1)*3.81
        bulb = radish((x, y, FLOOR+RADIUS), skin, dish, trimmed=True)
        bulb['inside'] = dish['wall']
        bulb.rotation_euler.z = .15*sin(i*2.7)
        if i//3 != 1:
            continue
        gloss = liquid(ball('Oil on peel', (.18, -.4, 1.49), (.65, .56, .112), oil, bulb,
                            (.21, -.13, .52*i)))
        if pour:
            start = 22+21*(i%3) if i//3 == 1 else 57+i
            scale_at(gloss, start, (0,)*3)
            scale_at(gloss, start+10, (1,)*3)
    if pour:
        for f in FRAMES:
            spread = sqrt(ease(f, 21, 86))
            scale_at(pool, f, (spread, spread, 1))
            key(pool, f, (-3.66*(1-spread), 0, FLOOR+.055))
    return dish


def oil_radishes(view):
    roasting_dish(pour=True)

    def level(f):
        x = (ease(f, 21, 74)-.5)*7.34
        dx = min(abs(x-3.67*i) for i in (-1, 0, 1))
        return FLOOR+RADIUS+sqrt(max(.01, RADIUS**2-dx**2))

    drizzle((3, 0, 14), level, travel_x=7.34, width=.43, end=69)
    camera((8.4, 0, 7.36), 40, 32 if view == 'main' else 45)


def roast_radishes(view):
    dish = roasting_dish(bake=True)
    bake(view, dish, size=34)
    heat_curls(dish, 3.52, start=58)


def cool_radishes(view):
    refrigerator()
    dish = roasting_dish()
    heat_curls(dish, 3.52, end=45)
    cam = camera((0, -23, 4), 35)
    for f in FRAMES:
        lift = ease(f, 43, 58)-ease(f, 90, 101)
        travel = ease(f, 54, 95)
        wide = ease(f, 37, 61)
        y = -23+40.76*travel
        key(dish, f, (0, y, 3*lift))
        target = (0, y+7*wide*(1-travel), 4+2*wide)
        frame_camera(cam, f, target, 35+38*wide-21*travel, (38 if view == 'main' else 43)-22*wide, -9)
