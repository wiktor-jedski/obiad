"""Break two eggs and an extra yolk into heavy cream with a balloon whisk."""

from math import cos, sin

from assets.cookware.batter_bowl import FLOOR, INTERIOR, RADIUS, batter_bowl
from assets.ingredients.custard import raw_egg, streak
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import lathe
from core.timing import FRAMES, LAST
from effects.liquids import liquid
from operations.whisk import dissolved, fold_strength, stir_phase

COLOR = '#ffe290'
LEVEL = 2.23


def beat_cream(view):
    bowl = batter_bowl()
    cream = tint(COLOR, [(16, '#fffdf1'), (48, '#fff0be'), (86, COLOR)])
    liquid(lathe('Egg cream', [(0, FLOOR), *INTERIOR[:-1], (RADIUS, LEVEL), (0, LEVEL)],
                 cream, parent=bowl))
    whisker = whisk()
    for f in FRAMES:
        a = stir_phase(f)
        radius = 2.75+.99*fold_strength(f)
        lift = 1-ease(f, 2, 15)+ease(f, 87, LAST)
        key(whisker, f, (radius*cos(a), radius*sin(a), 1.09+3.46*lift+.09*sin(3*a)),
            (.08+.08*sin(a), .38-.21*cos(a)+.21*lift, 0))
    for i, phase in enumerate((.28, 2.37, 4.46)):
        white, yolk = raw_egg(bowl)
        start = (14, 24, 33)[i]
        if i == 2:
            # The third egg contributes only its yolk.
            white.hide_render = white.hide_viewport = True
        for f in range(start, start+20):
            fold = ease(f, start, start+19)
            angle = phase+1.9*fold
            x, y = 3.28*cos(angle), 3.28*sin(angle)
            if i < 2:
                key(white, f, (x, y, LEVEL-.15), (0, 0, angle))
                scale_at(white, f, (.86, .86, 1-fold))
            key(yolk, f, (x, y, LEVEL+.08-.4*fold), (0, 0, angle))
            scale_at(yolk, f, (1-.7*fold, 1+fold, 1-fold))
        dissolved(yolk, start+19)
        if i < 2:
            dissolved(white, start+19)
    for i in range(8):
        color = '#ff990d' if i%2 == 0 else '#fffef3'
        band = streak(bowl, i, tint(color, [(34, color), (85, COLOR)]))
        for f in range(15, 87):
            phase = stir_phase(f)*(.84-.041*i)
            grow = ease(f, 15+i, 33+i)
            key(band, f, (2.14*(1-grow), .68*(1-grow), LEVEL+.02+.003*i),
                (0, 0, phase+(i%2)*2.91-.63*i))
            scale_at(band, f, (grow, grow, 1))
        dissolved(band, 86)
    camera((1.24, 0, 4.6), 31.7, 56 if view == 'main' else 68)
