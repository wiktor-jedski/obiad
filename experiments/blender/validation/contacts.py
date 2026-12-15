"""Allowed tool contacts and required support for the board, rack, skillet and salad bowl."""

import numpy as np

from assets.appliances.oven import RACK, ROOF
from assets.cookware.board import HALF_DEPTH, HALF_WIDTH
from assets.cookware.platter import FLOOR as PLATTER_FLOOR
from assets.cookware.platter import HALF_WIDTH as PLATTER_HALF_WIDTH
from assets.cookware.roaster import SEAT
from assets.cookware.skillet import FLOOR, REST_RADIUS
from core.timing import LAST
from operations.brown import BATCHES, PLATTER_X, RESTS
from operations.roast import LIFT
from validation.collision import TOL


def prop(obj, field, default=None):
    while obj:
        if field in obj:
            return obj[field]
        if not obj.parent and field == 'body':
            return obj.name
        obj = obj.parent
    return default


def intentional(frame, a, b, bodies):
    for tip, other in ((a, b), (b, a)):
        if 'insertions' not in tip and 'insert_into' not in tip:
            continue
        tool = prop(tip, 'body')
        needle = tool == 'Meat thermometer' and tip.name == 'Probe needle'
        tine = tool.partition('.')[0] == 'Fork' and tip.name.partition('.')[0] == 'Tine'
        target = prop(other, 'body')
        if (needle or tine) and 'insertions' in tip:
            window = tip['insertions'].get(target)
            return window is not None and window[0] <= frame <= window[1]
        if (needle or tine) and tip.get('insert_into') == target:
            start, end = tip['insertion']
            return start <= frame <= end
    if 'Chef' in bodies and 'Board' not in bodies:
        # Only the cutting assembly in the stroke lane can meet food.
        blade = a if prop(a, 'body') == 'Chef' else b
        food = b if blade == a else a
        ceiling = prop(food, 'cut_ceiling', 6.9)
        return blade.name in ('Blade', 'Edge', 'Spine') and blade.matrix_world.translation.z < ceiling
    if bodies == {'Fork', 'Morsel'} and frame >= 86:
        return True
    if bodies == {'Portion C', 'Morsel'} and frame <= LIFT:
        return True
    if 'Tongs L' in bodies or 'Tongs R' in bodies:
        for start, names in BATCHES:
            if start-1 <= frame <= start+45:
                for lane, letter in zip('LR', names):
                    if bodies == {'Tongs '+lane, 'Portion '+letter}:
                        return True
    return False


def support(scene, frame, bounds, flag):
    if 'Chef' in bounds:
        for name, (lo, hi) in bounds.items():
            if name in ('Board', 'Chef'):
                continue
            if lo[2] < -TOL or max(abs(lo[0]), hi[0]) > HALF_WIDTH or max(abs(lo[1]), hi[1]) > HALF_DEPTH:
                flag(frame, name, 'Maple', 'off board')
            if frame == LAST and lo[2] > TOL:
                flag(frame, name, 'Maple', 'unsupported at rest')
    if 'Roaster' in bounds and frame in scene.objects['Roaster'].get('seated', ()):
        floor = bounds['Roaster'][0][2]
        if abs(floor-RACK) > TOL:
            flag(frame, 'Roaster', 'Rack bar', 'not seated')
        if abs(bounds['Lid'][0][2]-floor-SEAT) > TOL:
            flag(frame, 'Lid', 'Roaster', 'open seat')
        if bounds['Lid'][1][2] > ROOF+TOL:
            flag(frame, 'Lid', 'Oven', 'above roof')
    if 'Seared platter' in bounds:
        for start, names in BATCHES:
            resting = any(begin <= frame-start <= end for begin, end in RESTS)
            if not resting and frame != LAST:
                continue
            for letter in names:
                lo, hi = bounds['Portion '+letter]
                on_floor = abs(lo[2]-FLOOR) <= TOL
                if resting and (not on_floor or np.linalg.norm(np.maximum(abs(lo[:2]), abs(hi[:2]))) > REST_RADIUS):
                    flag(frame, letter, 'Skillet', 'not seated in pan')
                if frame == LAST and (abs(lo[2]-PLATTER_FLOOR) > TOL or
                                      max(abs(lo[0]-PLATTER_X), abs(hi[0]-PLATTER_X)) > PLATTER_HALF_WIDTH):
                    flag(frame, letter, 'Seared platter', 'not seated on platter')


def pile_support(bounds, names, surfaces, flag):
    vessels = {names[o] for o in surfaces if 'cavity' in o}
    for body in bounds:
        if body in vessels:
            continue
        # The support need not be the base and the top may extend above the lip.
        pieces = [s for o, s in surfaces.items() if names[o] == body]
        others = [s for o, s in surfaces.items() if names[o] != body]
        if not any(probe.tree.overlap(t.tree) for s in pieces for probe in [s.shifted(-TOL)] for t in others
                   if (t.hi >= probe.lo).all() and (t.lo <= probe.hi).all()):
            flag(LAST, body, 'pile', 'unsupported at rest')
