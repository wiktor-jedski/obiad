"""A small dry onion base, passata, herbs and the final stick-blended sauce."""

from math import atan, cos, pi, sin, sqrt, tau
from random import Random

from assets.appliances.hob import Heat, hob
from assets.containers.measuring_jug import DEPTH, INTERIOR, RADIUS, measuring_jug
from assets.cookware.pot import POT_FLOOR, POT_R, pot
from assets.ingredients.dice import minced_garlic, onion_dice
from assets.ingredients.seasoning import seasoning_flake
from assets.utensils.immersion_blender import immersion_blender
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.boil import vortex
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer
from operations.bake_dish import heat_curls
from operations.dry_teaspoon import season_by_spoon
from operations.pinch_pair import pinch_pair
from operations.pour import flow, tip
from operations.tomato_puree import PUREE

PASSATA = '#cf391b'
SAUCE = '#e14d22'
PORTION = 400
LEVEL = POT_FLOOR+(PORTION+47)/(pi*POT_R**2)
REDUCED = LEVEL-.16


def _station(heat):
    pan = pot(0)
    if heat:
        hob(pan, heat)
    return pan


def _onions(pan, *, cooking=False, pouring=False, simmering=False, blending=False):
    flesh, skin = '#fad299', '#e4a95c'
    if cooking:
        flesh = tint(flesh, [(1, '#fff0db'), (99, flesh)])
        skin = tint(skin, [(1, '#c77569'), (99, skin)])
    if simmering:
        flesh = tint(flesh, [(12, flesh), (98, '#f68941')])
    elif blending:
        flesh = '#f68941'
    rng = Random(521)
    for i in range(32):
        garlic = i%7 == 1
        if garlic:
            part = minced_garlic(pan)
            part['role'] = 'soft'
        else:
            part = onion_dice(pan, pulp=flesh, peel=skin)
        radius = 7.24*sqrt((i+.5)/32)
        theta, yaw = i*2.4, rng.uniform(-1.6, 1.6)
        height = .325 if garlic else .56
        for f in FRAMES if cooking or pouring or simmering or blending else (1,):
            stir = ease(f, 1, 103) if cooking else 1
            rise = 0 if cooking else ease(f, 26, 83) if pouring else 1
            soften = 1 if blending else ease(f, 1, 101) if simmering else 0
            blend = ease(f, 22+i, 45+i) if blending else 0
            angle = theta+(10-.48*radius)*stir+(.62+.16*sin(i))*rise+.38*soften+1.93*blend
            r = (radius+.48*sin(2*angle+5*stir))*(1-.69*blend)
            h = height*(1-.37*stir-.22*soften)
            z = POT_FLOOR+h+(LEVEL-.14+.1*sin(i)-POT_FLOOR-h)*rise-.16*soften-.96*blend
            pos = r*cos(angle), r*sin(angle), z
            rot = 0, 0, yaw+angle
            scale = (1-.13*stir, 1-.17*stir, h/height)
            if cooking or pouring or simmering or blending:
                key(part, f, pos, rot)
                if cooking or simmering:
                    scale_at(part, f, scale)
                else:
                    part.scale = scale
            else:
                part.location, part.rotation_euler, part.scale = pos, rot, scale
        if blending:
            hidden_at(part, 44+i, False)
            hidden_at(part, 45+i, True)


def cook(view):
    pan = _station(Heat.MEDIUM)
    _onions(pan, cooking=True)
    turner = wooden_turner()
    for f in FRAMES:
        t = ease(f, 1, 103)
        a = -pi/2+8.35*t
        radius = 4.35+1.38*sin(2.8*a)
        key(turner, f, (radius*cos(a), radius*sin(a), POT_FLOOR+.115), (.24, 0, a))
    heat_curls(pan, 1.38, start=23, strength=.78)
    camera((0, 0, 4.84), 34, 55 if view == 'main' else 68, 4)


def _sauce(pan, color, level):
    sauce = liquid(cyl('Tomato sauce', (0, 0, 0), POT_R-.035, 1, color, .091, pan, n=96))
    surface = group('Sauce surface', parent=pan)
    for f in FRAMES if callable(level) else (1,):
        z = level(f) if callable(level) else level
        depth = z-POT_FLOOR
        spread = min(1, (depth/.34)**.5)
        key(sauce, f, (0, 0, POT_FLOOR+depth/2))
        scale_at(sauce, f, (spread, spread, depth))
        key(surface, f, (0, 0, z))
    return surface


