"""Cooked red beans with a glossy skin and the cream scar of a hydrated seed."""

import bpy

from assets.ingredients.black_beans import beans
from core.materials import finish
from core.primitives import link


def kidney(parent, i):
    colors = ('#851b25', '#a42a2a', '#75101d', '#a6362e')
    name = f'Kidney skin {i%4}'
    data = bpy.data.meshes.get(name)
    if data:
        seed = link('Kidney bean', data, (0, 0, 0), parent)
    else:
        seed = beans(parent, [(0, 0, 0, 0)])
        seed.name = 'Kidney bean'
        seed.data.name = name
        skin = finish('Cooked bean', colors[i%4], .26)
        for k in range(4):
            seed.data.materials[k] = skin
    seed['body'] = seed.name
    return seed
