"""Perimeter boil and pale clusters of rising protein foam."""

from math import cos, sin, tau
from random import Random

from core.motion import ease, key, scale_at
from core.primitives import arc, ball, group, tube
from effects.liquids import liquid
from effects.simmer import ripple


def rolling_boil(surface, start, stop, *, color='#d5d95e'):
    rng = Random(573)
    for i in range(13):
        a = i*tau/13
        x, y = 7.61*cos(a), 7.61*sin(a)
        size = rng.uniform(.47, .83)
        root = liquid(group('Rolling boil', (x, y, 0), surface))
        ball('Stock bubble', (0, 0, -.09), (size, size, size*.89), color, root)
        tube('Boil glint', arc(size*.69, 1.97, 3.69, size*.5, 10), .061, '#fffad5', root)
        for f0 in range(start+i%5*3, stop, 18):
            for k, s in ((0, 0), (6, .8), (9, 1), (10, 0)):
                scale_at(root, f0+k, (s,)*3)
            ripple(surface, (x, y), f0+8, 1.25, 9)


def foam(parent):
    head = liquid(group('Rising foam', parent=parent))
    rng = Random(102)
    for i in range(34):
        r = 1.32*(i/33)**.6
        a = i*2.39
        size = rng.uniform(.26, .49)
        shade = rng.choice(('#fff5cc', '#f4e3b2', '#fffae8'))
        bubble = ball('Froth', (r*cos(a), r*sin(a), .32-.22*r), (size, size, .7*size), shade, head)
        for f in (1, 21, 33):
            s = .25+.75*ease(f, i//3, 21+i//3)
            scale_at(bubble, f, (s,)*3)
    return head


def vortex(surface, start, stop, center):
    """Broken spirals of lighter soup swept in toward a submerged blender."""
    eddy = liquid(group('Vortex', parent=surface))
    for i in range(3):
        points = []
        for j in range(68):
            a = tau*i/3 - .04*j
            r = 1.1 + .058*j
            points.append((r*cos(a), r*sin(a), .036))
        tube('Puree wake', points, .1, '#e3dc79', eddy)
    for f in range(start, stop+1):
        size = ease(f, start, start+9)*(1-ease(f, stop-12, stop))
        key(eddy, f, (*center(f), 0), (0, 0, (f-start)*.19))
        scale_at(eddy, f, (size,)*3)
