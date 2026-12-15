"""Drain over the boiler, toss in the skillet, dress off heat and serve a hot portion."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.batter_bowl import FILL, INTERIOR, batter_bowl
from assets.cookware.plate import FLOOR as PLATE_FLOOR
from assets.cookware.plate import plate
from assets.cookware.skillet import FLOOR
from assets.cookware.trivet import trivet
from assets.ingredients.pastes import spoonful
from assets.ingredients.spaghetti import GOLD, paths, strands
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.tablespoon import tablespoon
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, box, group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import horizontal_cut
from effects.steam import steam
from operations.crostini import frame_camera
from operations.pancetta import cubes, skillet_fat
from operations.pasta_water import TAKEN, half_cup
from operations.pour import flow, tip
from operations.preheat import skillet_hob
from operations.spaghetti import COOKED, DEPTH, FLOAT, NEST, empty, kettle, lift, peas
from operations.tong_carry import carry
from operations.yolk_sauce import MIXED, SAUCE

COATED = '#ffc550'
SKILLET_X = 37
ASIDE = -34


def _batch(parent, color):
    nest = group('Drained spaghetti', parent=parent)
    strands(nest, paths(NEST, DEPTH, 360), color)
    serving = group('First serving', (0, 0, 3.03), nest)
    strands(serving, paths(5.41, 3.31, 90), color)
    return nest, serving


def drain_into_skillet(view):
    _, basket, _ = kettle(lambda f: COOKED-TAKEN-1.6*ease(f, 9, 25), stop=4)
    pan = skillet_fat(heat=None)
    pan.location.x = SKILLET_X
    skillet_hob(pan, Heat.LOW)
    list(cubes(pan))
    pan_steam(pan, warming=True)
    nest, serving = _batch(None, GOLD)
    green = group('Drained peas')
    peas(green, 0)
    track = lift(basket, 1, 34)
    # In the inverted nest, the tallest curl is the first point on the draining grid.
    depth = serving.location.z+max(v.co.z for v in serving.children[0].data.vertices)
    for f, z in track.items():
        base = max(FLOAT-TAKEN, z)
        key(nest, f, (0, 0, base+depth), (0, -pi, 0))
        key(green, f, (0, 0, base+4.71))
    for f in range(34, 51):
        t = ease(f, 34, 50)
        x = (SKILLET_X-9)*t
        z = track[34]+2.88*sin(pi*t)
        key(basket, f, (x, 0, z))
        key(nest, f, (x, 0, z+depth), (0, -pi, 0))
        key(green, f, (x, 0, z+4.71))
    empty(basket, nest, (SKILLET_X, 0, FLOOR), 50, 105, depth,
          origin=(-9, 0, track[34]-FLOOR), topping=(green, 4.71), exit_x=-60)
    cam = camera((0, 0, 6), 53)
    for f in FRAMES:
        wide = ease(f, 3, 32)
        move = ease(f, 43, 62)
        finish = ease(f, 88, 105)
        frame_camera(cam, f, (19+18*move+6*finish, 4.2, 3+10*wide+6*move-14*finish),
                     84+15*wide-32*finish, (53 if view == 'high' else 39)-6*wide+8*finish, 5)


def _skillet(heat, color, *, serving_piece=None):
    pan = skillet_fat(heat=heat)
    food = group('Tossed pasta', parent=pan)
    food['wall'] = pan['wall']
    pork = list(cubes(food, serving=serving_piece))
    nest, serving = _batch(food, color)
    nest.location.z = FLOOR
    green = group('Drained peas', parent=nest)
    green.rotation_euler.y = pi
    peas(green, -4.71)
    pan_steam(pan, warming=False)
    return pan, food, nest, serving, pork


def _toss(food, nest, pork, f, t):
    # Briefly lift and fold toward the far edge. The hot oil remains level below.
    u = t%1
    arc = 4*u*(1-u)
    key(food, f, (0, -1.32*sin(tau*u), 2.45*arc), (0, 0, .67*t))
    key(nest, f, (0, 0, FLOOR+1.35*arc), (0, 0, .38*sin(tau*u)))
    for i, cube in enumerate(pork):
        x, y, _ = cube.location
        height = 1.33 if i%3 else .34
        key(cube, f, (x, y, FLOOR+height*arc))


def off_heat(view):
    pan, food, nest, _, pork = _skillet(Heat.TO_OFF, GOLD)
    trivet(ASIDE)
    cam = camera((0, 0, 5), 65)
    for f in FRAMES:
        toss = 2*ease(f, 1, 60)
        _toss(food, nest, pork, f, toss)
        move = ease(f, 64, 97)
        up = 3.1*(ease(f, 57, 68)-ease(f, 94, 103))
        key(pan, f, (ASIDE*move, .97*sin(tau*toss), up))
        wide = ease(f, 44, 80)
        frame_camera(cam, f, (3-17.5*wide, 4.6, 3.8), 68+19*wide,
                     39 if view == 'main' else 47, 7)


def dress(view):
    shade = tint(GOLD, [(19, GOLD), (55, SAUCE), (94, COATED)])
    shade.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .29
    pan, food, nest, _, pork = _skillet(None, shade)
    trivet()
    bowl = batter_bowl()
    plane = horizontal_cut('Yolk mixture', FILL, SAUCE, bowl)
    lip = (-4.65, 1.45, 13.95)
    contact = atan((INTERIOR[-1][1]-MIXED)/INTERIOR[-1][0])
    angles = tip(bowl, plane, INTERIOR, lip, contact, 14, 37,
                 approach=1, retreat=(38, 51), offset=-9)
    flow('Yolk stream', SAUCE, lip, 3, lambda f: 6.26, 1.42, angles, 5, ripples=False)
    half_cup((6.82, 2.47, 13.53), lambda f: 5.29, 59, 91, remaining=True)
    return_bowl = group('Return the empty bowl')
    bowl.parent = return_bowl
    key(return_bowl, 38, (0, 0, 0))
    key(return_bowl, 55, (-29, 0, 0))
    paddle = wooden_turner(pan)
    for i in range(6):
        a = i*tau/6
        blob = ball('Sauce ribbon', (0, 0, 0), (3.15, 1.67, .46), SAUCE, nest, (0, 0, a))
        blob['role'] = 'liquid'
        for f in range(18, 83):
            grow = ease(f, 18+2*i, 38+2*i)
            mix = ease(f, 40, 78)
            r = (2.32+mix*3.47)*grow
            key(blob, f, (-1.64*(1-grow)+r*cos(a), 1.46*(1-grow)+r*sin(a), 5.29-1.61*mix))
            scale_at(blob, f, (grow, grow*(1-mix), grow*(1-mix)))
    for f in FRAMES:
        toss = ease(f, 36, 57)
        _toss(food, nest, pork, f, toss)
        a = tau*1.53*ease(f, 54, 100)
        if f >= 54:
            key(food, f, rot=(0, 0, .67+a))
        lift = 1-ease(f, 44, 58)+ease(f, 96, 105)
        key(paddle, f, (-1.24+1.31*cos(a), 1.83*sin(a), 6.08+46*lift), (.18, -.12, .33*cos(a)))
    camera((0, 4.7, 4.1), 68, 42 if view == 'main' else 48, 7)


def _pepper(serving):
    spoon = tablespoon()
    grounds = spoonful('Ground black pepper', '#362c2a', powder=True)
    grounds.parent = spoon
    grounds.location.z = -.48
    for f in range(1, 38):
        rise = ease(f, 2, 15)-ease(f, 24, 37)
        key(spoon, f, (6*(1-rise)+66*ease(f, 24, 37), 1.94, 13.42), (1.96*rise, 0, 0))
        amount = 1-ease(f, 11, 23)
        scale_at(grounds, f, (.85*amount, .85*amount, .58*amount))
    for i in range(36):
        row, lane = divmod(i, 6)
        if lane < 3 and row > 2:
            continue
        a = i*2.39
        xx, yy = .83*(lane-2.5)+.1*cos(a), .86*(row-2.5)+.13*sin(a)
        z = 3.19-.036*(xx**2+yy**2)+.052*sin(i)
        start = 12+row*2
        piece = box('Cracked pepper', (0, 0, 0), (.25, .235, .21),
                    '#40312b' if i%3 else '#2a211e', .045, serving)
        piece['role'] = 'particle'
        piece['body'] = piece.name
        hidden_at(piece, start-1, True)
        hidden_at(piece, start, False)
        for dt in range(9):
            t = dt/8
            x = .58*(lane-2.5)*(1-t)+xx*t
            y = .96*(1-t)+yy*t
            key(piece, start+dt, (x, y, 7.61+(z-7.61)*t*(.64+.36*t)), (a, a*1.52, a*.5))


def serve_immediately(view):
    _, food, nest, serving, pork = _skillet(None, COATED, serving_piece=7)
    trivet()
    dish = plate(SKILLET_X)
    key(dish, 41, (55, 0, 0))
    key(dish, 64, (SKILLET_X, 0, 0))
    _pepper(serving)
    # Transfer the peas caught by the upper coils. Their local X axis was
    # reversed by the tip out of the colander in the preceding transfer.
    green = next(g for g in nest.children if g.name == 'Drained peas')
    for pea in green.children:
        x, y, z = pea.location
        if x*x+y*y > 3.73**2 or abs(y) > 1:
            continue
        pea.parent = serving
        key(pea, 29, (-x, y, -z-serving.location.z))
        # Fold up from beneath the peppered centre, surfacing along the far edge.
        far = 2.94 if x < 0 else 1.43
        key(pea, 41, (-x, far, -z-serving.location.z))
        key(pea, 52, (-x, far, 3.39-.051*(x*x+far*far)))
    # One portion is gripped between the two paddles. Keep the others in the skillet.
    handle, _, jaws = grill_tongs('for pasta')
    # One cube comes up with the tongs. Until pickup it rests on the pan floor;
    # the lift clears both lips before the serving moves across to the plate.
    morsel = pork.pop(7)
    home = morsel.location.copy()
    for f in range(1, 55):
        _toss(food, nest, pork, f, ease(f, 28, 54))
    cam = camera((0, 0, 5), 66)
    for f in FRAMES:
        take = max(0, min(32, f-58))
        x, z = carry(take, 32, (0, 3.53), (SKILLET_X, PLATE_FLOOR), 12.26)
        high = 1-ease(f, 44, 58)+ease(f, 92, 105)
        clamp = ease(f, 54, 59)-ease(f, 90, 94)
        key(handle, f, (x, 0, z+2.55+54*high), (-pi/2, 0, 0))
        for sign, jaw in zip((-1, 1), jaws):
            key(jaw, f, rot=(0, 0, sign*(.064*clamp-.013)))
        dx, dy = x*cos(.67), -x*sin(.67)
        scoop = ease(f, 54, 64)
        shift = ease(f, 51, 57)
        key(morsel, f, (dx+home.x*(1-shift)-1.75*shift, dy+home.y*(1-shift)+1.71*shift,
                        FLOOR*(1-scoop)+z*scoop), (0, 0, .48*sin(14)*(1-shift)))
        if f >= 58:
            key(serving, f, (dx, dy, z-FLOOR))
        show = ease(f, 53, 77)
        follow = ease(f, 69, 98)
        frame_camera(cam, f, (20*show+20*follow, 4.7*(1-follow), 5.9-2*follow),
                     66+21*show-46*follow, 43 if view == 'main' else 49, 6)
    for x in (-2.23, 1.75):
        steam(serving, x, 1.06, 3, 5.32, x)
