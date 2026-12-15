"""Pulse cooked meats and vegetables, then loosen and season the filling."""

from math import cos, pi, sin, sqrt

import bpy

from assets.appliances.food_processor import FLOOR, RIM, drive_cap, processor
from assets.containers.measuring_jug import DEPTH, INTERIOR, RADIUS, measuring_jug
from assets.cookware.salad_bowl import FLOOR as BOWL_FLOOR
from assets.cookware.salad_bowl import bowl
from assets.cookware.skillet import skillet
from assets.ingredients.bouquet import root_cut
from assets.ingredients.cooked_filling import MOIST, contour, filling
from assets.ingredients.dice import onion_dice
from assets.ingredients.peels import CARROT
from assets.ingredients.poached_chicken import shred
from core.camera import camera
from core.geometry import Surface
from core.materials import linear, mat
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from effects.simmer import ripple
from operations.crostini import frame_camera
from operations.garnish import pile_top
from operations.oil import GOLD
from operations.pastry import shape_poses
from operations.pour import flow, tip_angles, volume
from operations.prep_sequence import sequence
from operations.seasoning import shake
from operations.soup_kettle import AMBER
from operations.spoon_work import stirring_spoon
from operations.stock_infuse import _feed
from operations.tip_mince import _spill, _tilt


