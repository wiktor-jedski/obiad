"""Fold fresh curds and soft onion through a bowl of cooled potato mash."""

from math import atan2, cos, hypot, pi, sin, sqrt
from random import Random

import bpy

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.dice import onion_dice
from assets.ingredients.feta import feta
from assets.ingredients.potato import BOILER
from core.camera import camera
from core.geometry import Surface
from core.materials import tint, translucent
from core.motion import ease, key
from core.primitives import group
from operations.garnish import pile_top
from operations.mash import CENTERS, pressed_potato
from operations.seasoning import shake
from operations.spoon_work import stirring_spoon
from operations.sweat_onion import FLESH, LAYERS

START = 13
END = 49


def _fold():
    cream = '#f1d491'
    color = tint(cream, [(START, BOILER.flesh), (END, cream)])
    for x, y in CENTERS:
        flesh = pressed_potato(x, y)
        flesh.active_material = color
        pressed = flesh.data.shape_keys.key_blocks['Riced']
        folded = flesh.shape_key_add(name='Folded filling')
        folded.relative_key = pressed
        for point, base in zip(folded.data, pressed.data):
            a, b, z = base.co
            point.co = a, b, z*(1.4+.12*sin(2*a-b)+.09*cos(2*b+x))
        for f, value in ((START, 0), (END, 1)):
            folded.value = value
            folded.keyframe_insert(data_path='value', frame=f)
        for f in range(START, END+1, 2):
            t = ease(f, START, END)
            angle = 3.38*t+.12*sin(6*t+y)*sin(pi*t)
            key(flesh.parent, f, (x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle), FLOOR),
                (0, 0, angle))
        yield flesh


def _toppings():
    # Spread the fresh ingredients in irregular heaps on opposite sides.
    # The second layer of soft onion lies on the centre of the first.
    def heap(i, count, center, reach):
        a = i*2.4
        r = reach*sqrt((i+.5)/count)
        return center+3.68*r*cos(a), 4.72*r*sin(a)

    rng = Random(134)
    for i, (curd, _) in enumerate(feta()):
        curd.name = 'Twaróg curd'
        curd['role'] = 'soft'
        curd.shape_key_add(name='Crumbled')
        folded = curd.shape_key_add(name='Crushed curd')
        for point in folded.data:
            x, y, z = point.co
            point.co = x+.15*sin(y+z), y+.11*cos(x-2*z), z*.52
        for f, value in ((START+10, 0), (END, 1)):
            folded.value = value
            folded.keyframe_insert(data_path='value', frame=f)
        yield curd, *heap(i, 32, -4.06, 1), .49, rng.uniform(-1.3, 1.3)
    pulp = translucent('Translucent onion', FLESH, .62)
    for i in range(56):
        upper = i >= 34
        onion = onion_dice(pulp=pulp, peel=LAYERS)
        onion.scale = (.92, .88, .51)
        xy = heap(i-34, 22, 4.02, .78) if upper else heap(i, 34, 4.02, 1)
        yield onion, *xy, .74 if upper else .21, rng.uniform(-1.3, 1.3)


def _mix():
    spoon = stirring_spoon(START, END, height=4.72, path=(5.69, 4.65), turns=1.53, retreat=(1.74, 5.01))
    withdrawal = group('Spoon withdrawal')
    spoon.parent = withdrawal
    key(withdrawal, END+7, (0, 0, 0))
    key(withdrawal, END+17, (-25, 0, 0))
    mash = list(_fold())
    pieces = list(_toppings())
    graph = bpy.context.evaluated_depsgraph_get()
    for f in range(START, END+1, 2):
        bpy.context.scene.frame_set(f)
        support = [Surface.evaluated(obj, graph) for obj in mash]
        for i, (piece, x, y, height, spin) in enumerate(pieces):
            # The first turn reaches the cheese on the far side later. The
            # centre travels farther than the mash against the bowl wall.
            theta = atan2(y, x)
            t = ease(f, START+5*(1-cos(theta)), END)
            radius = hypot(x, y)
            sweep = (9.13-.83*radius)*t
            a = theta+sweep
            r = radius+(.03+.56*sin(i*2.76))*t
            px, py = r*cos(a), r*sin(a)
            top = pile_top(support, px, py)[0].z
            z = max(FLOOR+.69, top+height*(1-t)-(.16+.13*sin(i))*t)
            key(piece, f, (px, py, z), (.16*sin(i+t), .17*cos(i-t), spin+sweep))
    graph.update()
    for piece, *_ in pieces:
        parts = piece.children if piece.type == 'EMPTY' else [piece]
        support.extend(Surface.evaluated(part, graph) for part in parts)
    return support


def mix_filling(view):
    shell = bowl()
    support = _mix()

    def surface(x, y):
        return pile_top(support, x, y)[0].z+.12

    occupied = []
    for first, pepper in ((63, False), (83, True)):
        carrier = group('Seasoning pass')
        carrier['wall'] = shell.name
        key(carrier, first-15, (11, -9 if pepper else 0, 0))
        if pepper:
            key(carrier, first-4, (1.45, -5.8, 0))
        key(carrier, first, (0, 0, 0))
        key(carrier, first+11, (0, 0, 0))
        key(carrier, first+26, (15, 0, 0))
        shake(carrier, occupied, pepper=pepper, level=4.2, first=first, duration=11, surface=surface)
        # Only the shaker withdraws. Grains leave the cap while the
        # offset is zero and land in the stationary bowl's coordinates.
        for grain in carrier.children:
            if grain.get('role') == 'particle':
                grain.parent = shell.parent
    camera((0, 0, 7.7), 45, 51 if view == 'main' else 64, 4)
