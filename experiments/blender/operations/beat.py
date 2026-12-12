"""Break a yolk with a balloon whisk and draw its colour through milk."""

from math import cos, sin

from assets.cookware.dipping_dish import dipping_dish
from assets.ingredients.custard import COLOR, LEVEL, custard, raw_egg, streak
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import linear, tint
from core.motion import ease, key, scale_at
from core.timing import FRAMES, LAST
from operations.whisk import dissolved, fold_strength, stir_phase


def beat_egg(view):
    dish = dipping_dish()
    milk = custard(dish, '#fffdf0')
    base = milk.active_material.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    for f, color in ((17, '#fffdf0'), (41, '#ffefc2'), (81, COLOR)):
        base.default_value = linear(color)
        base.keyframe_insert('default_value', frame=f)
    white, yolk = raw_egg(dish)
    tool = whisk()
    for f in FRAMES:
        a = stir_phase(f)
        dip = ease(f, 2, 16)
        lift = ease(f, 87, LAST)
        r = 2.07+1.65*fold_strength(f)
        key(tool, f, (-.41+r*cos(a), r*.93*sin(a), 1.03+3.46*(1-dip+lift)+.1*sin(3*a)),
            (.14+.12*sin(a), .62-.16*cos(a)+.21*(1-dip+lift), .065*sin(a)))
        if f <= 36:
            t = ease(f, 14, 36)
            scale_at(white, f, (1+.31*t, 1-.2*t, 1-t))
            key(yolk, f, (1.83-2.8*t, .67+1.4*t, LEVEL+.08-.39*t), (0, 0, a))
            scale_at(yolk, f, (1+.68*t, 1-.74*t, 1-t))
    for obj in (yolk, white):
        dissolved(obj, 36)
    for i in range(8):
        color = '#ff990d' if i%2 == 0 else '#fffef3'
        band = streak(dish, i, tint(color, [(32, color), (79, COLOR)]))
        for f in range(15, 85):
            phase = stir_phase(f)*(.84-.041*i)
            grow = ease(f, 15+i, 33+i)
            key(band, f, (1.65*(1-grow), .68*(1-grow), LEVEL+.02+.003*i),
                (0, 0, phase+(i%2)*2.91-.63*i))
            scale_at(band, f, (grow, grow, 1))
        dissolved(band, 84)
    camera((1.19, 0, 2.43), 24.9 if view == 'main' else 27.1, 49 if view == 'main' else 64)
