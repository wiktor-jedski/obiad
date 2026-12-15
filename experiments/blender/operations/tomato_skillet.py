"""Build up a tomato and pepper base and open spoon wells in the reduction."""

from math import cos, hypot, pi, sin, sqrt

import bpy

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import minced_garlic, onion_dice
from assets.ingredients.feta import feta
from assets.ingredients.red_pepper_dice import red_die
from assets.ingredients.tomato_reduction import (
    COOKED,
    FRESH,
    FULL,
    LEVEL,
    WELLS,
    hollow,
    pulp,
    puree,
    shades,
    texture,
    thick_sauce,
    well,
)
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.simmer import simmer
from operations.preheat import skillet_hob
from operations.seasoning import shake
from operations.slide import slide
from operations.sofrito import _seafood_board
from operations.spice_mix import add_spoonful
from operations.stir_fry import feed_board, sweep

TURNS = {13: (55, 94, 4.12), 14: (48, 94, 3.64), 15: (81, 97, 2.45), 16: (12, 93, 7.79)}
PRESSES = (9, 33, 57, 81)


def _spots(count, phase=0):
    points = []
    for i in range(count):
        a = phase+2.39996*i
        r = 13.33*sqrt((i+.5)/count)
        points.append((r*cos(a), r*sin(a)))
    return sorted(points)


def _turn(i, stage, born, f, x, y):
    # Faster near the working edge, slower at the outer wall.
    pace = 1-.46*(x*x+y*y)/196
    a = 0
    for k in range(born, min(16, stage)+1):
        start, end, arc = TURNS[k]
        a += arc*(ease(f, start, end) if k == stage else 1)
    a *= pace
    if stage in (13, 14, 15):
        # A small radial fold under the blade breaks the spiral while stirring.
        fold = sin(pi*ease(f, start, end))
        wobble = 1+.08*fold*sin(i*1.41+a)
        x, y = x*wobble, y*wobble
        a += .083*fold*cos(i*2.35+a)
    return x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), a+1.638*i


def _wells(x, y, stage, f):
    if stage < 18:
        return x, y, 0
    i = min(range(4), key=lambda j: hypot(x-WELLS[j][0], y-WELLS[j][1]))
    u, v = WELLS[i]
    d = hypot(x-u, y-v)
    t = ease(f, PRESSES[i], PRESSES[i]+11) if stage == 18 else 1
    if d < 5.2:
        shift = t*max(0, 4.27-.82*d)
        x += (x-u)/d*shift
        y += (y-v)/d*shift
        d += shift
    return x, y, t*hollow(d)


def _keyframes(stage, start):
    if stage <= 16:
        return range(start, 106, 2)
    if stage == 18:
        return range(1, 106, 2)
    return (start,)


