"""Impact spray and runoff measured at the moving edges of the leaves."""

from math import cos, pi, sin, tau
from random import Random

from core.materials import translucent
from core.motion import key, scale_at
from core.palette import WATER
from core.primitives import ball, lathe
from effects.liquids import liquid
from effects.rinse_water import tap_jet


def runoff(edge, start, end):
    """The thread follows its point on the edge; beads leave it under gravity."""
    water = translucent('Runoff', '#8bdaf0', .75)
    thread = liquid(lathe('Draining water', [(0, 0), (.19, 0), (.16, -.25), (.09, -.81),
                                             (.12, -.93), (0, -1)], water, n=12))
    for f in range(start, end+1):
        x, y, z = edge[f]
        w = max(0, sin(pi*(f-start)/(end-start)))**.6
        length = w*(2.5+.47*sin(f*1.41))
        key(thread, f, (x, y, z))
        scale_at(thread, f, (w, w, length))
        if (f-start) % 4 != 3:
            continue
        bead = liquid(ball('Water bead', (0, 0, 0), (.16, .16, .29), '#a3e6ee'))
        for dt in range(7):
            t = dt/6
            key(bead, f+dt, (x, y, z-length-.68*t-3.84*t*t))
            scale_at(bead, f+dt, (max(0, sin(pi*t))**.45,)*3)


def leaf_spray(heights):
    rng = Random(819)
    tap_jet(translucent('Running water', WATER, .73), heights.__getitem__, start=2, stop=82)
    for frame in range(9, 87):
        z = heights[frame]
        if z < -7:
            continue
        a = rng.uniform(0, tau)
        size = rng.uniform(.12, .23)
        rise = rng.uniform(.84, 1.64)
        reach = rng.uniform(1.46, 3.2)
        drop = liquid(ball('Spray', (0, 0, 0), (size, size, size*1.36), '#aeebf8'))
        for dt in range(9):
            t = dt/8
            r = .47+reach*t
            key(drop, frame+dt, (r*cos(a), .36+r*sin(a), z+rise*4*t*(1-t)-1.2*t*t))
            scale_at(drop, frame+dt, (max(0, sin(pi*t))**.44,)*3)
