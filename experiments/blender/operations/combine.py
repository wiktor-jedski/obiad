"""Drop prepared cuts into a serving bowl, settling each on the preceding pieces."""

from math import cos, pi, sin, tau
from random import Random

import bpy
import numpy as np

from assets.cookware.salad_bowl import FLOOR, bowl
from core.camera import camera
from core.geometry import Surface
from core.motion import key
from core.primitives import group


def _sites(rng, layer):
    sites = [(0., 0.)]
    for radius, count in [(4.18, 6), (8.12, 12)]:
        for i in range(count):
            a = tau*i/count + layer*.84 + rng.uniform(-.08, .08)
            r = radius+rng.uniform(-.68, .68)
            sites.append((r*cos(a), r*sin(a)))
    order = []
    while sites:
        # Drop distant pieces together, so airborne cuts do not pass through each other.
        choice = max(sites, key=lambda p: min(((p[0]-x)**2+(p[1]-y)**2 for x, y in order[-2:]), default=0))
        order.append(choice)
        sites.remove(choice)
    return order


def _settle(cuts):
    graph = bpy.context.evaluated_depsgraph_get()
    settled = []
    for root, land in cuts:
        parts = [Surface.evaluated(child, graph) for child in root.children]
        offsets = np.cumsum([0]+[len(p.points) for p in parts])
        surface = Surface(np.vstack([p.points for p in parts]),
                          np.vstack([p.faces+offset for p, offset in zip(parts, offsets)]))
        z = surface.drop(FLOOR, settled)
        if land is None:
            root.location.z = z
            continue
        x, y, _ = root.location
        rx, ry, rz = root.rotation_euler
        root['land'] = land
        for f in range(1, land+1):
            t = min(1., (land-f)/16)
            queue = max(0, land-f-16)*3.25
            key(root, f, (x, y, z+queue+52*t*(1.3-.3*t)), (rx+t, ry, rz+2.25*t))
    return settled


def combine_cuts(shell, layers, *, seed=113, dropping=True):
    """Build the pile, optionally animating the upper layers, and return its support surfaces."""
    rng = Random(seed)
    cuts = []
    falling = 0
    for layer, builders in enumerate(layers):
        for j, (x, y) in enumerate(_sites(rng, layer)):
            make = builders[j % len(builders)]
            root = group(make.__name__ + ' piece', (x, y, 0))
            root['inside'] = shell.name
            root.rotation_euler = (rng.uniform(-.53, .53), rng.uniform(-.43, .43), rng.uniform(-pi, pi))
            make(root)
            land = None
            if layer and dropping:
                land = 17 + round(2.26*falling)
                falling += 1
            cuts.append((root, land))
    return _settle(cuts)


def combine(view, *, layers):
    shell = bowl()
    camera((0, 0, 4.65), 42.8 if view == 'high' else 36, 61 if view == 'high' else 32, 8)
    combine_cuts(shell, layers)
