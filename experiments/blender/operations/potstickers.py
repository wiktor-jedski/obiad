"""A spaced batch of nine, seared on the flat side and steamed under glass."""

from math import pi

from assets.appliances.hob import Heat
from assets.cookware.glass_lid import skillet_lid
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.gyoza import gyoza
from assets.utensils.thermometer import thermometer
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.brush_skillet import oiled_surface
from operations.cover import jug_pour
from operations.french_toast import COUNTER
from operations.pastry import flour_board
from operations.preheat import skillet_hob
from operations.tong_carry import carry

RAW_X = -37.5
LID_Z = 4.37
CELLS = [(x, y) for x in (8.18, 0, -8.18) for y in (5.66, 0, -5.66)]
BROWN = ((1, True),)


def iron_pan():
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    oiled_surface(pan)
    return pan


def place_rounds(view):
    pan = iron_pan()
    flour_board().location = RAW_X, 0, COUNTER+2.16
    for i, (x, y) in enumerate(CELLS):
        start = 2+8*i
        item = gyoza(sear=((start+18, False), (start+39, True)))
        for f in range(start, start+19):
            dx, z = carry(f-start, 18, (RAW_X, COUNTER+2.16), (0, FLOOR), 6.26)
            key(item, f, (x+dx, y, z))
    sizzle(pan, 35, 112, FLOOR+.065)
    for i in range(3):
        curl = steam(pan, CELLS[i*3][0], 5.7, FLOOR+2.78, 4.54, 2*i)
        scale_at(curl, 24+24*i, (0,)*3)
        scale_at(curl, 44+24*i, (1,)*3)
    camera((-19, 4.82, 2.38), 80, 39 if view == 'main' else 53)


def covered_batch(pan, *, hot=False):
    items = []
    for x, y in CELLS:
        item = gyoza((x, y, FLOOR), sear=BROWN, hot=hot)
        item['inside'] = pan['wall']
        items.append(item)
    return items


def cover_lid(close, lift=None):
    lid = skillet_lid()
    for f in FRAMES:
        open_amount = rise = 0
        if lift:
            a, b = lift
            open_amount = ease(f, a+6, b)
            rise = ease(f, a, a+7)
        if close:
            a, b = close
            open_amount -= ease(f, a, b-8)
            rise -= ease(f, b-9, b)
            if not lift:
                open_amount += 1
                rise += 1
        key(lid, f, (-55.4*open_amount, 0, LID_Z+5.64*rise))
    return lid


def water(pan, level):
    bath = liquid(cyl('Steaming water', (0, 0, 0), 14.76, 1,
                      translucent('Hot water', WATER, .68), parent=pan, n=96))
    for f in FRAMES:
        depth = level(f)-FLOOR
        scale_at(bath, f, (1, 1, depth))
        key(bath, f, (0, 0, FLOOR+.5*depth))


def _pour(pan, start, end, depth, contact):
    def level(f):
        return FLOOR+depth*ease(f, start+4, end+4)

    water(pan, level)
    jug = jug_pour((7.28, -2.91, 13.95), level, start=start, end=end, flight=4,
                   approach=start-12, contact=contact, width=.63, offset=10)
    # Withdraw the empty jug beyond the lid's descent after the tail breaks.
    carrier = group('Jug approach')
    jug.parent = carrier
    for f in FRAMES:
        key(carrier, f, (26*(1-ease(f, start-16, start-8)+ease(f, end+5, end+19)), 0, 0))
    sizzle(pan, start+7, 106, FLOOR+depth+.04)


def add_water(view):
    pan = iron_pan()
    covered_batch(pan)
    _pour(pan, 19, 51, .32, 71)
    cover_lid((64, 101))
    camera((2.3, 4.68, 4.67), 67 if view == 'main' else 75, 38 if view == 'main' else 53)


def steam_check(view):
    pan = iron_pan()
    items = covered_batch(pan, hot=True)
    cover_lid((82, 105), (21, 43))
    water(pan, lambda f: FLOOR+.32*(1-ease(f, 3, 27)))
    curl = steam(pan, -8.22, 5.95, LID_Z+2.02, 6.8, .3)
    scale_at(curl, 19, (1,)*3)
    scale_at(curl, 27, (0,)*3)
    for x in (8.18, 0, -8.18):
        puff = steam(pan, x, 2, FLOOR+2.79, 6.07, x)
        for f, v in ((37, 0), (47, 1), (76, 1), (88, 0)):
            scale_at(puff, f, (v,)*3)
    target = items[5]
    tool, tip, hand = thermometer()
    tip['insert_into'] = target.name
    tip['insertion'] = [44, 64]
    tool.rotation_euler = (pi/7, -.29, 0)
    for f in FRAMES:
        insertion = ease(f, 41, 50)-ease(f, 57, 65)
        travel = 1-ease(f, 31, 42)+ease(f, 64, 76)
        key(tool, f, (-1.84*(1-insertion)-40*travel, -5.36-2.85*(1-insertion),
                      FLOOR+1.14+5.89*(1-insertion)+8*travel))
        key(hand, f, rot=(0, 0, 2.03-1.94*ease(f, 49, 56)))
    _pour(pan, 68, 79, .138, 82)
    camera((1.66, 4.6, 4.2), 66 if view == 'main' else 74, 39 if view == 'main' else 51)
