"""Stacked potato rounds, poured custard and dots of butter for a shallow gratin."""

from math import pi
from random import Random

from assets.cookware.gratin_dish import FLOOR
from assets.cookware.vessel import vessel
from assets.ingredients.butter import pat
from assets.ingredients.potato_slices import THICKNESS, potato_slice
from core.materials import finish
from core.primitives import group
from effects.liquids import liquid

PITCH = THICKNESS+.001
LAYERS = 12
TOP = FLOOR+PITCH*LAYERS
CREAM = '#fff2d5'
COLUMNS = tuple((5.15*(col-1.5), 5.19*row) for col in range(4) for row in (-1, 0, 1))


def layers(parent, *, top_colors=None):
    rng = Random(247)
    for layer in range(LAYERS):
        for i, (x, y) in enumerate(COLUMNS):
            shade = rng.choice(('#ffe7a7', '#ffe8ad', '#ffedb9'))
            color = top_colors[i] if top_colors and layer == LAYERS-1 else shade
            disc = potato_slice(rng.randrange(6, 16), parent, flesh=color)
            disc['body'] = disc.name
            disc.location = (x+rng.uniform(-.135, .135), y+rng.uniform(-.14, .14),
                             FLOOR+PITCH*(layer+.5))
            disc.rotation_euler = (-pi/2, 0, rng.uniform(-pi, pi))
            yield layer, i, disc


def sauce(parent):
    # Unit height from the base; the bottom two rings follow the fillet.
    pool = vessel('Gratin cream', [(10.45, 7.94, 1.99, 0), (10.59, 8.08, 2.07, .08),
                  (10.80, 8.29, 2.27, .99), (10.78, 8.27, 2.25, 1), (10.52, 8, 2, 1)],
                  finish('Seasoned cream', CREAM, .22), parent)
    pool.location.z = FLOOR
    pool.scale.z = TOP-FLOOR-.11
    return liquid(pool)


def flakes(parent):
    rng = Random(397)
    portion = group('Scattered butter', parent=parent)
    for x, y in COLUMNS:
        piece = pat(portion, (x+rng.uniform(-.33, .33), y+rng.uniform(-.43, .43), TOP+.25),
                    (2.65, 1.91, .5))
        piece.rotation_euler.z = rng.uniform(-1.3, 1.3)
        yield piece
