"""Bundles of long pasta swept along equal-length centre lines, in centimetres."""

from math import cos, sin, tau

import numpy as np

from core.primitives import group, mesh

GOLD = '#ffdb77'
THICKNESS = .18
SEGMENTS = 32
SIDES = 7


def paths(radius, height, grams):
    """Lay 25 cm lengths around offset, wavy arcs. Re-sample by arc length."""
    count = round(grams/4)
    rng = np.random.default_rng(746)
    paths = np.empty((count, SEGMENTS+1, 3))
    margin = radius-THICKNESS
    for i, line in enumerate(paths):
        a, b, phase = rng.uniform(0, tau, 3)
        arc = margin*rng.uniform(.39, .87)
        u = np.linspace(0, 60/arc, 150)
        wave = arc*(1+.11*np.sin(2*u+b)+.05*np.sin(4*u+a))
        x = wave*np.cos(phase+u)+(.83*margin-.95*arc)*cos(b)
        y = wave*np.sin(phase+u)*rng.uniform(.66, 1)+(.83*margin-.95*arc)*sin(b)
        # Avoid flattening the crown into a level disc. The bottom runs along the support.
        z = (i+.5)/count+.091*np.sin(2*u+b)+.04*np.sin(3*u+a)
        z = THICKNESS+(height-2*THICKNESS)*np.clip(z, 0, 1)*(1-.37*(x*x+y*y)/margin**2)
        d = np.linalg.norm(np.diff((x, y, z), axis=1), axis=0)
        s = np.r_[0, d.cumsum()]
        for k, values in enumerate((x, y, z)):
            line[:, k] = np.interp(np.linspace(0, 25, SEGMENTS+1), s, values)
    return paths


def _unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def vertices(lines, width=THICKNESS):
    axis = _unit(np.gradient(lines, axis=1))
    normal = _unit(np.cross(axis, (.026, .012, 1)))
    tangent = np.cross(normal, axis)
    a = (np.arange(SIDES)*tau/SIDES)[:, None]
    points = lines[:, :, None, :]+width*(np.cos(a)*normal[:, :, None, :]+np.sin(a)*tangent[:, :, None, :])
    return points.reshape(-1, 3)


def strands(parent, lines, color):
    rings = np.arange(lines.size//3*SIDES).reshape(len(lines), -1, SIDES)
    nxt = np.roll(rings, -1, axis=2)
    quads = np.stack((rings[:, :-1], nxt[:, :-1], nxt[:, 1:], rings[:, 1:]), -1)
    faces = quads.reshape(-1, 4).tolist()+rings[:, 0, ::-1].tolist()+rings[:, -1].tolist()
    obj = mesh('Spaghetti', vertices(lines), faces, color, parent=parent, smooth=True)
    obj['role'] = 'soft'
    return obj


def portion(parent, loc, *, radius=9, height=5, grams=450, color=None):
    nest = group('Cooked pasta', loc, parent)
    strands(nest, paths(radius, height, grams), color or GOLD)
    return nest
