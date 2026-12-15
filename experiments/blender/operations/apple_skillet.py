"""Sweat the separated layers, slide on skin-on eighths and toss from the skillet."""

from math import cos, pi, sin, tau
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.board import HALF_DEPTH, board
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.apple import CORE, CUT, RADIUS, RED, apple_wedge
from assets.ingredients.onion_strip import onion_strip
from core.camera import camera
from core.materials import finish, tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.crostini import frame_camera
from operations.oil import drizzle
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep

PITCH = 2.91
LAYER = .39
ONION = '#fbe5a7'
OILED = '#ffe098'


def onion_layers(parent, *, frying=False, baking=False):
    rng = Random(632)
    if frying:
        pulp = tint(ONION, ((49, '#fff8d5'), (97, ONION)))
        alpha = pulp.node_tree.nodes['Principled BSDF'].inputs['Alpha']
        for f, value in ((48, 1), (99, .75)):
            alpha.default_value = value
            alpha.keyframe_insert('default_value', frame=f)
    elif baking:
        pulp = tint(ONION, ((40, ONION), (70, '#cd7230')))
    else:
        pulp = translucent('Sweated onions', ONION, .75)
    edge = finish('Onion layers', '#dbb15a', .28)
    for i in range(56):
        lane, col = divmod(i, 7)
        strip = onion_strip(i, strips=False)
        strip.parent = parent
        strip['role'] = 'soft'
        strip.data.materials[0] = pulp
        strip.data.materials[1] = edge
        x = PITCH*(lane-3.5)+rng.uniform(-.36, .36)
        y = 2.08*(col-3)+rng.uniform(-.32, .32)
        a = rng.uniform(-1.18, 1.18) if lane not in (0, 7) else pi/2
        if col in (0, 6):
            a = .16*sin(2.1*i)
            x *= .86
        yield strip, lane, col, x, y, a


def fold_onion(strip, col, lane, *, tossing=False):
    """Some soft ribbons catch on the inclined cut face during the toss."""
    side = 1 if col == 5 else -1
    sign = (-1)**(lane+(side > 0))
    strip.shape_key_add(name='Loose crescent')
    drape = strip.shape_key_add(name='Draped over fruit')
    for point in drape.data:
        x, y, z = point.co
        # On the flat 45-degree cut of an eighth the local height equals
        # distance from the core axis. Leave the red skin exposed.
        height = 1.54+.34*y
        point.co = (sign*(height-(RADIUS+CORE)/2), x*.89, height+.115+.62*z)
    if tossing:
        drape.keyframe_insert('value', frame=84)
        drape.value = 1
        drape.keyframe_insert('value', frame=94)
    else:
        drape.value = 1
    return PITCH*(lane-3.5), 3.58*side+.24*sin(4*lane+side)


def _oil(pan, pour):
    film, glints = hot_oil(pan)
    film.active_material = translucent('Rapeseed oil', '#eca424', .29)
    if pour:
        oil = drizzle((3, 0, 14), lambda f: FLOOR+.09*ease(f, 11, 24), start=6, end=19, width=.71)
        back = group('Withdraw oil')
        oil.parent = back
        key(back, 19, (0, 0, 0))
        key(back, 25, (35, 21, 29))
    for f in FRAMES if pour else (105,):
        r = ease(f, 11, 29)**.5
        spread = ease(f, 49, 102)
        key(film, f, (0, 0, FLOOR+.045-.026*spread))
        scale_at(film, f, (r, r, 1.29-.75*spread))
        for glint in glints:
            scale_at(glint, f, (r, r, r))


def sweat_bulbs(view):
    pan = skillet()
    skillet_hob(pan, Heat.TO_LOW)
    _oil(pan, True)
    layer = group('Softening crescents', parent=pan)
    tray = group('Bring onions', parent=pan)
    poses = feed_board(tray, 35, 65, travel=17.33, approach=24)
    for frame, (lip, _) in poses.items():
        shift = 24*(1-ease(frame, 23, 32))
        key(tray, frame, (shift, 0, 0))
        lip.x += shift
    for strip, lane, col, x, y, angle in onion_layers(layer, frying=True):
        release = 35+4*lane+col%2
        slide(strip, poses, release, 1.6+1.58*lane, (col-3)*1.37, .25+.25*(lane%2),
              pi/2, (x, y, FLOOR+.23), angle, 1.28)
    raised = group('Raise turner', parent=pan)
    for f, z in ((65, 17), (75, 0), (99, 0), (105, 17)):
        key(raised, f, (0, 0, z))
    sweep(raised, 79, 97, tau, depth=.58)
    stir_layer(layer, 76, 101, tau)
    pan_steam(pan, warming=True)
    sizzle(pan, 40, 103, FLOOR+.23)
    camera((4.1, 4.3, 4), 71 if view == 'main' else 76, 39 if view == 'main' else 52, 4)


