"""Combine golden oil and balsamic in a small prep bowl."""

from math import cos, pi, sin, tau

from assets.cookware.mixing_bowl import BOWL_INNER, mixing_bowl
from assets.ingredients.vinegar import vinegar_bottle
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, key, scale_at
from core.primitives import arc, ball, group, tube
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from operations.crostini import frame_camera
from operations.oil import GOLD, drizzle
from operations.pour import flow, volume
from operations.spoon_work import stirring_spoon

BALSAMIC = '#521928'
MIXED = '#863718'
LEVEL = 3.12


def dressing(bowl, material):
    return horizontal_cut('Vinaigrette', [(0, .49), *BOWL_INNER, (0, 4)], material, bowl)


def _height(f):
    return .48+1.49*ease(f, 15, 29)+(LEVEL-1.97)*ease(f, 26, 43)


def _swirl():
    surface = liquid(group('Dressing surface'))
    for f in FRAMES:
        key(surface, f, (0, 0, _height(f)), (0, 0, 2.14*tau*ease(f, 58, 101)))
    for i in range(13):
        a, r = i*2.39, .87+.2*i
        x, y = r*cos(a), r*sin(a)
        size = 1.15-.045*i
        dash = ball('Balsamic pool', (x, y, .01), (size, .58*size, .083), BALSAMIC, surface, (0, 0, a+pi/2))
        for f in (26+i, 36+i, 57, 78+i, 91+i):
            v = ease(f, 26+i, 36+i)*(1-ease(f, 57, 91+i))
            scale_at(dash, f, (v, v, v))
    for i in range(6):
        a = i*tau/6
        r = 1.42+.41*i
        path = [(r0*cos(t), r0*sin(t), .035) for k in range(24)
                for t, r0 in [(a+k*.058, r-.023*k)]]
        streak = tube('Oil swirl', path, .104, '#f2b742' if i%2 else '#4c181b', surface)
        for f, v in ((58, 0), (68, 1), (80, 1), (98, 0)):
            scale_at(streak, f, (v, v, v))
    for a in (.35, 3.46):
        glint = tube('Dressing glint', arc(4.21, a, a+.75, .02), .061, '#ffdc7e', surface)
        scale_at(glint, 26, (0,)*3)
        scale_at(glint, 44, (1,)*3)


def _balsamic():
    bottle, plane = vinegar_bottle(color=BALSAMIC)
    lip = (-3.82, 0, 11.67)
    neck = [(2, -11.48), (2, -5.1), (1.55, -3.78), (.675, -2.64), (.675, 0)]
    # Unlike a jug, the bottle retains liquid below its narrow neck at 90°.
    # Solve the volume at lip contact, then tip past horizontal to drain it.
    angles = {}
    for f in range(22, 40):
        target = 64*(1-ease(f, 22, 39))
        lo, hi = 1.2, 1.84
        for _ in range(14):
            theta = (lo+hi)/2
            if volume(neck, theta, 0) > target:
                lo = theta
            else:
                hi = theta
        angles[f] = theta
    for f in range(1, 55):
        reach, leave = ease(f, 8, 22), ease(f, 39, 54)
        theta = angles[max(22, min(39, f))]*(reach-leave)
        x = lip[0]-11*(1-reach)-28*leave
        key(bottle, f, (x-.675*cos(theta), 0, lip[2]+.675*sin(theta)), (0, theta, 0))
        head = 0
        if f < 22:
            lo, hi = 0, 12
            for _ in range(13):
                head = (lo+hi)/2
                if volume(neck, theta, head) > 64:
                    lo = head
                else:
                    hi = head
        elif f >= 39:
            head = 14
        set_level(plane, f, lip[2]-head)
    flow('Balsamic stream', BALSAMIC, lip, 2.85, _height, .47, angles, 4, highlight='#b85436')


def mix(view):
    bowl = mixing_bowl()
    shade = tint(GOLD, ((15, GOLD), (45, '#d78a1c'), (61, '#d78a1c'), (90, MIXED)))
    shade.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .18
    level = dressing(bowl, shade)
    for f in FRAMES:
        set_level(level, f, _height(f))
    oil = drizzle((4.1, 0, 11.4), _height, start=11, end=25, flight=4,
                  width=.51, color=finish('EVOO', GOLD, .17), ripples=True)
    withdraw = group('Return cruet')
    oil.parent = withdraw
    key(withdraw, 25, (0, 0, 0))
    key(withdraw, 44, (25, 0, 0))
    _balsamic()
    _swirl()
    spoon = stirring_spoon(58, 94, height=2.96, path=(1.61, 1.67), turns=2.25, retreat=(.86, 3.85))
    approach = group('Spoon approach')
    spoon.parent = approach
    key(approach, 41, (0, 0, 32))
    key(approach, 55, (0, 0, 0))
    cam = camera((0, 0, 7), 48)
    for f in FRAMES:
        close = ease(f, 39, 61)
        lift = ease(f, 90, 102)
        frame_camera(cam, f, (1.54*close, 0, 7.4+1.6*lift), 49-21*close+4*lift,
                     (40 if view == 'main' else 47)+12*close)
