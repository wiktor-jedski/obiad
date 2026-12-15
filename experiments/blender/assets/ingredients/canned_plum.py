"""Whole peeled plum tomato, soft fluted shoulders and a shallow stem dimple."""

from math import atan2, cos, sin

from core.materials import finish
from core.primitives import lathe


def peeled_plum(parent, loc, turn):
    profile = [(0, -3.84), (.59, -3.66), (1.39, -3.32), (1.89, -2.71),
               (2.18, -1.73), (2.31, -.54), (2.5, 1.33), (2.38, 2.26),
               (2.19, 2.97), (1.71, 3.48), (.95, 3.66), (.52, 3.51), (0, 3.16)]
    fruit = lathe('Whole peeled plum', profile, finish('Wet pulp', '#e93c20', .32),
                  loc, parent, n=40)
    for v in fruit.data.vertices:
        x, y, z = v.co
        t = atan2(y, x)+.05*z
        rib = 1+.067*cos(4*t)+.022*sin(7*t)
        v.co = x*rib+.015*z*z, z, y*rib
    fruit.rotation_euler.z = turn
    fruit['role'] = 'soft'
    return fruit