def _batch(*, loading=False):
    body, blade = processor()
    food = []
    for i in range(72):
        a = i*2.4
        r = 2.67+5.46*((i*19)%36)/35
        x, y = r*cos(a), r*sin(a)
        beef = i%2
        piece = shred(None, (0, 0, 0), i, width=2.12 if beef else 1.64,
                      length=4.2, color=('#8f452c' if i%4 == 1 else '#ab6141') if beef else None)
        piece.name = 'Pulled beef' if beef else 'Pulled chicken'
        piece['role'] = 'soft'
        z = FLOOR+.9*(i//36)
        food.append((piece, x, y, a+pi/2, z, 2.1))
    for i in range(4):
        piece = root_cut(CARROT, i%2)
        piece['inside'] = body['wall']
        food.append((piece, (i//2-.5)*11.8, (i%2-.5)*5.14, 0, FLOOR+1.91, 2.01))
    if loading:
        _feed(food, 24, 84, stacked_on=FLOOR)
    else:
        for piece, x, y, angle, z, _ in food:
            piece.location = (x, y, z)
            piece.rotation_euler.z = angle
    return body, blade, [item[0] for item in food]


def _load(view):
    _batch(loading=True)
    cam = camera((0, 0, 7), 55)
    for f in FRAMES:
        wide = ease(f, 2, 22)-ease(f, 80, 105)
        frame_camera(cam, f, (8*wide, 0, 6+3*wide), 46+20*wide, 44 if view == 'main' else 59, -6)


def _onions(food, *, adding=False):
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    support = [Surface.evaluated(obj, graph) for piece in food
               for obj in (piece, *piece.children) if obj.type == 'MESH']
    pieces, sites = [], []
    for i in range(48):
        piece = onion_dice(pulp='#f7be59', peel='#be6823')
        piece.scale = (.92, .88, .51)
        a = i*2.4
        r = 2.11+5.25*sqrt((i+.5)/48)
        x, y = r*cos(a), r*sin(a)
        pos = (x, y, pile_top(support, x, y)[0].z+.15)
        sites.append(pos)
        piece.location = (x*1.53, y*1.53, .787) if adding else pos
        piece.rotation_euler.z = a
        pieces.append(piece)
    if adding:
        pan = skillet()
        profile = list(bpy.data.objects[pan['wall']]['cavity'])
        lip = (3.9, 0, 20.25)
        depth = .051
        poses, angles = _tilt(pan, profile, (42.5, 0, 0), lip, 25, 74, depth, 101)
        oil = next(child for child in pan.children if child.get('role') == 'liquid')
        oil.active_material = mat(GOLD)
        oil.name = 'Reserved onion oil'
        plane = oil.modifiers[0].object
        radius, height = profile[-1]
        local = [(r, z-height) for r, z in profile]
        # A film of oil drops below the pan's centre well before reaching its rim.
        amount = pi*profile[0][0]**2*depth
        for f in range(1, 25):
            pos, rot = poses[f]
            angle = -rot.to_euler().y
            plane.location.x = pos.x
            lo, hi = 0, height
            for _ in range(15):
                head = (lo+hi)/2
                if volume(local, angle, head) > amount:
                    lo = head
                else:
                    hi = head
            set_level(plane, f, pos.z+height*cos(angle)-radius*sin(angle)-hi)
        _spill(pieces, sorted(sites), profile, poses, 25, 74)
        flow('Onion oil stream', GOLD, lip, -2.72, lambda _: 3.1, .52, angles, 5, ripples=False)
    return pieces


def _oil(view):
    _, _, ingredients = _batch()
    _onions(ingredients, adding=True)
    cam = camera((10, 0, 7), 75)
    for f in FRAMES:
        lift = ease(f, 5, 28)-ease(f, 81, 103)
        frame_camera(cam, f, (22-15*lift, 4, 5+16*lift), 89+11*lift,
                     (32 if view == 'main' else 46)-7*lift, 3)


def _pulse(view):
    _, blade, pieces = _batch()
    pieces.extend(_onions(pieces))
    cap, button = drive_cap()
    mound, _, _ = filling(FLOOR, coarse=True)
    for f in FRAMES:
        lock = ease(f, 1, 21)-ease(f, 82, 102)
        pulse = ease(f, 24, 36)-ease(f, 67, 76)
        key(cap, f, (0, 0, RIM+.016+33*(1-lock)))
        key(button, f, (0, 0, 8.41-.34*pulse))
        turn = ease(f, 30, 75)
        key(blade, f, rot=(0, 0, 18*pi*turn))
        key(mound, f, rot=(0, 0, 5*pi*turn))
        mix = ease(f, 34, 69)
        scale_at(mound, f, (1, 1, mix))
        key(mound, f, (0, 0, FLOOR*(1-mix)))
    for i, piece in enumerate(pieces):
        start = piece.location.copy()
        yaw = piece.rotation_euler.z
        cut = 44+(i*11)%23
        for f in range(29, cut+1):
            a = 5.26*ease(f, 30, 67)
            x, y, z = start
            key(piece, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z), (0, 0, yaw+a))
        for obj in (piece, *piece.children_recursive):
            if obj.type != 'EMPTY':
                hidden_at(obj, cut-1, False)
                hidden_at(obj, cut, True)
    camera((0, 0, 9.7), 45, 37 if view == 'main' else 57)


def grind(view):
    sequence(view, (28, _load), (61, _oil), (105, _pulse))


def _pour():
    jug = measuring_jug()
    plane = horizontal_cut('Reserved stock', [(0, -DEPTH), *INTERIOR, (0, 0)], AMBER, jug)
    lo, hi = 0, pi/2
    for _ in range(18):
        middle = (lo+hi)/2
        if volume(INTERIOR, middle, 0) > 100:
            lo = middle
        else:
            hi = middle
    angles = tip_angles(INTERIOR, 0, 45, hi)
    lip = (5.8, 1.8, 14.3)
    starts = (14, 40, 66)
    contact_patch = group('Broth contact', (0, 0, 6.32))
    for i, first in enumerate(starts):
        pulse = {first+k: angles[i*15+k] for k in range(16)}
        flow('Broth ribbon', AMBER, lip, -2.72, lambda _: 6.32, .51, pulse, 4, ripples=False)
        ripple(contact_patch, (3.08, 1.8), first+4, 1.46)
    for f in FRAMES:
        swept = sum(max(0, min(15, f-s)) for s in starts)
        away = 1-ease(f, 1, 14)+ease(f, 83, 101)
        pause = sum(ease(f, s+15, s+20)-ease(f, s+20, s+26) for s in starts[:-1])
        angle = angles[swept]*(1-away)-.24*pause
        x, y, z = lip
        key(jug, f, (x+24*away+RADIUS*cos(angle), y, z+RADIUS*sin(angle)), (0, -angle, 0))
        head = 0
        if f < 14 or pause:
            remaining = volume(INTERIOR, angles[swept], 0)
            lo, hi = 0, DEPTH+RADIUS
            for _ in range(14):
                head = (lo+hi)/2
                if volume(INTERIOR, angle, head) > remaining:
                    lo = head
                else:
                    hi = head
        set_level(plane, f, z-head if f < 81 else -3)


def mix(view, *, chilled=False):
    bowl()
    root, meat, flecks = filling(BOWL_FLOOR, coarse=not chilled, gather=1 if chilled else 0)
    start = 36 if chilled else 17
    spoon = stirring_spoon(start, 94, height=4.43, path=(4.39, 3.94), turns=1.84,
                           retreat=(1.34, 6.4))
    spoon.parent = group('Left hand')
    spoon.parent.rotation_euler.z = pi
    if not chilled:
        _pour()
        ramp = next(node for node in meat.active_material.node_tree.nodes if node.type == 'VALTORGB')
        for stop, color in zip(ramp.color_ramp.elements, MOIST, strict=True):
            stop.keyframe_insert('color', frame=17)
            stop.color = linear(color)
            stop.keyframe_insert('color', frame=86)
    rough = meat.active_material.node_tree.nodes['Principled BSDF'].inputs['Roughness']
    for f, value in ((1, .59), (38 if chilled else 86, .29)):
        rough.default_value = value
        rough.keyframe_insert('default_value', frame=f)
    def stir(f):
        t = ease(f, start, 94)
        a = t*1.84*2*pi
        loose = ease(f, 1 if chilled else 12, 72 if chilled else 92)
        pressure = ease(f, start-2, start+9)-ease(f, 84, 98)
        grid = contour(BOWL_FLOOR, stir=pressure, angle=.61*a, gather=(1-loose) if chilled else 0,
                       coarse=(1-loose) if not chilled else 0)
        key(root, f, rot=(0, 0, .39*a))
        for i, (piece, u, v) in enumerate(flecks):
            key(piece, f, grid[u, v], (0, .44*sin(a+i), 2.4*i+.67*a))
        return grid
    stir(1)
    shape_poses(meat, range(1, 106, 2), stir, 'Fold')
    camera((0 if chilled else 2.2, 0, 6.4), 42 if chilled else 48, 47 if view == 'main' else 63)


def season(view):
    shell = bowl()
    _, meat, flecks = filling(BOWL_FLOOR)
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    support = [Surface.evaluated(obj, graph) for obj in [meat, *(item[0] for item in flecks)]]
    def height(x, y):
        return pile_top(support, x, y)[0].z+(.085 if pepper else .15)
    shell.parent['wall'] = shell.name
    occupied = []
    for pepper in (False, True):
        shake(shell.parent, occupied, pepper=pepper, level=6.1, surface=height)
    for grain in shell.parent.children:
        if grain.name.startswith('Peppercorn'):
            grain.scale *= .5
    camera((3.5, 0, 7), 45, 50 if view == 'main' else 64)
