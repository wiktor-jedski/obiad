"""Roasted pepper flesh with longitudinal lobes, wrinkled skin and cut ribbons."""

from math import cos, sin, sqrt

from assets.ingredients.peels import skin
from core.materials import finish
from core.motion import ease
from core.primitives import group, sections
from operations.peel import _release

PITCH = 1.08
WIDTH = PITCH*6


def _surface(t, s, flat=False):
    x, y = WIDTH*s, (t-.5)*8.3
    u, v = 2*s, t*2-1
    arc = sqrt(max(0, 1-u*u))*(1-v**6)
    dome = .29 if flat else 1.21
    z = .72+arc*(dome+.13*cos(7*u+.76*v)+.07*sin(8*v+u))
    return x, y*(1-.23*u**6)+.14*sin(6*u), z


def _flesh(parent, left, right, flat):
    rings = []
    for i in range(25):
        rim = [_surface(i/24, left+(right-left)*j/12, flat) for j in range(13)]
        rings.append([*rim, *((x, y, 0) for x, y, _ in reversed(rim))])
    flesh = sections('Roasted flesh', rings, finish('Roasted pepper', '#ed4827', .33), parent, .059)
    return flesh


def ribbon(i, parent=None):
    strip = _flesh(parent, (i-3)/6, (i-2)/6, True)
    for p in strip.data.vertices:
        p.co.x -= (i-2.5)*PITCH
    return strip


def roasted(parent=None, *, peel=None):
    root = group('Blistered pepper', parent=parent)
    root['body'] = root.name
    _flesh(root, -.5, .5, False)

    def surface(t, s, phase=0.):
        x, y, z = _surface(t, s)
        z += .085+.085*cos(29*t+5*s)*sin(23*s-6*t)+.06*cos(49*s+11*t)
        lift = ease(phase, t*.48, t*.48+.26)
        curl = sin(lift*3.14159)
        settle = ease(phase, .74, 1)
        x = x*(1-.44*lift)+peel_dx*lift
        y = y*(1-.32*lift)-1.4*curl
        z += 5.3*curl+lift*(4.1-z+.49*sin(11*t+4*s))-3.55*settle
        return x, y, z

    peel_dx = 0 if peel is None else peel[1]
    web, uv = skin('Blistered skin', root, ('#ad2410', '#471609', '#7b1d0d'), surface, 24, 20)
    for face in web.data.polygons:
        i, j = divmod(face.index, 20)
        spot = cos(.69*i+.25*j)+sin(.78*j-.23*i)+.45*sin(i+j)
        face.material_index = 1 if spot > 1.41 else 2 if spot > .55 else 0
    if peel is not None:
        _release(web, uv, peel[0], 38, surface)
    return root
