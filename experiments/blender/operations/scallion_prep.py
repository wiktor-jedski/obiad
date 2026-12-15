"""Rinse a spring onion bundle lengthwise and blot the bulbs and split leaves."""

from math import cos, pi, sin

from assets.ingredients.aromatic_cuts import SCALLION_LENGTH, scallion
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid
from operations.mince_scallion import mince_scallion
from operations.pat_dry import pat_dry
from operations.prep_sequence import sequence
from operations.wash_produce import rinse_row


def _bundle(*, drying):
    bunch = group('Spring onions')
    for i in range(4):
        x = (i-1.5)*1.59
        for j in range(6):
            section = group('Scallion section', (x, (j-2.5)*SCALLION_LENGTH, 0), bunch)
            scallion(section, j)
            bead = liquid(ball('Water on scallion', (0, .4*cos(i+j), (1.29, 1.13, 1.05, .49, .43, .39)[j]),
                               (.097, .155, .09), '#96dff1', section))
            if j >= 3:
                bead.location.x = -.3
            touch = 11+30*(j//2) if drying else 10+j*6+i*10
            scale_at(bead, touch-4, ((1 if drying else 0),)*3)
            scale_at(bead, touch+2, ((0 if drying else 1),)*3)
    return bunch


def wash_scallions(view, *, runoff_margin=0):
    bundle = _bundle(drying=False)
    heights, edge = {}, {}
    for f in FRAMES:
        advance = sin(2*pi*(ease(f, 6, 90)-.25))
        x = 2.37*cos(3*pi*ease(f, 8, 84))
        y = .36-7.64*advance
        z = -2.35+.63*sin(f*.14)
        key(bundle, f, (x, y, z))
        heights[f] = z+(1.34-.36*(1+advance)-.28*ease(advance, -.13, .14))
        edge[f] = (x-.79, y-6.15, z)
    rinse_row(3, 83, heights.__getitem__)
    runoff(edge, 16, 95)
    width = 38 if view == 'main' else 48
    camera((-3.9, -.1, 3.3-.14*runoff_margin), width+runoff_margin, 26 if view == 'main' else 42, 13)


def dry_scallions(view, *, margin=0):
    bundle = _bundle(drying=True)
    bundle.rotation_euler.z = -pi/2
    towel = pat_dry((0, 0, 1.45), 18, 7, 1, 99, water=True)
    # The green half splits into two narrow shoots at the fourth joint.
    mount = group('Follow the tapered tops')
    towel.parent = mount
    for f, z in ((1, 0), (20, 0), (35, -.33), (54, -.33), (65, -.94), (105, -.94)):
        key(mount, f, (0, 0, z))
    camera((0, 1.3+.16*margin, 1.1), 28.7+margin, 43 if view == 'main' else 60, 8)


def wash_and_slice(view):
    sequence(view, (25, wash_scallions), (43, dry_scallions), (105, mince_scallion))
