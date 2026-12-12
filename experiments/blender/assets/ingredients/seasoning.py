"""Salt, pepper and dried vegetable seasoning."""

from math import cos, sin, sqrt, tau

from core.primitives import ball, box, group

HERBS = ('#709738', '#ea5d1b', '#ffe17c', '#578639')


def peppercorn(parent, position):
    return ball('Peppercorn', position, (.24, .24, .22), '#36251e', parent)


def salt_crystal(parent, position, angle):
    return box('Salt crystal', position, (.39, .39, .39), '#fffef3', .048, parent, (.65, .27, angle))


def seasoning_mound(spoon):
    heap = group('Vegetable seasoning', parent=spoon)
    heap['role'] = 'soft'
    ball('Seasoning mound', (0, 0, -.09), (2.66, 1.62, .99), '#ee9b28', heap)
    for i in range(26):
        a = i*tau/13
        x, y = 2.29*cos(a), 1.31*sin(a)
        if i >= 13:
            x *= .65
            y *= .65
        z = -.07 + .99*sqrt(1-(x/2.66)**2-(y/1.62)**2)
        box('Dried vegetable', (x, y, z), (.48, .38, .32), HERBS[i%4], .065, heap, (0, 0, a))
    return heap


def seasoning_flake(parent, position, index):
    return box('Seasoning flake', position, (.38, .32, .25), HERBS[index%4], .045, parent,
               (.54, .39, index))
