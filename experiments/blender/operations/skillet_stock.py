"""Scrape and halve the wine; in the emptied skillet, whisk tomato and fish into stock."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.containers.measuring_jug import DEPTH, INTERIOR, measuring_jug
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.anchovy import fillet
from assets.ingredients.pastes import spoonful
from assets.utensils.turner import wooden_turner
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES, LAST
from effects.boil import rolling_boil
from effects.liquids import horizontal_cut, liquid
from effects.steam import steam
from operations.pour import flow, tip
from operations.pour_wine import WINE, white_wine
from operations.preheat import skillet_hob
from operations.sear_shanks import fond
from operations.slide import slide
from operations.stir_fry import feed_board
from operations.whisk import dissolved

REDUCED = '#c57a2f'
STOCK = '#d39043'
TOMATO = '#c34723'


def _base(view, level, label, color, boil):
    pan = skillet()
    pan.rotation_euler.z = pi/2
    skillet_hob(pan, Heat.HIGH)
    surface = liquid(group('Stock surface'))
    fluid = liquid(cyl(label, (0, 0, 0), 14.28, 1, color, .12, n=96))
    for f in FRAMES:
        h = level(f)-FLOOR
        key(surface, f, (0, 0, FLOOR+h))
        key(fluid, f, (0, 0, FLOOR+h/2))
        scale_at(fluid, f, (1, 1, h))
    rolling_boil(surface, boil, LAST, color='#f3b057')
    for x in (-7.6, .2, 6.3):
        vapor = steam(surface, x, 6, 0, 11., x)
        scale_at(vapor, boil-18, (0,)*3)
        scale_at(vapor, boil+10, (1,)*3)
    camera((.2, 0, 7.3), 68, 43 if view == 'main' else 58, 4)
    return pan, fluid


def deglaze(view):
    def level(f):
        depth = .064+.378*ease(f, 14, 44)-.19*ease(f, 47, LAST)
        return FLOOR+depth/(1-.17*ease(f, 47, LAST))**2

    color = tint(REDUCED, [(10, '#c48735'), (34, WINE), (94, REDUCED)])
    color.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .54
    pan, fluid = _base(view, level, 'Skillet wine', color, 38)
    white_wine((-.8, 0, 21.3), level, offset=19)
    for f in range(47, LAST+1):
        radius = 1-.17*ease(f, 47, LAST)
        scale_at(fluid, f, (radius, radius, level(f)-FLOOR))
    blade = wooden_turner()
    positions = {}
    for f in range(32, LAST+1):
        lift = 1-ease(f, 32, 46)+ease(f, 99, LAST)
        t = ease(f, 43, 102)
        a = tau*1.86*t+pi
        radius = 11.6-9.63*t
        x, y = radius*cos(a), radius*sin(a)
        key(blade, f, (x, y+33*lift, FLOOR+.055+12*lift), (.21, 0, a-pi/2))
        if 46 <= f < 100:
            positions[f] = (x, y)
    for crumb in fond(pan):
        x, y, z = crumb.location
        hit = min(positions, key=lambda f: (positions[f][0]+y)**2+(positions[f][1]-x)**2)
        for f in range(hit, hit+14):
            rise = ease(f, hit, hit+5)
            t = ease(f, hit, hit+13)
            key(crumb, f, (x*cos(t)-y*sin(t), x*sin(t)+y*cos(t), z+.39*rise))
            scale_at(crumb, f, (1-t,)*3)


def _mix_ins():
    board = feed_board(None, 25, 45, height=12.4, travel=7)
    for i in range(9):
        fish = i < 6
        if fish:
            piece = fillet(None, (0, 0, 0), crushed=True, phase=i)
            x, y = 1.24+(i//2)*2.1, 0
            release = 25+4*(i//2)
            pos = (-6.2+2.36*(i//2), 3.2*(i%2-.5), 1.23)
        else:
            piece = spoonful('Tomato paste', '#b42512')
            x, y = 9.18, 3.6*(i-7)
            release = 41+2*(i-6)
            pos = (2+.77*(i-6), y, 1.6)
        slide(piece, board, release, x, y, .26*(i%2) if fish else 1.18, pi/2 if fish else 0,
              pos, .24*i, clearance=1.16 if fish else 2.67)
        for f in range(56, 95):
            t = ease(f, 59+i, 81+i)
            a = 4.7*t
            u, v, h = pos
            key(piece, f, (u*cos(a)-v*sin(a), u*sin(a)+v*cos(a), h-.69*t), (0, 0, .24*i+a))
            scale_at(piece, f, (1+.41*t, 1-.27*t, 1-t))
        dissolved(piece, 95)


def whisk_broth(view):
    def level(f):
        return FLOOR+.747*ease(f, 13, 37)+.112*ease(f, 36, 55)

    color = tint(TOMATO, [(59, STOCK), (92, TOMATO)])
    _, pool = _base(view, level, 'Tomato broth', color, 78)
    for f in range(1, 38):
        size = ease(f, 13, 37)**.36
        scale_at(pool, f, (size, size, level(f)-FLOOR))
    jug = measuring_jug()
    plane = horizontal_cut('Meat broth', [(0, -DEPTH), *INTERIOR, (0, 0)], STOCK, jug)
    jug.parent = group('Left pour')
    jug.parent.rotation_euler.z = pi
    # Subdivide the straight wall so the shallow air wedge is resolved even at 480 ml.
    profile = [(4, -DEPTH*i/12) for i in reversed(range(13))]
    angles = tip(jug, plane, profile, (3.1, 0, 16), atan((DEPTH-480/(16*pi))/4), 8, 32,
                 approach=1, retreat=(34, 49), offset=38)
    flow('Broth stream', STOCK, (-3.1, 0, 16), 3.1, level, .95, angles, 5)
    _mix_ins()
    tool = whisk()
    for f in range(45, LAST+1):
        a = 2.3*tau*ease(f, 57, 103)
        up = 1-ease(f, 45, 59)+.38*ease(f, 98, 105)
        key(tool, f, (-5.1*cos(a), 5.2*sin(a)+42*up**3, 1.11+.045*sin(2*a)+13*up),
            (.16, -.59+.15*cos(a), .11*sin(3*a)))