def _sofrito(pan, stage):
    if stage <= 15:
        oil, glints = hot_oil(pan)
        oil.scale.z = 1.5
        oil.location.z = FLOOR+.0525
        for glint in glints:
            glint.location.z = .035
    if stage < 15:
        sizzle(pan, 21 if stage == 13 else 1, 105, FLOOR+.18)
    if stage == 13:
        poses = feed_board(pan, 12, 42, travel=13.7)
    elif stage == 14:
        poses = feed_board(pan, 12, 29, travel=6.9)
    skin = tint('#dfa353', [(48, '#f4d293'), (94, '#dfa353')]) if stage == 13 else '#dfa353'
    flesh = tint('#f0c98e', [(48, '#fff3d4'), (94, '#f0c98e')]) if stage == 13 else '#f0c98e'
    if stage == 13:
        alpha = flesh.node_tree.nodes['Principled BSDF'].inputs['Alpha']
        alpha.keyframe_insert('default_value', frame=48)
        alpha.default_value = .73
        alpha.keyframe_insert('default_value', frame=94)
    for kind in range(13, min(stage+1, 15)):
        garlic = kind == 14
        batch = group('Minced clove' if garlic else 'Softening pepper and onion', parent=pan)
        batch['role'] = 'soft'
        points = _spots(12 if garlic else 108, phase=kind)
        for i, (x, y) in enumerate(points):
            pepper = not garlic and i%2 == 0
            if garlic:
                part = minced_garlic(batch)
                part.active_material = mat('#fff1b7')
                row, col = divmod(i, 3)
                start, bx, by, h = 12+row*5, 1.46+row*1.5, (col-1)*1.4, .325
            else:
                row, col = divmod(i, 9)
                if pepper:
                    part = red_die(batch, (0, 0, 0))
                    h = 0
                else:
                    part = onion_dice(batch, pulp=flesh, peel=skin)
                    h = .56
                start = 12+row*2+col%3
                bx, by = .88+row*1.15, (col-4)*1.23
            if stage == kind:
                slide(part, poses, start, bx, by, h, 0, (x, y, FLOOR+h), 1.638*i)
            for f in _keyframes(stage, start+11 if stage == kind else 1):
                u, v, angle = _turn(i, stage, kind, f, x, y)
                u, v, rise = _wells(u, v, stage, f)
                wilt = ease(f, 47, 94) if stage == 13 else 1
                measure = 1-(.13 if pepper else .31)*wilt
                if stage == 13:
                    scale_at(part, f, (1, 1, measure))
                else:
                    part.scale.z = measure
                z = FLOOR+h*measure
                if stage >= 15:
                    mixed = ease(f, 74, 101) if stage == 15 else 1
                    top = _level(stage, f)+rise
                    z += mixed*(top-.37+h*measure-z)
                key(part, f, (u, v, z), (0, 0, angle))


def _level(stage, frame):
    if stage == 15:
        return FLOOR+(FULL-FLOOR)*ease(frame, 38, 101)
    if stage == 16:
        return FULL+(LEVEL-FULL)*ease(frame, 12, 98)
    return LEVEL


def _tomatoes(pan, stage):
    if stage == 15:
        poses = _seafood_board()
    shade = tint(COOKED, [(10, FRESH), (95, COOKED)]) if stage == 16 else FRESH if stage == 15 else thick_sauce()
    sauce = puree(pan, shade)
    if stage < 17:
        for f in FRAMES:
            h = (_level(stage, f)-FLOOR)/(LEVEL-FLOOR)
            r = ease(f, 37, 88)**.5 if stage == 15 else 1
            scale_at(sauce, f, (r, r, h))
            key(sauce, f, (0, 0, FLOOR*(1-h)))
    if stage >= 18:
        for (x, y), start in zip(WELLS, PRESSES):
            depression = well(sauce, x, y)
            if stage == 18:
                depression.keyframe_insert('value', frame=start)
            depression.value = 1
            if stage == 18:
                depression.keyframe_insert('value', frame=start+11)
    if stage == 16:
        surface = group('Boiling juice', parent=pan)
        simmer(surface, gentle=False)
        for f in FRAMES:
            key(surface, f, (0, 0, _level(stage, f)+.19))
    colors = shades()
    points = _spots(72, 1.19)
    for j in range(0, 72, 9):
        points[j:j+9] = sorted(points[j:j+9], key=lambda xy: xy[1])
    for i, (x, y) in enumerate(points):
        piece, soft = pulp(pan, i)
        row, col = divmod(i, 9)
        release = 12+row*4
        if stage == 15:
            slide(piece, poses, release, 1.62+row*2.9, (col-4)*2.46, 0, 0,
                  (x, y, FLOOR+.19), 1.638*i, 1.46)
            soft.keyframe_insert('value', frame=release+10)
            soft.value = .56
            soft.keyframe_insert('value', frame=105)
        elif stage == 16:
            soft.value = .56
            soft.keyframe_insert('value', frame=1)
            soft.value = 1
            soft.keyframe_insert('value', frame=93)
        else:
            soft.value = 1
        if stage >= 16:
            piece.active_material = colors[i%4]
        for f in _keyframes(stage, release+11 if stage == 15 else 1):
            u, v, angle = _turn(i, stage, 15, f, x, y)
            u, v, rise = _wells(u, v, stage, f)
            depth = .51+.13*sin(i*3)
            if stage < 17:
                depth += .44*(1-ease(f, 7, 92) if stage == 16 else 1)
            z = max(FLOOR+.19, _level(stage, f)-depth+rise)
            key(piece, f, (u, v, z), (0, 0, angle))


