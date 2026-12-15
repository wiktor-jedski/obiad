"""Flat-backed garlic cloves, their lengthwise cut faces and pressed pulp."""

from math import cos, pi, sin, sqrt
from random import Random

from core.materials import mat
from core.primitives import ball, group, sections


def surface(t, angle, paper=0.):
    """Follow the same tapered arc for the clove and its dry skin."""
    radius = sqrt(1-(1.96*t-.98)**2)*(1.26-.86*t)+paper
    return (3.9*t-1.95, 1.07*radius*cos(angle),
            .035+.25*t**5+1.66*radius*sin(angle))


def clove(parent=None, loc=(0, 0, 0), *, side=0):
    """The scar faces −X. A nonzero side selects half the width along Y."""
    start = pi/2 if side < 0 else 0
    span = pi/2 if side else pi
    rings = []
    for i in range(25):
        arc = [surface(i/24, start+span*j/16) for j in range(17)]
        if side:
            ring = [*arc, (arc[0][0], 0, min(arc[0][2], arc[-1][2]))]
        else:
            ring = arc
        rings.append(ring)
    obj = sections('Peeled garlic', rings, '#ffe4ac', parent, .025)
    obj.location = loc
    obj.data.materials.append(mat('#bd8d55'))
    obj.data.polygons[0].material_index = 1
    if side:
        obj.data.materials.append(mat('#fff6de'))
        for face in obj.data.polygons:
            if face.normal.y*side < -.998:
                face.material_index = 2
    return obj


def crushed(target, cloves=2):
    """A low pile of irregular fragments under the press grid."""
    pile = group('Pressed garlic', target)
    pile['role'] = 'soft'
    height = .43*cloves
    ball('Crushed garlic core', (0, 0, height/2), (1.05, 1.05, height/2), '#ffe6ad', pile)
    rng = Random(31)
    for i in range(14*cloves):
        a = i*2.4
        r = 1.12*sqrt(i/(14*cloves))
        height = rng.uniform(.15, .26)
        z = height+(.43*cloves-.18)*max(0, 1-r**2)
        ball('Crushed garlic', (r*cos(a), r*sin(a), z), (.32, .25, height),
             rng.choice(('#ffe3a2', '#fff0bd', '#ffedb5')), pile, (0, 0, a))
    return pile
