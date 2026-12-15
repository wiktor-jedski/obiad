"""Brown quarter-rounds in oil, add diced aromatics, then tip the skillet into a braiser."""

from math import pi, sin, tau
from random import Random

import bpy
from mathutils import Matrix, Vector

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR as POT_BASE
from assets.cookware.dutch_oven import dutch_oven
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import onion_dice
from assets.ingredients.kielbasa import die
from assets.ingredients.red_pepper_dice import red_die
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES, LAST
from effects.frying import pan_steam, sizzle
from effects.liquids import horizontal_cut, liquid, set_level
from effects.rigid_food import bake_contacts
from operations.crostini import frame_camera
from operations.oil import drizzle
from operations.pour import flow, volume
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep

TURN = tau+1.23


def _spots():
    rng = Random(4711)
    meat = []
    for x in (-9.55, -5.89, -1.87, 1.87, 5.89, 9.55):
        for y in (-7.68, -4.75, -1.57, 1.57, 4.75, 7.68):
            meat.append((x+rng.uniform(-.24, .24), y+rng.uniform(-.31, .31)))
    taken = [(x, y, 1.13) for x, y in meat]
    for number, radius in ((30, .98), (50, .51)):
        cuts = []
        for _ in range(5000):
            x, y = rng.uniform(-13.5, 13.5), rng.uniform(-13.5, 13.5)
            if x*x+y*y > 13.5**2 or (abs(x) < 1.61 and -8 < y < -2.86):
                continue
            if all((x-u)**2+(y-v)**2 > (radius+r)**2 for u, v, r in taken):
                taken.append((x, y, radius))
                cuts.append((x, y))
                if len(cuts) == number:
                    break
        assert len(cuts) == number, 'Insufficient space for the diced vegetables'
        yield sorted(cuts, reverse=radius < .75)
    yield meat


