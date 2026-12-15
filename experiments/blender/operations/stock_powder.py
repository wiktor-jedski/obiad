"""Tip a teaspoon of vegetable stock granules towards the cook."""

from math import cos, sin
from random import Random

from mathutils import Vector

from assets.ingredients.seasoning import seasoning_flake
from assets.utensils.spoons import tasting_spoon
from core.motion import ease, key, scale_at
from core.primitives import ball


def stock_spoon(x, y, z, release, dissolve):
    spoon = tasting_spoon()
    mound = ball('Vegetable bouillon', (0, 0, -.09), (1.51, 1.51, .51), '#cb8025', spoon)
    mound['role'] = 'soft'
    for f in range(release-14, release+14):
        enter = ease(f, release-14, release-6)
        leave = ease(f, release+4, release+13)
        tilt = 1.97*(ease(f, release-5, release+2)-ease(f, release+3, release+10))
        key(spoon, f, (x-66*(1-enter+leave), y, 11), (tilt, 0, 0))
        t = ease(f, release-2, release+2)
        key(mound, f, (0, -t, -.09+.27*t))
        scale_at(mound, f, (1-t,)*3)
    rng = Random(release)
    for i in range(25):
        f0 = release-2+i//5
        tilt = 1.97*ease(f0, release-5, release+2)
        start = Vector((x+.48*(i%5-2), y-1.91*cos(tilt), 11-1.91*sin(tilt)))
        piece = seasoning_flake(None, start, i)
        piece['role'] = 'soft'
        target = Vector((start.x+rng.uniform(-.89, .89), y-rng.uniform(1, 3.64), z))
        scale_at(piece, f0-1, (0,)*3)
        scale_at(piece, f0, (1,)*3)
        for dt in range(9):
            t = dt/8
            pos = start.lerp(target, t)
            pos.z = start.z+(z-start.z)*(.25*t+.75*t*t)
            key(piece, f0+dt, pos)
        scale_at(piece, dissolve-6, (1,)*3)
        scale_at(piece, dissolve, (0,)*3)
