"""Looping curls of translucent steam above a hot vessel."""

from math import pi, sin

from core.materials import translucent
from core.primitives import mesh


def steam(parent, x, y, z, height, phase):
    # Tapered, translucent calligraphic ribbons with a traveling rather than bobbing curl.
    points = 36

    def ribbon(t):
        for i in range(points+1):
            u = i/points
            bend = .58*sin(8*u - t + phase) + .24*sin(4*u-.5*t) + .65*u
            half = .31*sin(pi*u)**.65
            for side in (-1, 1):
                yield (bend + side*half, .1*sin(6*u), u*height)

    strip = mesh('Rising steam', list(ribbon(0)),
                 [(i, i+1, i+3, i+2) for i in range(0, points*2, 2)],
                 translucent('Vapour', '#e7f6f7', .63), (x, y, z), parent, smooth=True)
    strip['role'] = 'soft'
    strip.visible_shadow = False
    strip.shape_key_add(name='Still')
    for f in range(5, 110, 4):
        sk = strip.shape_key_add(name=f'Curl {f}')
        for p, co in zip(sk.data, ribbon((f-1)*.12)):
            p.co = co
        for k, weight in ((f-4, 0), (f, 1), (f+4, 0)):
            sk.value = weight
            sk.keyframe_insert(data_path='value', frame=k)
    return strip
