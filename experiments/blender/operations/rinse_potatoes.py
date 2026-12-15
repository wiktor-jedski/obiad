"""Roll peeled potatoes through running water before taking them to the board."""

from math import cos, pi, sin, sqrt

from assets.fixtures.faucet import faucet
from assets.ingredients.potato import BOILER, potato
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff


def wash_potatoes(view):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    r = BOILER.radius
    heights = {f: -11 for f in FRAMES}
    # Long axes along X, with a return pass over the second row. Rotate about
    # each tuber's centre so the jet reaches both sides without moving its bed.
    for n in range(6):
        start = 10+14*n
        column = n if n < 3 else 5-n
        root = potato()
        edge = {}
        for f in FRAMES:
            row = ease(f, 43, 53)
            advance = sum(ease(f, t, t+10) for t in (12, 26))
            advance -= sum(ease(f, t, t+10) for t in (54, 68))
            x = 7*(column-advance)-7*ease(f, 88, 105)
            y = .36+5.25*((n >= 3)-row)+2.62*ease(f, 88, 105)
            roll = pi*ease(f, start-7, start+7)
            z = -3.4+1.85*(ease(f, start-8, start-1)-ease(f, start+1, start+9))
            key(root, f, (x, y-r*sin(roll), z-r*cos(roll)), (0, roll, pi/2))
            section = 1-(2*x/BOILER.length)**2-((y-.36)/r)**2
            if section > 0:
                heights[f] = max(heights[f], z+r*sqrt(section)-.05)
            edge[f] = x, y, z-r
        runoff(edge, start+1, start+14)
    leaf_spray(heights)
    camera((0, 0, 2.4), 39, 27 if view == 'main' else 41, 6)
