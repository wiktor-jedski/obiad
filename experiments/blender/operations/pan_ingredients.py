"""Maintain the same ingredient positions from sauté to service, even before seasoning."""

from dataclasses import dataclass
from math import cos, hypot, sin, sqrt, tau
from random import Random

from bpy.types import Object

from assets.ingredients.aromatics import Dice, diced, soft_onion
from assets.ingredients.buckwheat import GROAT_COLORS, kernel
from assets.ingredients.herbs import BAY_POSITION, bay_leaf, parsley
from assets.ingredients.mushroom import FLESH, SKIN, slice_mushroom
from core.motion import key
from core.primitives import group

STOCK = '#c58445'
COVERED = 2.19
COOKED = 5.19


@dataclass
class Aromatics:
    bed: Object
    slices: list[Object]
    garlic: list[Object]
    seasoning: list[Object]
    kernels: list[Object]
    leaf: Object | None


def aromatics(pan, *, seasoned, skin=SKIN, flesh=FLESH, kernel_materials=GROAT_COLORS):
    """Reserve every landing site, but build only ingredients present in this state."""
    parent = group('Pan ingredients', parent=pan)
    parent['inside'] = pan['wall']
    bed = soft_onion(parent)
    positions = [(-5.4, -.64, 1., .51), (-2.56, -4.59, .87, -.71), (3.15, -4.37, .88, .22),
                 (-.58, .36, 1.19, -.4), (5.59, .78, 1.01, -.71), (1.87, 5., .99, .52)]
    slices = [slice_mushroom(f'Pan slice {i}', size, angle, (x, y, 1.66), parent, skin=skin, flesh=flesh)
              for i, (x, y, size, angle) in enumerate(positions)]
    leaf = bay_leaf(parent) if seasoned else None
    garlic, seasoning, kernels = [], [], []
    kinds = tuple(Dice)
    rng = Random(280)
    occupied = [(x, y, size*1.95) for x, y, size, _ in positions] + [(*BAY_POSITION[:2], 2.8)]
    for i in range(750):
        angle = rng.uniform(0, tau)
        r = 8.12*sqrt(rng.random())
        x, y = r*cos(angle), r*sin(angle)
        radius = .6 if i % 4 == 0 else .34
        if any(hypot(x-a, y-b) < radius+c for a, b, c in occupied):
            continue
        occupied.append((x, y, radius))
        if i % 4 == 0:
            kind = rng.choice(kinds)
            if kind is Dice.GARLIC or seasoned:
                pieces = garlic if kind is Dice.GARLIC else seasoning
                pieces.append(diced(parent, kind, (x, y, 1.63), angle))
        else:
            shade = rng.choice(kernel_materials)
            if seasoned:
                kernels.append(kernel('Buckwheat', (x, y, 1.41), angle, .33, shade, parent))
    return Aromatics(bed, slices, garlic, seasoning, kernels, leaf)


def toppings(surface, *, serving=False, with_parsley=True, ladling=False):
    rng = Random(281)
    if serving:
        herbs = [(-2.41, 1.61), (-.88, -2.07), (1.96, 2.45)]
        occupied = [(1.13, 0., 1.7)]
    else:
        herbs = []
        occupied = [(6.98, 0., 1.65)]
        for i, a in enumerate((.61, 1.42, 2.42, 3.73, 4.94, 5.78)):
            x, y = 6.99*cos(a), 6.99*sin(a)
            if i in (0, 3, 5):
                herbs.append((x, y))
            else:
                piece = slice_mushroom(f'Simmered slice {i}', .86, rng.uniform(-1.3, 1.3),
                                       (x, y, -.18), surface)
                if i == 1:
                    if ladling:
                        key(piece, 35, (x, y, -.18))
                        key(piece, 96, (.13, 1.72, -.18))
                    occupied.append((.83, 5.35, 1.73))
                occupied.append((x, y, 1.73))
    sprigs = []
    for x, y in herbs:
        angle = rng.uniform(0, tau)
        if with_parsley:
            sprigs.append(parsley(surface, (x, y, 0), angle))
        occupied.append((x, y, .89))
    for i in range(110):
        a = rng.uniform(0, tau)
        r = 3.32*sqrt(rng.random()) if serving else rng.uniform(5.77, 8.32)
        x, y = r*cos(a), r*sin(a)
        if any(hypot(x-u, y-v) < radius+.44 for u, v, radius in occupied):
            continue
        occupied.append((x, y, .44))
        kernel('Cooked groat', (x, y, -.046), a, .435, rng.choice(('#bd6b34', '#944b28', '#ffdb91')), surface)
    return sprigs
