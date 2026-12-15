"""Coarse cooked beef and chicken bound with stock, golden onion and carrot."""

from math import cos, sin
from random import Random

import numpy as np

from assets.ingredients.beef_patty import minced_meat
from assets.ingredients.mince import crumble
from assets.ingredients.pasta_dough import loaf, mass
from core.primitives import box, group

MOIST = ('#824729', '#a45b33', '#bf7a46', '#db9a5e')
DRY = ('#995f39', '#bb7646', '#d28c55', '#e3b87c')


def contour(floor, *, stir=0, angle=0, coarse=0, gather=0):
    grid = loaf(radii=(8.93-.74*gather, 8.44-.72*gather), height=5.39+.72*gather,
                roughness=.51+.39*coarse)
    x, y, z = grid.transpose(2, 0, 1)
    r = np.hypot(x, y)
    phase = np.arctan2(y, x)-angle
    fold = np.sin(2*phase+.86*r)+.49*np.sin(phase-.91*r)
    z += floor+.012+.61*stir*fold*np.minimum(1, z/4)
    return grid


def filling(floor, *, coarse=False, gather=0):
    shader = minced_meat(DRY if coarse else MOIST)
    shader.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .49 if coarse else .29
    base = contour(floor, coarse=float(coarse), gather=gather)
    root = group('Ground filling')
    root['role'] = 'soft'
    meat = mass('Chicken and beef filling', base, shader)
    meat.parent = root
    rng = Random(7274)
    pieces = []
    for i in range(104):
        u, v = rng.randrange(4, 73), rng.randrange(4, 29)
        position = base[u, v]
        if i%3:
            fleck = crumble(root, position, i)
            fleck.scale = (.72, .67, .54)
        else:
            label, color = ('Onion fleck', '#efbf67') if i%2 else ('Carrot fleck', '#eb7825')
            fleck = box(label, position, (.49, .43, .37), color, .113, root)
        fleck.rotation_euler = (.35*sin(i), .39*cos(i), 2.4*i)
        pieces.append((fleck, u, v))
    return root, meat, pieces
