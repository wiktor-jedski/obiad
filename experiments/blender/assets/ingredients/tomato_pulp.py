"""A 200 g tomato with an exposed seed face and its wet grated pulp."""

from math import cos, pi, sin, tau
from random import Random

from assets.ingredients.caprese import QUARTER_INCH, _pulp
from core.materials import finish, mat
from core.primitives import ball, cyl, group, sections
from effects.liquids import liquid

RADIUS = 3.64
RED = '#df321e'


def tomato_half():
    root = group('Tomato half')
    rings = []
    for i in range(19):
        a = i*1.55/18
        r = RADIUS*cos(a)
        rings.append([(r*cos(j*tau/48), -.016-RADIUS*sin(a), r*sin(j*tau/48)) for j in range(48)])
    fruit = sections('Tomato skin', rings, finish('Tomato', RED, .28), root)
    fruit.data.shade_smooth()
    fruit.data.materials.append(mat('#ff6643'))
    fruit.data.polygons[0].material_index = 1
    fruit.data.polygons[0].use_smooth = False
    cut = group('Wet cut', (0, -QUARTER_INCH/2-.012, 0), root)
    cut.rotation_euler.z = pi
    _pulp(cut, RADIUS, .33)
    return root


def grated_tomato(parent, z, radius):
    depth = 400/(pi*radius**2)
    root = liquid(group('Grated pulp', (0, 0, z), parent))
    cyl('Fresh tomato pulp', (0, 0, depth/2), radius, depth, finish('Juice', '#df3b23', .31), .28, root, n=96)
    rng = Random(485)
    for i in range(67):
        a = rng.uniform(0, tau)
        r = rng.uniform(.14, .98)*radius
        seed = i%4 == 0
        color = '#ffce67' if seed else rng.choice(('#ee4a29', '#fa5934', '#cd2815'))
        ball('Pulp shred', (r*cos(a), r*sin(a), depth), (.19, .09, .07) if seed else (.58, .24, .12),
             color, root, (0, 0, a*.72))
    return root
