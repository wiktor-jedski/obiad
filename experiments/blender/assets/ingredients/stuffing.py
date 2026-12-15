"""Loose spoonfuls, compacted pepper stuffing and matching grated or melted cheese."""

from math import cos, sin, sqrt
from random import Random

from assets.ingredients.courgette import shred
from assets.ingredients.mince import crumble
from assets.ingredients.pepper_cups import RIM
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe


def portion(parent, index):
    """One heaped oval tablespoon, origin at the lip."""
    spoonful = group('Hot spoonful', parent=parent)
    spoonful['role'] = 'soft'
    ball('Bound mince', (0, 0, -.09), (2.31, 1.49, 1.02), '#91492e', spoonful)
    for i in range(13):
        a = i*2.4
        r = sqrt(i/13)
        loc = (1.84*r*cos(a), r*sin(a), 1.02-1.08*r*r)
        morsel = crumble(spoonful, loc, i+index)
        morsel.rotation_euler.z = a
        if i%2:
            strip = shred(spoonful, i+index, (loc[0]*.78, loc[1]*.83, loc[2]+.35))
            strip.rotation_euler.z = .38*sin(i)
            strip.scale.x = .62
    return spoonful


def stuffing(parent, index, *, unfinished=False):
    mound = group('Packed filling', parent=parent)
    mound['role'] = 'soft'
    profile = [(0, .74), (1.86, .74), (2.26, 1.04), (2.45, 4), (2.6, RIM-.38),
               (2.13, RIM-.33), (0, RIM-.23)]
    bed = lathe('Meat filling', profile, '#965435', parent=mound, n=36)
    for i in range(17):
        r = 1.86*sqrt(i/17)
        a = i*2.4+index
        x, y = r*cos(a), r*sin(a)
        z = RIM-.53-.07*r
        crumble(mound, (x, y, z), index+i).rotation_euler.z = a
        if i%2:
            strip = shred(mound, index+i, (x*.74, y*.74, z+.37))
            strip.rotation_euler.z = a+1.57
            strip.scale.x = .65
        if i%3:
            ball('Herb fleck', (x, y, z+.51), (.14, .21, .08), '#48672a', mound)
    if unfinished:
        # Compress around the anchored floor; the granules ride the top of
        # the bed as each spoonful lands and spreads.
        for f, delta in ((1, 2.82), (37, 2.82), (44, 1.4), (88, 1.4), (96, 0)):
            key(mound, f, (0, 0, -delta))
            factor = 1-delta/(RIM-.23-.74)
            scale_at(bed, f, (1, 1, factor))
            key(bed, f, (0, 0, (RIM-.23)*(1-factor)))
    return mound


def mozzarella(parent, index, *, sprinkle=False, melt=False):
    rng = Random(82+index)
    for j in range(14):
        # Lay short curls across the filling, with the longer arcs in the centre.
        a = j*2.4+.43*index
        r = 1.45*sqrt(j/14)
        x, y = r*cos(a), r*sin(a)
        angle = a+1.57+rng.uniform(-.28, .28)
        z = RIM+.04+.2*(j//6)
        strip = shred(parent, j+index, (x, y, z), cheese=True)
        strip.rotation_euler.z = angle
        if sprinkle:
            land = 17+index*10+j
            for f in range(land-18, land+1):
                t = (land-f)/18
                key(strip, f, (x, y, z+42*t), (.48*t, .68*t, angle+3*t))
        if melt:
            key(strip, 32, (x, y, z))
            key(strip, 56, (x, y, RIM+.02))
            scale_at(strip, 32, (1, 1, 1))
            scale_at(strip, 56, (1, 1.42, .24))
    if melt:
        cheese = group('Melt', (0, 0, RIM), parent)
        cheese['role'] = 'soft'
        cream = finish('Warm mozzarella', '#ffedaf', .29)
        ball('Melted mozzarella', (0, 0, 0), (2.5, 2.46, .21), cream, cheese)
        for j in range(8):
            a = j*2.4+index
            ball('Soft edge', (2*cos(a), 2*sin(a), .02), (.57, .81, .14), cream, cheese, (0, 0, a))
        for f in range(32, 57):
            size = ease(f, 32, 56)
            scale_at(cheese, f, (size, size, size))