def _season(pan):
    # Bring the spoons in from the left, clear of the departing tomato board.
    spices = group('Ground peppers', parent=pan)
    spices.rotation_euler.z = pi
    add_spoonful(spices, 'Sweet paprika', '#de501f', 8.84, -6.4, 45, 1.72, 93, powder=True)
    add_spoonful(spices, 'Cayenne', '#9d2513', 8.84, 2.6, 51, 1.68, 96, powder=True)
    for obj in bpy.context.scene.objects:
        if obj.name.partition('.')[0] == 'Tablespoon':
            obj.parent = spices
    # Keep both the jar and its discharge path in the same frame of reference.
    for pepper, first in ((False, 60), (True, 71)):
        lane = group('Seasoning lane', (1.45, 5.84, 0) if pepper else (6.28, -6.5, 0), pan)
        lane.rotation_euler.z = pi/2 if pepper else -pi/2
        lane['wall'] = pan['wall']
        shake(lane, [], pepper=pepper, first=first, duration=5, level=2.21)
        jar = next(o for o in lane.children if o.name == ('Pepper shaker' if pepper else 'Salt shaker'))
        for frame in (first-19, first+29):
            key(jar, frame, (47, -9 if pepper else 9, 14.2))


def _cheese(pan, stage):
    poses = feed_board(pan, 17, 81, travel=18) if stage == 17 else None
    curds = list(feta())
    for i, (x, y) in enumerate(_spots(32, .54)):
        part, _ = curds[i]
        part.parent = pan
        part['role'] = 'soft'
        row, col = divmod(i, 4)
        release = 17+row*9+col%2
        if poses:
            slide(part, poses, release, 1.2+row*1.72, (col-1.5)*2.27, .61, 0,
                  (x, y, LEVEL+.46+texture(x, y)), 1.32*i, 1.12)
        for f in _keyframes(stage, release+11 if poses else 1):
            u, v, rise = _wells(x, y, stage, f)
            key(part, f, (u, v, LEVEL+.46+texture(u, v)+rise), (0, 0, 1.32*i))


def _press(pan):
    tool = tablespoon(pan)
    key(tool, 1, (-6, 4.5, 9.2), (0, -.38, .2))
    for (x, y), start in zip(WELLS, PRESSES):
        for dt in range(-4, 19):
            t = ease(dt, 0, 11)
            lift = 1-ease(dt, -4, 0)+ease(dt, 11, 18)
            a = 2*pi*t
            key(tool, start+dt, (x+.86*sin(a), y-.85*cos(a), LEVEL+1.75-.97*t+5*lift),
                (.09*sin(a), -.42, .16*cos(a)))
    key(tool, 105, (8, -3, 10.1), (0, -.29, .3))


def base(view, *, stage):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    camera((3, 5.2, 3.6), 66 if view == 'main' else 72, 43 if view == 'main' else 55, 18)
    _sofrito(pan, stage)
    if stage >= 15:
        _tomatoes(pan, stage)
    if stage == 15:
        _season(pan)
    if stage in TURNS:
        start, end, arc = TURNS[stage]
        sweep(pan, start, end, arc, angle=-1.88 if stage == 15 else 0,
              depth=.71 if stage < 15 else 1.07)
        if stage < 16:
            tool = next(o for o in pan.children if o.name == 'Wooden turner')
            key(tool, start-16, (0, 27, 33))
    if stage >= 17:
        _cheese(pan, stage)
    if stage == 18:
        _press(pan)
    if stage < 20:
        pan_steam(pan, warming=stage == 13)
    return pan
