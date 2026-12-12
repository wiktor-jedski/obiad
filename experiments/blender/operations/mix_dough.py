"""A level tablespoon of salt and a gradual hot-water pour into the same bowl."""

from math import atan, cos, pi, sin, tau
from random import Random

import numpy as np

from assets.containers.measuring_jug import DEPTH, INTERIOR, RADIUS, measuring_jug
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.pasta_dough import flour, mass, shaggy_dough
from assets.ingredients.pierogi import DOUGH
from assets.ingredients.seasoning import salt_crystal
from assets.utensils.spoons import wooden_spoon
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key, scale_at
from core.palette import WATER
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import horizontal_cut, set_level
from effects.steam import steam
from operations.pastry import shape_poses
from operations.pour import flow, tip, tip_angles

FLOUR = '#efdcb6'


def _stir_phase(frame):
    return .6+tau*1.82*ease(frame, 42, 94)


def _salt(spoon):
    # The powder starts flush with the calibrated rim. Cut the rotating insert
    # at world level as each outgoing row of crystals clears the low edge.
    profile = [(.01, -1.27), (.79, -1.12), (1.36, -.73), (1.68, -.23), (1.77, 0)]
    plane = horizontal_cut('Level tablespoon of salt', [(0, -1.27), *profile, (0, 0)], '#fffef7', spoon)
    salt = next(o for o in spoon.children if o.name == 'Level tablespoon of salt')
    salt.scale.x = 1.54
    start, end = 12, 31
    angles = tip_angles(profile, start, end, 0)
    for f in FRAMES:
        tip_angle = angles.get(f, pi/2 if f > end else 0)
        dip = ease(f, 32, 46)
        lift = ease(f, 92, 104)
        x = -1.68+3.46*(1-ease(f, 1, start))
        y = 1.45-1.81*(1-cos(tip_angle))
        phase = _stir_phase(f)
        x += dip*(4.04*cos(phase)+1.68)
        y += dip*(3.74*sin(phase)+.36)
        z = 8.67+1.81*sin(tip_angle)-6.12*dip+3.02*lift
        key(spoon, f, (x, y, z), (tip_angle-.84*dip, -.84*dip+.41*lift, .15*dip*sin(phase)))
        set_level(plane, f, z-1.77*sin(tip_angle) if f < end else -2)
    rng = Random(108)
    pile = group('Salt grains')
    for i in range(80):
        release = start+1+i//5
        # Release only above the open part of the spoon; the loosest grains
        # gather near its low lip before falling onto the flour.
        offset = ((i%5)-2)*.49 + rng.uniform(-.13, .13)
        x, y = -1.68+offset, -.92-rng.random()*.17
        grain = salt_crystal(pile, (x, y, 8.68), i)
        grain.scale = (.78,)*3
        hidden_at(grain, release-1, True)
        hidden_at(grain, release, False)
        target = (x+rng.uniform(-.88, .88), y+rng.uniform(-.94, .31))
        for dt in range(8):
            t = dt/7
            key(grain, release+dt, (x+t*(target[0]-x), y+t*(target[1]-y), 8.68-3.98*t*t))
        mix = 39+rng.randint(0, 5)
        key(grain, mix, (*target, 4.65))
        key(grain, mix+10, (target[0]-.67, target[1]-.82, 2.71))
        hidden_at(grain, mix+11, True)


def salt_flour(view):
    bowl()

    def surface(f):
        stir = ease(f, 37, 58)*(1-ease(f, 86, 102))
        seasoning = ease(f, 18, 38)*(1-ease(f, 43, 62))
        return flour(stir=stir, angle=_stir_phase(f), salt=seasoning)

    bed = mass('Wheat flour', surface(1), FLOUR)
    bed['role'] = 'soft'
    shape_poses(bed, range(17, 104, 2), surface, 'Stir')
    _salt(tablespoon())
    camera((2.3, 0, 5.86), 41.8 if view == 'main' else 43, 46 if view == 'main' else 58)


def _mix_phase(f):
    return tau*2.7*ease(f, 6, 94)


def _dough(frame, lump):
    gather = ease(frame, 25, 103)
    rate = ease(frame, 7, 27)*(1-ease(frame, 78, 101))
    phase = _mix_phase(frame)
    dry = flour(stir=rate, angle=phase, wet=.65*ease(frame, 21, 65))
    points = dry*(1-gather) + lump*gather
    # A trough under the paddle and a bank of wet crumbs rolling ahead of it.
    x, y, z = points.transpose(2, 0, 1)
    dx, dy = x+2.42-2.67*cos(phase), y-3.75*sin(phase)
    z += rate*np.minimum(1, np.maximum(0, (z-FLOOR)/2))*(
        .61*np.exp(-((dx+sin(phase))**2+(dy-cos(phase))**2)/8)-1.04*np.exp(-(dx**2+dy**2)/4))
    return points


def mix_water(view):
    bowl()
    lump = shaggy_dough()
    lump[:, :, 2] += FLOOR
    flour_tint = tint(FLOUR, ((1, FLOUR), (19, FLOUR), (58, '#edc583'), (100, DOUGH)))
    dough = mass('Gathering dough', _dough(1, lump), flour_tint)
    dough['role'] = 'soft'
    shape_poses(dough, range(5, 104, 2), lambda f: _dough(f, lump), 'Gather')
    jug = measuring_jug()
    water = horizontal_cut('Hot water', [(0, -DEPTH), *INTERIOR, (0, 0)], WATER, jug)
    lip = (6.34, -.24, 17.45)
    contact = atan((DEPTH-300/(pi*RADIUS**2))/RADIUS)
    angles = tip(jug, water, INTERIOR, lip, contact, 16, 79,
                 approach=2, retreat=(85, 105), offset=3.68)
    flow('Hot water stream', WATER, lip, -3.1, lambda f: 3.74+1.4*ease(f, 27, 86), .85,
         angles, 5, highlight='#c2fbff', ripples=False)
    vapour = group('Warming flour')
    steam(vapour, 2.19, 1.12, 4.3, 5.34, 0)
    scale_at(vapour, 21, (1, 1, 0))
    scale_at(vapour, 39, (1, 1, 1))
    scale_at(vapour, 105, (1, 1, 1.31))
    spoon = wooden_spoon()
    for f in FRAMES:
        dip = ease(f, 1, 16)
        up = ease(f, 88, 104)
        phase = _mix_phase(f)
        key(spoon, f, (-2.42+2.67*cos(phase)-3*up, 3.75*sin(phase),
                       8.06-3.82*dip+1.72*ease(f, 27, 91)+4.31*up),
            (0, .13*cos(phase), pi+.37*sin(phase)))
    camera((4.25, 0, 10.02), 48 if view == 'main' else 49, 40 if view == 'main' else 57)