def eighths(parent, *, adding=False, baking=False):
    def shade(name, raw, oiled, cooked):
        if adding:
            return tint(raw, ((68, raw), (97, oiled)))
        if baking:
            return tint(oiled, ((40, oiled), (71, cooked)))
        return finish(name, oiled, .19)

    flesh = shade('Glazed flesh', CUT, OILED, '#e69636')
    skin = shade('Glazed skin', RED, '#bd2623', '#a42e15')
    for lane in range(8):
        for side in (-1, 1):
            pivot = group('Wedge centre', parent=parent)
            fruit = apple_wedge(pivot, flesh=flesh, skin=skin)
            direction = (-1)**(lane+(side > 0))
            fruit.location.x = -direction*(RADIUS+CORE)/2
            fruit.rotation_euler.z = -direction*pi/2
            yield pivot, lane, side, PITCH*(lane-3.5), 3.58*side+.24*sin(4*lane+side)


def _tip_board():
    maple = board()
    lip = group('Long edge')
    maple.parent = lip
    maple.rotation_euler.z = pi/2
    maple.location.x = HALF_DEPTH
    poses = {}
    for f in range(1, 79):
        # Keep the incline steady while the fruit rides the raised juice groove.
        tilt = .48-.42*ease(f, 63, 78)
        x = -6.42+.409*(min(61, f)-12)+43*ease(f, 63, 78)
        position = Vector((x, 0, 11.6))
        key(lip, f, position, (0, -tilt, 0))
        poses[f] = position, tilt
    return poses


def _toss(f):
    # The pan checks its forward travel at take-off. Keep both rows moving
    # together but give the lighter onion crescents a longer flight.
    return max(0, sin(pi*min(1, max(0, (f-81)/15))))


def coat_apples(view):
    pan = skillet()
    skillet_hob(pan, Heat.LOW)
    _oil(pan, False)
    poses = _tip_board()
    for fruit, lane, side, x, y in eighths(pan, adding=True):
        slide(fruit, poses, 12+7*lane, 2.9+2.86*lane, y, .049, 0,
              (x, y, FLOOR+LAYER), 0, 1.48)
        for f in range(77, 104):
            toss = _toss(f)
            key(fruit, f, (x, y+1.76*toss, FLOOR+LAYER+(5.54+.7*side)*toss), (.43*toss, 0, 0))
    for strip, lane, col, x, y, angle in onion_layers(pan):
        if col in (1, 5):
            dx, dy = fold_onion(strip, col, lane, tossing=True)
            for f in range(77, 104):
                turn = ease(f, 84, 94)
                toss = _toss(f)
                key(strip, f, (x+(dx-x)*turn, y+(dy-y)*turn+(4 if col == 5 else -2)*toss,
                               FLOOR+.23+(LAYER-.23)*turn+8.07*toss), (.26*toss, 0, angle*(1-turn)))
            continue
        for f in range(77, 104):
            toss = _toss(f)
            key(strip, f, (x+.43*sin(col)*toss, y+(1.85+1.23*sin(lane))*toss,
                           FLOOR+.23+(5.57+3.19*cos(lane+col))*toss), (.61*toss, 0, angle+.72*toss))
    for f in range(72, 106):
        up = ease(f, 73, 81)-ease(f, 96, 104)
        key(pan, f, (0, 3.39*up-5.67*_toss(f), 4.03*up-2.95*_toss(f)), (-.155*up+.28*_toss(f), 0, 0))
    cam = camera((0, 0, 0), 71)
    for f in FRAMES:
        t = 1-ease(f, 61, 79)
        frame_camera(cam, f, (8*t, 5, 6.1+2.9*t), 66+18*t, 35 if view == 'main' else 50, 1)
