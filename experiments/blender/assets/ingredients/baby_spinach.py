"""Cupped baby spinach, whole or in adjoining knife-width sections."""

from math import cos, pi, sin

from core.materials import tint
from core.primitives import group, sections, tube

ROWS = 10
PITCH = .72
GREEN = ('#317a35', '#408f39', '#519d38', '#2b7531', '#529634')


def leaf(parent, loc, i, *, row=None):
    """The near end is the petiole. All slices share the continuous blade profile."""
    root = group('Spinach', loc, parent)
    center = ROWS/2 if row is None else row+.5
    curl = .46 if row is None else .12

    def point(t, u, z):
        s = t/ROWS
        width = .075 + (2+.18*cos(i*4.32))*max(0, sin(pi*max(0, s-.16)/.84))**.61*(1.22-.4*s)
        x = width*u*(1+.05*sin(17*s+i+u))+.18*sin(5*s+i)
        h = curl*(u*u*(.72+.28*sin(9*s+u+i))+.58*s**4)
        return x, (t-center)*PITCH, h+z

    a, b = (0, ROWS) if row is None else (row, row+1)
    n = (b-a)*3
    rings, spine = [], []
    for k in range(n+1):
        t = a+(b-a)*k/n
        rings.append([point(t, u/3, 0) for u in range(-3, 4)] +
                     [point(t, u/3, .082) for u in range(3, -4, -1)])
        spine.append(point(t, 0, .084))
    blade = sections('Baby spinach', rings, GREEN[i % len(GREEN)], root)
    blade.data.shade_smooth()
    tube('Spinach rib', spine, .065 if b <= 2 else .042, '#9bbc58', root)
    if row is None:
        for side in (-1, 1):
            for j in (2.35, 4.2, 6.05):
                tube('Leaf vein', [point(j+1.66*k/5, side*.84*k/5, .08) for k in range(6)],
                     .023, '#89b445', root)
    return root


def ribbons(parent, i, *, adding):
    """A loose stack of three strips; heat darkens the cut greens as they wilt."""
    bundle = group('Spinach ribbons', parent=parent)
    bundle['role'] = 'soft'
    for j in range(3):
        index = (i+j)%3
        color = ('#165324', '#286528', '#32722a')[index]
        if adding:
            color = tint(color, [(51+j*5, GREEN[index]), (98, color)])
        rings = []
        for k in range(7):
            u = (k-3)/3
            x = u*(1.15+.23*cos(i*4+j))
            y = .123*cos(4*u+i+j)
            z = (.21+.133*sin(i+j))*u*u
            rings.append([(x, y+v, z+h) for v, h in ((-.37, 0), (.35, .074), (.35, .21), (-.37, .13))])
        strip = sections('Cut spinach', rings, color, bundle)
        strip.location = (.095*cos(i+j), .46*(j-1), .133*j)
        strip.rotation_euler.z = .35*sin(i*3+j)
    return bundle
