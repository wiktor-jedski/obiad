"""Whisk milk into seasoned cream and pour it across the layered potatoes."""

from math import atan, cos, pi, sin
from random import Random

import bpy

from assets.cookware.batter_bowl import FILL, FLOOR, INTERIOR, RADIUS, RIM, batter_bowl
from assets.cookware.gratin_dish import FLOOR as BASE
from assets.cookware.gratin_dish import gratin_dish
from assets.ingredients.custard import streak
from assets.ingredients.gratin import CREAM, TOP, layers, sauce
from assets.utensils.whisk import whisk
from core.camera import camera
from core.geometry import capacity
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from operations.cover import jug_pour
from operations.crostini import frame_camera
from operations.pour import flow, tip
from operations.whisk import stir_phase


def _level(ml):
    return INTERIOR[-2][1]+(ml-capacity(INTERIOR[:-1]))/(pi*RADIUS**2)


def _seasonings(surface):
    rng = Random(765)
    for i, (name, shade, x, y, radius) in enumerate((
        ('Instant broth', '#ce7b18', -3, .64, 1.64), ('Black pepper', '#362920', 2.45, .52, .87),
        ('Ground nutmeg', '#995130', 0, -1.86, .94),
    )):
        mound = ball(name, (x, y, 0), (radius, radius, .54*radius), shade, surface)
        for f in (45, 59, 73):
            grow = ease(f, 45, 73)
            scale_at(mound, f, (1-grow, 1-grow, 1-grow))
        for k in range(24):
            a = k*2.4
            r = rng.uniform(.73*radius, radius+.76)
            grain = ball(name+' grains', (0, 0, 0), (.137, .11, .13), shade, surface)
            end = rng.uniform(1, 6.9)
            for f in (1, 46, 59, 86):
                t = ease(f, 46, 86)
                key(grain, f, (x*(1-t)+(r*(1-t)+end*t)*cos(a),
                               y*(1-t)+(r*(1-t)+end*t)*sin(a), .047-.14*t))
    for i in range(8):
        shade = '#f1bf6d' if i%2 else '#fffef3'
        trail = streak(surface, i, tint(shade, [(58, shade), (94, CREAM)]))
        for f in range(42, 97):
            amount = ease(f, 42+i, 60+i)*(1-ease(f, 80, 96))
            key(trail, f, (0, 0, .018+i*.002), (0, 0, -.54*i-.059*i*stir_phase(f)))
            scale_at(trail, f, (amount, amount, 1))


def mix_cream(view):
    bowl = batter_bowl()
    cream = liquid(lathe('Whipping cream', [(0, FLOOR), *INTERIOR[:-1], (RADIUS, _level(200)),
                           (0, _level(200))], tint('#fffae6', [(48, '#fffae6'), (88, CREAM)]), parent=bowl))
    cream.shape_key_add(name='Cream only')
    milk = cream.shape_key_add(name='Milk added')
    for v in milk.data:
        if v.co.z > 1.22:
            v.co.z = _level(450)
    surface = liquid(group('Seasonings', parent=bowl))
    _seasonings(surface)
    tool = whisk()

    def level(f):
        return _level(200+250*ease(f, 15, 41))

    jug = jug_pour((2.72, 1.84, 15.26), level, start=10, end=36,
                   contact=49.15, width=.83, color='#fffefd', offset=6.45)
    jug.parent = group('Set the empty jug aside')
    key(jug.parent, 43, (0, 0, 0))
    key(jug.parent, 57, (22, 0, 0))
    for f in FRAMES:
        milk.value = ease(f, 15, 41)
        milk.keyframe_insert('value', frame=f)
        a = stir_phase((f-43)*1.48+14)
        key(surface, f, (0, 0, level(f)), (0, 0, .73*(a-.28)))
        enter = 1-ease(f, 33, 48)
        lift = ease(f, 91, 105)
        key(tool, f, (-1.24+2.96*cos(a)-32*enter, 3.17*sin(a),
                      1.13+9.3*(1-ease(f, 41, 50))+5.52*lift), (.1, .41-.16*cos(a), .13*sin(a)))
    cam = camera((4.8, 2, 8.82), 43.8)
    for f in FRAMES:
        close = ease(f, 46, 61)
        frame_camera(cam, f, (4.8-4*close, 2-2*close, 8.82-3*close), 43.8-9.2*close,
                     53 if view == 'main' else 64, 2)


def pour_cream(view):
    dish = gratin_dish()
    list(layers(dish))
    lip = (-4.65, 0, 14.15)

    def origin(f):
        t = ease(f, 14, 86)
        return lip[0]+15.45*t, 4.9*sin(5*pi*t), lip[2]

    # Measure the actual potato surface before adding the liquid. Where the
    # pour crosses a gap it must reach the rising pool, not stop in midair.
    graph = bpy.context.evaluated_depsgraph_get()
    hits = {}
    for f in range(19, 92):
        x, y, _ = origin(f-5)
        _, point, *_ = bpy.context.scene.ray_cast(graph, (x-3.1, y, TOP+1), (0, 0, -1))
        hits[f] = max(point.z, BASE+(TOP-BASE-.11)*ease(f, 19, 91))

    pool = sauce(dish)
    bowl = batter_bowl()
    plane = horizontal_cut('Mixed cream', FILL, CREAM, bowl)
    angles = tip(bowl, plane, INTERIOR, lip, atan((RIM-_level(450))/RADIUS),
                 14, 86, approach=2, retreat=(90, 105), offset=6.4)
    # Move the low lip, not the airborne stream. The horizontal cutting plane
    # is fixed in world coordinates and spans the whole path.
    carriage = group('Across the dish')
    bowl.parent = carriage
    for f in FRAMES:
        x, y, _ = origin(f)
        key(carriage, f, (x-lip[0], y, 0))
        amount = ease(f, 19, 91)
        scale_at(pool, f, (1, 1, (TOP-BASE-.11)*amount))
    flow('Cream stream', CREAM, origin, -3.1, lambda f: hits[max(f, 19)], 1.04, angles, 5,
         highlight='#fffef8', ripples=False)
    camera((9.12, 1.9, 11.1), 58, 42 if view == 'main' else 58, 6)
