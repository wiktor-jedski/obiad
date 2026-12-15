"""A thin level batter, marbling, trapped air and stirring just before portioning."""

from math import cos, sin, tau
from random import Random

from assets.cookware.batter_bowl import FLOOR, INTERIOR, RADIUS, batter_bowl
from assets.ingredients.crepe import PLAIN, SPINACH
from assets.ingredients.custard import streak
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe
from core.timing import FRAMES
from effects.liquids import liquid
from effects.simmer import ripple
from operations.crostini import frame_camera
from operations.spoon_work import stirring_spoon
from operations.whisk import dissolved


def batter(bowl, color, level):
    """Follow the fill height with both the top of the mesh and the surface details."""
    low, high = level(1), level(105)
    profile = [(0, FLOOR), *INTERIOR[:-1], (RADIUS, low), (RADIUS-.08, low), (0, low)]
    fluid = liquid(lathe('Pancake mix', profile, color, parent=bowl))
    surface = liquid(group('Batter surface', (0, 0, low), bowl))
    if low != high:
        fluid.shape_key_add(name='Before pouring')
        rise = fluid.shape_key_add(name='Combined liquids')
        for v in rise.data:
            if v.co.z > INTERIOR[-2][1]:
                v.co.z = high
        for f in FRAMES:
            z = level(f)
            key(surface, f, (0, 0, z))
            rise.value = (z-low)/(high-low)
            rise.keyframe_insert('value', frame=f)
    return surface


def marble(surface, phase, shades, finish, start, end):
    for i in range(8):
        shade = shades[i % len(shades)]
        trail = streak(surface, i, tint(shade, [(start+9, shade), (end, finish)]))
        for f in range(start, end+1):
            turn = phase(f)*(.84-.041*i)
            grow = ease(f, start+i, start+14+i)*(1-ease(f, end-12, end))
            key(trail, f, (0, 0, .018+i*.004), (0, 0, turn-.79*i))
            scale_at(trail, f, (grow, grow, 1))
        dissolved(trail, end)


def gelatin(surface, phase, start, end):
    """Coarse grains pulled from one patch and redistributed through the emulsion."""
    rng = Random(28)
    for i in range(48):
        r = 6.93*rng.random()**.5
        a = i*2.4
        size = rng.uniform(.085, .172)
        grain = ball('Gelatin grain', (0, 0, 0), (size, size*.89, size*.72),
                     rng.choice(('#c48138', '#dbac52', '#ae6934')), surface)
        for f in range(start, end+1, 2):
            t = ease(f, start, end-8)
            radius = .32*r*(1-t)+r*t
            angle = a+phase(f)*(.9-.056*r)
            key(grain, f, ((1-t)*1.45+radius*cos(angle), (1-t)*1.02+radius*sin(angle),
                           size*(.7-.64*t+.26*sin(angle))))


def aerate(surface, *, beat=None):
    # Newly whipped air collects near the wall; during the rest it slowly breaks.
    rng = Random(46)
    for i in range(36):
        a = rng.uniform(0, tau)
        r = rng.uniform(2.3 if i < 10 else 5.85, 7.16)
        size = rng.uniform(.12, .29)
        xy = r*cos(a), r*sin(a)
        bubble = ball('Air bubble', (*xy, -.033), (size, size, size*.56), '#bbd87c', surface)
        if beat:
            birth = beat+i//2
            scale_at(bubble, birth, (0,)*3)
            scale_at(bubble, birth+8, (1,)*3)
        else:
            pop = 7+int(2.26*i)
            scale_at(bubble, pop-4, (1,)*3)
            scale_at(bubble, pop, (0,)*3)
            if i < 10 and r < 6.5:
                ripple(surface, xy, pop-1, .95, length=10)


def rest_batter(view, *, level):
    bowl = batter_bowl()
    surface = batter(bowl, SPINACH, lambda f: level)
    aerate(surface)
    cam = camera((0, 0, 4), 35)
    for f in FRAMES:
        aside = ease(f, 5, 47)
        close = ease(f, 21, 95)
        key(bowl, f, (-6.5+13*aside, 0, 0))
        key(surface, f, rot=(0, 0, 1.13*ease(f, 1, 68)))
        frame_camera(cam, f, (6.5*close, 0, 4), 35-6.2*close, 54+9*close if view == 'main' else 74)


def stir_batter(view, *, level, spinach=False):
    bowl = batter_bowl()
    shade = SPINACH if spinach else PLAIN
    surface = batter(bowl, shade, lambda f: level)
    stirring_spoon(17, 91, height=3.03, path=(3.12, 3.91), turns=3, retreat=(.91, 5.42))

    def phase(f):
        return 3*tau*ease(f, 17, 95)-.2

    colors = ('#aacb66', '#638e39') if spinach else ('#fff0c4', '#e5b474')
    marble(surface, phase, colors, shade, 15, 101)
    if not spinach:
        gelatin(surface, phase, 10, 104)
    camera((1.24, 0, 5.2), 33.2, 64 if view == 'main' else 72)
