"""Half seeds with a flat pale split face, and a compressed bouillon cube."""

from math import cos, sin, tau
from random import Random

from core.materials import mat
from core.primitives import box, group, lathe


def split_peas(parent):
    rng = Random(231)
    peas = []
    # Leave the middle of the stock free for the meats and the tasting spoon.
    for i in range(84):
        a = i*tau/84
        r = 6.87 + .98*(i%2) + rng.uniform(-.17, .17)
        x, y = r*cos(a), r*sin(a)
        if (abs(x) < 5.55 and -6.31 < y < 6.76) or (x > 5 and abs(y) < 1.53) or (x < -5 and abs(y) < 2.43):
            continue
        shade = rng.choice(('#64923c', '#7da332', '#82a23b', '#a8bd45'))
        seed = lathe('Split pea', [(0, -.26), (.19, -.22), (.31, -.12), (.374, .033),
                                   (.36, .12), (.31, .144), (0, .144)], shade, (x, y, -.022), parent, n=16)
        seed.data.materials.append(mat(rng.choice(('#bdd75c', '#abc84f', '#dfde74'))))
        for face in seed.data.polygons[80:]:
            face.material_index = 1
        seed.rotation_euler = (rng.uniform(-.44, .44), rng.uniform(-.39, .39), a)
        seed['body'] = seed.name
        peas.append(seed)
    return peas


def bouillon(parent):
    cube = group('Bouillon', (6.6, 0, -.75), parent)
    cube['body'] = cube.name
    cube.rotation_euler.z = -.14
    box('Stock cube', (0, 0, .95), (2.31, 2.25, 1.9), '#ae7528', .2, cube)
    rng = Random(392)
    for i in range(22):
        x, y = rng.uniform(-.92, .92), rng.uniform(-.91, .91)
        color = rng.choice(('#fed06d', '#74531d', '#58732d'))
        box('Bouillon fleck', (x, y, 1.9), (.24, .12, .05), color, .024, cube, (0, 0, i))
    return cube
