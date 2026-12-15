"""Draw seasoned ingredients through the egg binder, then cover the rested mixture."""

from math import atan2, cos, hypot, pi, sin, tau

import bpy

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.fritter_batter import batter
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from operations.crostini import frame_camera
from operations.drape import cover_bowl
from operations.fritter_additions import ingredients
from operations.fritter_prep import grated_roots
from operations.garnish import pile_top
from operations.seasoning import shake
from operations.spice_flight import sprinkle
from operations.spoon_work import stirring_spoon


def _spices(shell, food, *, paprika):
    graph = bpy.context.evaluated_depsgraph_get()
    support = [Surface.evaluated(p, graph) for p in food]

    def level(x, y):
        # A rotated salt cube extends further below its origin than a peppercorn.
        return pile_top(support, x, y)[0].z

    occupied = [(6.2, 0, 3.28)]
    for first, pepper in ((9, False), (28, True)):
        rack = group('Seasoning pass')
        rack['wall'] = shell.name
        key(rack, max(1, first-12), (25, -6 if pepper else 5, 0))
        key(rack, first, (0, 0, 0))
        key(rack, first+7, (0, 0, 0))
        key(rack, first+18, (18, -8 if pepper else 6, 0))
        offset = .22 if pepper else .315
        shake(rack, occupied, pepper=pepper, level=3.12, first=first, duration=7,
              surface=lambda x, y, d=offset: level(x, y)+d)
        for grain in rack.children:
            if grain.get('role') == 'particle':
                grain.parent = shell.parent
                loc = grain.location.copy()
                key(grain, first+17, loc)
                key(grain, first+23, (loc.x, loc.y, loc.z-offset))
                scale_at(grain, first+17, (1,)*3)
                scale_at(grain, first+23, (0,)*3)
                hidden_at(grain, first+23, True)
    if paprika:
        sprinkle('Paprika', '#c33716', 50, (-3.82, .9, level(-3.82, .9)-.31), 12.9, dissolve=22)


def _binder(parent, meal, start, end):
    bed = batter(meal, parent)
    basis = bed.shape_key_add(name='Combined')
    flat = bed.shape_key_add(name='Unbound', from_mix=False)
    for point in flat.data:
        point.co.x *= .36
        point.co.y *= .36
        point.co.z = FLOOR+.004*(point.co.z-FLOOR)
    for index in range(2):
        # A fold only displaces Z. Starting from the active mix would also
        # bake in the unbound footprint and expand it on negative half-cycles.
        wave = bed.shape_key_add(name='Fold', from_mix=False)
        wave.slider_min = -1
        for point, rest in zip(wave.data, basis.data):
            x, y, z = rest.co
            point.co = x, y, z
            if z > FLOOR+.55:
                r = hypot(x, y)
                phase = 2*atan2(y, x)+.61*r+index*pi/2
                point.co.z += .45*sin(pi*r/10)*cos(phase)
        for f in range(start, end+1):
            t = ease(f, start, end)
            wave.value = sin(pi*t)*cos(2*tau*t+index*pi/2)
            wave.keyframe_insert('value', frame=f)
    for f in range(start, end+1):
        t = ease(f, start, end)
        flat.value = 1-t
        flat.keyframe_insert('value', frame=f)
        key(bed, f, rot=(0, 0, tau*(t-1)))
    hidden_at(bed, start-1, True)
    hidden_at(bed, start, False)


def _fold(piece, start, end):
    # The outer pieces trail the paddle. The compressed grated strands
    # disappear only after the wet binder has covered them.
    x, y, z = piece.location
    r, a = hypot(x, y), atan2(y, x)
    yaw = piece.rotation_euler.z
    yolk = piece.name.startswith('Raw yolk')
    white = piece.name.startswith('Albumen')
    width = piece.scale.x
    heap = piece.name.startswith(('Cottage cheese', 'Oat bran', 'Semolina', 'Chickpea flour'))
    for f in range(start, end+1):
        t = ease(f, start+3*(1-cos(a)), end)
        angle = (6.7-.41*r)*t
        reach = r*(1-(.4 if heap else .18)*t)
        h = FLOOR+(z-FLOOR)*(1-.68*t)
        if yolk:
            h = FLOOR+.02+1.3*(1-t)
            scale_at(piece, f, (1-.76*t, 1+.47*t, 1-t))
        elif white:
            scale_at(piece, f, (width, 1, 1-.68*t))
        elif heap:
            scale_at(piece, f, (1-.34*t, 1+.05*t, 1-.85*t))
        key(piece, f, (reach*cos(a+angle), reach*sin(a+angle), h), (0, 0, yaw+angle))
    hidden_at(piece, end-1, False)
    hidden_at(piece, end, True)


def mix(view, *, meal):
    shell = bowl()
    greens = group('Fold in spring onions')
    food = list(ingredients(shell.parent, meal, adding=False))
    if meal == 40:
        food.extend(grated_roots(shell.parent))
    # Seat each ring on the evaluated bowl before the swirl starts.
    rings = {piece for piece in food if piece.name.startswith('Scallion ring')}
    if rings:
        graph = bpy.context.evaluated_depsgraph_get()
        wall = Surface.evaluated(shell, graph)
        for cut in rings:
            cut.parent = greens
            cut['inside'] = shell.name
            cut.location.z += Surface.evaluated(cut, graph).drop(FLOOR, [wall])
    if meal != 43:
        _spices(shell, food, paprika=meal == 38)
    start = {38: 61, 40: 47, 43: 14}[meal]
    end = 94
    spoon = stirring_spoon(start, end, height=3.84, path=(5.24, 4.86),
                           turns=1.81 if meal == 43 else 1.35, retreat=(1.61, 3.04))
    arm = group('Approach to fold')
    spoon.parent = arm
    key(arm, start-14, (-36, 0, 5))
    key(arm, start-6, (-4, 0, 4))
    key(arm, start-1, (0, 0, 0))
    _binder(shell.parent, meal, start, end)
    for piece in food:
        if piece not in rings:
            _fold(piece, start, end)
    for f in range(start, end+1):
        t = ease(f, start, end)
        a = 3.36*t
        key(greens, f, (-3*t*cos(a), -3*t*sin(a), 0), (0, 0, a))
    cam = camera((0, 0, 0), 45)
    for f in range(1, start+1):
        t = ease(f, start-13, start)
        frame_camera(cam, f, (3.4*(1-t), 0, 8.44-2.85*t), 49-7*t,
                     (43 if view == 'main' else 55)+9*t, 6)


def rest(view):
    shell = bowl()
    batter(38, shell.parent)
    cloth = cover_bowl(0, 8, 63)
    cam = camera((0, 0, 0), 48)
    for f in range(1, 106):
        draw = ease(f, 4, 56)
        aside = ease(f, 67, 101)
        key(shell.parent, f, (4.38*aside, 0, 0))
        # Clear the far rim with the hanging corners before settling the hem.
        lift = 1.83*(ease(f, 38, 45)-ease(f, 53, 63))
        key(cloth, f, (4.38*aside, 0, lift-.087))
        frame_camera(cam, f, (2.1*aside, 2.67*(1-draw), 5.94-1.42*draw),
                     53-5*draw, (41 if view == 'main' else 54)-9*aside, 7)
