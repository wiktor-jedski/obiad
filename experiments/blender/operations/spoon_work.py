"""Dip a tasting spoon into moving broth or stir the floating ingredients."""

from math import cos, sin, tau

from assets.utensils.spoons import INSIDE, OUTSIDE, tasting_spoon, wooden_spoon
from core.motion import ease, hidden_at, key
from core.primitives import group, lathe
from core.timing import FRAMES
from effects.liquids import cut_liquid, liquid


def taste(stock, level_at, sample_color, *, start, add_sample=None):
    spoon = tasting_spoon()
    displacement = lathe('Spoon displacement', [*OUTSIDE, (0, 0)], sample_color, parent=spoon)
    cut_liquid(stock, displacement, 'DIFFERENCE')
    sample = group('A spoonful', parent=spoon)
    liquid(lathe('Tasting sample', [(0, -.105), (1.59, -.105), *INSIDE[1:]], sample_color, parent=sample))
    if add_sample:
        add_sample(sample)
    for f in FRAMES:
        dip = ease(f, start, start+18)
        up = ease(f, start+25, start+44)
        x = 3.43 - 3.03*dip + 3.75*up
        z = level_at(f) + 4.2 - 4.69*dip + 6.24*up
        key(spoon, f, (x, .1, z), (0, 0, .19))
    # Keep the sample inside the cup and collect it while the rim is underwater.
    for obj in sample.children:
        hidden_at(obj, 1, True)
        hidden_at(obj, start+21, False)


def stir(surface, start, finish):
    spoon = wooden_spoon()
    for f in FRAMES:
        u = ease(f, start, finish)
        reach, leave = ease(f, start-16, start+3), ease(f, finish-3, finish+8)
        a = tau*u-.2
        key(surface, f, rot=(0, 0, tau*ease(f, start+3, finish+4)))
        key(spoon, f, ((1.79+1.7*(1-reach+leave))*cos(a), 1.73*sin(a),
                       surface.location.z+.07+4.53*(1-reach+leave)), (0, .09*cos(a), .15+.26*sin(a)))