def pour(view):
    pan = _station(Heat.MEDIUM)
    _onions(pan, pouring=True)

    def level(f):
        return POT_FLOOR+(LEVEL-POT_FLOOR)*ease(f, 26, 83)

    _sauce(pan, PASSATA, level)
    jug = measuring_jug()
    lip = (3.1, 0, 17.12)
    contact = atan((DEPTH-PORTION/(pi*RADIUS**2))/RADIUS)
    plane = horizontal_cut('Passata', [(0, -DEPTH), *INTERIOR, (0, 0)], PASSATA, jug)
    angles = tip(jug, plane, INTERIOR, lip, contact, 21, 78,
                 approach=1, retreat=(84, 105), offset=9.6)
    flow('Passata stream', PASSATA, lip, -3.1, level, 1.29, angles, 5, highlight='#ff9651')
    camera((5.64, 0, 9.02), 43, 53 if view == 'main' else 65, 5)


def _herbs(pan, *, adding=False, blending=False):
    spots = [(5.66*sqrt((i+.5)/15)*cos(i*2.4), 5.66*sqrt((i+.5)/15)*sin(i*2.4),
              LEVEL+.016) for i in range(15)]
    # Each simultaneous release uses the spoon's left, middle and right lanes.
    for i in range(0, len(spots), 3):
        spots[i:i+3] = sorted(spots[i:i+3])
    if adding:
        season_by_spoon(pan, spots, 83, herbs=True)
        return
    for i, (x, y, z) in enumerate(spots):
        leaf = seasoning_flake(pan, (x, y, z), i)
        leaf.active_material = mat(('#8d9c39', '#87902c', '#9caa4c', '#618431')[i%4])
        leaf['body'] = leaf.name
        leaf['role'] = 'particle'
        leaf['inside'] = pan['wall']
        for f in FRAMES:
            shift = 1 if blending else ease(f, 1, 101)
            # The first plunge draws the flakes into the open underside of
            # the bell before its lower edge reaches the surface.
            draw = ease(f, 9, 20) if blending else 0
            a = .72*shift+.26*draw
            key(leaf, f, ((x*cos(a)-y*sin(a))*(1-.64*draw)+2.25*draw,
                          (x*sin(a)+y*cos(a))*(1-.64*draw), z-.16*shift-.69*draw))
        if blending:
            hidden_at(leaf, 20, False)
            hidden_at(leaf, 21, True)


def season_sauce(view):
    pan = _station(Heat.MEDIUM)
    _sauce(pan, PASSATA, LEVEL)
    _onions(pan)
    pinch_pair(pan, LEVEL)
    _herbs(pan, adding=True)
    camera((4.64, 0, 7.94), 45, 48 if view == 'main' else 62, 3)


def reduce(view):
    pan = _station(Heat.TO_LOW)
    surface = _sauce(pan, tint(SAUCE, [(1, PASSATA), (99, SAUCE)]),
                     lambda f: LEVEL+(REDUCED-LEVEL)*ease(f, 1, 101))
    _onions(pan, simmering=True)
    _herbs(pan)
    simmer(surface, gentle=True)
    heat_curls(pan, LEVEL, strength=.9)
    camera((4.88, 0, 3.2), 39, 54 if view == 'main' else 67, 4)


def blend(view):
    pan = _station(None)
    surface = _sauce(pan, tint(PUREE, [(29, SAUCE), (84, PUREE)]), REDUCED)
    _onions(pan, blending=True)
    _herbs(pan, blending=True)
    blender = immersion_blender()

    def center(f):
        angle = tau*ease(f, 24, 90)
        return 2.25*cos(angle), 2.25*sin(angle)

    for f in FRAMES:
        plunge = ease(f, 4, 25)-ease(f, 88, 104)
        key(blender, f, (*center(f), 7.92-7*plunge), (0, .35-.24*plunge, 0))
    vortex(surface, 25, 88, center)
    camera((.85, 0, 7.85), 43, 59 if view == 'main' else 69, 6)