def _arrange(layer, *, load=None):
    def shade(raw, cooked):
        return tint(cooked, [(47, raw), (98, cooked)]) if load == 'vegetables' else mat(cooked)

    flesh = shade('#fff4ce', '#dc9544')
    edge = shade('#ecdfac', '#ad6834')
    pepper = shade('#ef5232', '#d23719')
    onions, peppers, meat = _spots()
    pieces = []
    for kind, sites, first, lanes, pitch in (('meat', meat, 43, 6, 4), ('onion', onions, 11, 6, 4),
                                              ('pepper', peppers, 32, 10, 3)):
        if load == 'meat' and kind != 'meat':
            break
        add = load == ('meat' if kind == 'meat' else 'vegetables')
        if add:
            last = first+(len(sites)//lanes-1)*pitch
            carrier = group('Loading board')
            if kind == 'pepper':
                carrier.rotation_euler.z = pi
                poses = feed_board(carrier, first, last, approach=19, travel=13.8, height=14.5)
                from_left = group('Left pour', parent=layer)
                from_left.rotation_euler.z = pi
            else:
                poses = feed_board(carrier, first, last, approach=28 if kind == 'meat' else 1,
                                   travel=13.6, height=10.12)
            # Keep the outer lanes inboard of the carving grooves.
            carrier.children[0].scale.y = 1.31 if kind == 'pepper' else 1.16
        for j in range(0, len(sites), lanes):
            sites[j:j+lanes] = sorted(sites[j:j+lanes], key=lambda xy: xy[1])
        for i, (x, y) in enumerate(sites):
            if kind == 'meat':
                obj = die(layer, cooked=not add, browning=(62, 101) if add else None, side=(-1)**i)
                h = 0
            elif kind == 'onion':
                obj = onion_dice(layer, pulp=flesh, peel=edge)
                h = .56
            else:
                obj = red_die(layer, (0, 0, 0))
                obj.data.materials[0] = pepper
                h = 0
            pieces.append(obj)
            yaw = .44*sin(1.47*i)
            pos = x, y, FLOOR+h
            if add:
                row, lane = divmod(i, lanes)
                if kind == 'pepper':
                    # Invert the local board frame, including the direction of fall.
                    obj.parent = from_left
                    # Interleave two files: adjacent cuts clear the board a
                    # frame apart instead of crossing as they fan out below it.
                    delay = lane%2
                    slide(obj, poses, first+row*pitch+delay, .8+row*1.35+.47*delay,
                          (4.5-lane)*1.29, .025, 0, (-x, -y, FLOOR), yaw, .57)
                else:
                    slide(obj, poses, first+row*pitch, 1.12+row*2.18, (lane-2.5)*1.87, h+.025, 0,
                          pos, yaw, 1.08)
            else:
                obj.location = pos
                obj.rotation_euler.z = yaw+pi if kind == 'pepper' else yaw
    return pieces


def brown(view):
    pan = skillet()
    skillet_hob(pan, Heat.TO_MEDIUM)
    oil, gleams = hot_oil(pan)
    cruet = drizzle((3, -1.25, 16.8), lambda _: FLOOR+.05, start=8, end=26, width=.76, ripples=True)
    retreat = group('Cruet retreat')
    cruet.parent = retreat
    key(retreat, 26, (0, 0, 0))
    key(retreat, 37, (52, -13, 19))
    for f in FRAMES:
        amount = ease(f, 13, 38)**.5
        for obj in (oil, *gleams):
            scale_at(obj, f, (amount, amount, 1))
    food = group('Browning sausage', parent=pan)
    food['inside'] = pan['wall']
    _arrange(food, load='meat')
    pan_steam(pan, warming=True)
    sizzle(pan, 50, LAST, FLOOR+.13)
    camera((4.1, 1.28, 4.5), 69, 40 if view == 'main' else 52, 11)


def fry(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    hot_oil(pan)
    food = group('Sweating vegetables', parent=pan)
    food['inside'] = pan['wall']
    _arrange(food, load='vegetables')
    sweep(pan, 56, 97, TURN, depth=FLOOR+.15)
    stir_layer(food, 56, 97, TURN)
    sizzle(pan, 1, LAST, FLOOR+.13)
    pan_steam(pan, warming=False)
    camera((1.2, 3.9, 4.8), 66, 42 if view == 'main' else 53, 26)


LIP = Vector((-6.15, 0, 13.6))


def _tilt(f):
    return 1.61*ease(f, 3, 63)


def _skillet_pose(f):
    turn = Matrix.Rotation(_tilt(f), 4, 'Y')
    turn.translation = LIP-turn @ Vector((17.32, 0, 4.37))+Vector((-39, 0, 9))*ease(f, 77, 102)
    return turn


def _juice(pan):
    profile = list(bpy.data.objects[pan['wall']]['cavity'])
    local = [(r, h-4.37) for r, h in profile]
    cut = horizontal_cut('Frying oil', [(0, FLOOR), *profile, (0, 4.37)], '#af7023', pan)
    angles = {}
    for f in FRAMES:
        angle = _tilt(f)
        amount = volume(local, angle, 0)
        if 0 < amount < 31:
            angles[f] = angle
        low, high = 0, 4
        for _ in range(12):
            head = (low+high)/2
            if volume(local, angle, head) > 31:
                low = head
            else:
                high = head
        set_level(cut, f, LIP.z-low if angle < pi/2 else -1)
        key(cut, f, (_skillet_pose(f).translation.x, 0, cut.location.z))
    flow('Pan juices', '#bc7325', LIP, 2.26, lambda _: POT_BASE+.06, .32, angles, 5, ripples=False)


# Static follow-on shots and their alternate cameras share the final contact
# poses for this exact pan load. Keep only transforms, never Blender IDs.
_SETTLED = []


def base(pot, *, pouring=False):
    """Keep the same settled poses for all the following braising operations."""
    pieces = _arrange(None)
    if not pouring and _SETTLED:
        for piece, pose in zip(pieces, _SETTLED, strict=True):
            piece.matrix_world = pose
    else:
        pan = skillet()
        start = _skillet_pose(1) @ Matrix.Rotation(TURN, 4, 'Z')
        for piece in pieces:
            piece.matrix_world = start @ piece.matrix_basis
        bpy.context.view_layer.update()
        # Include the rolled ring above the flared wall: it is the last bearing
        # surface before the leading bank of dice drops into the pot.
        obstacles = [(pan, _skillet_pose), (bpy.data.objects[pot['wall']], None)]
        bake_contacts(pieces, obstacles, release=1, final_only=not pouring)
        if not pouring:
            _SETTLED.extend(piece.matrix_world.copy() for piece in pieces)
            bpy.data.batch_remove(ids=[pan, *pan.children_recursive])
    if pouring:
        _juice(pan)
        for f in FRAMES:
            key(pan, f, _skillet_pose(f).translation, (0, _tilt(f), 0))
    else:
        for piece in pieces:
            piece['inside'] = pot['wall']
    oil = liquid(cyl('Fried juices', (0, 0, POT_BASE+.032), 12.62, .064, '#ad581f', .03, pot))
    if pouring:
        for f in FRAMES:
            t = ease(f, 26, 62)
            scale_at(oil, f, (t, t, 1))
            key(oil, f, (-4.2*(1-t), 0, POT_BASE+.032))
    return pieces


def transfer(view):
    pot = dutch_oven()
    base(pot, pouring=True)
    cam = camera((0, 0, 0), 74)
    for f in FRAMES:
        high = ease(f, 6, 43)
        close = ease(f, 78, 105)
        frame_camera(cam, f, (-11+5*high+6*close, 5*(1-close), 10+11*high-16*close),
                     86+20*high-58*close, (33 if view == 'main' else 47)+19*close, 16-11*close)
