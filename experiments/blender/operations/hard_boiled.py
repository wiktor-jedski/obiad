"""Boil four eggs, cool and peel them, then chop them beside the parsley."""

from math import pi, sin

from assets.appliances.hob import Heat, hob
from assets.cookware import plate, salad_bowl
from assets.cookware.pot import pot
from assets.ingredients.boiled_egg import RADIUS
from assets.ingredients.cooked_eggs import (
    LENGTH,
    SHELL,
    boiled,
    chopped_half,
    intact_egg,
)
from assets.ingredients.salad_sections import CHOP
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from effects.liquids import liquid
from effects.simmer import ripple, simmer
from effects.steam import steam
from operations.chop_aromatics import chop_parsley
from operations.cut import draw, station
from operations.prep_sequence import sequence

POSITIONS = [(-3.17, 3.58), (3.17, 3.58), (-3.17, -3.58), (3.17, -3.58)]


def _water(parent, floor, radius, depth):
    water = translucent('Clear water', '#79cfe4', .23)
    liquid(cyl('Cooking water', (0, 0, floor+depth/2), radius, depth, water, .04, parent, n=96))
    return group('Waterline', (0, 0, floor+depth), parent)


def hard_boil(view):
    pan = pot(0)
    hob(pan, Heat.HIGH)
    for i, (x, y) in enumerate(POSITIONS):
        egg = intact_egg(pan, x, y, pan['floor'])
        egg['inside'] = pan['wall']
        for f in range(1, 106, 2):
            jiggle = ease(f, 19, 53)*sin(.43*f+i)
            key(egg, f, (x+.09*jiggle, y, egg.location.z), (0, .14*jiggle, .063*jiggle))
    water = _water(pan, pan['floor'], 8.95, 4.93)
    simmer(water, gentle=False)
    foam = translucent('Boiling water', '#e7fcff', .62)
    for bubble in water.children_recursive:
        if bubble.type == 'MESH' and bubble.name.startswith('Bubble'):
            bubble.active_material = foam
    for i in (-1, 0, 1):
        plume = steam(pan, 4.5*i, 1.17, 5.46, 6.24, i)
        scale_at(plume, 11, (0,)*3)
        scale_at(plume, 52, (1,)*3)
    camera((0, 0, 4.61), 35, 44 if view == 'main' else 61, 8)


def _chill(view):
    bowl = salad_bowl.bowl().parent
    water = _water(bowl, salad_bowl.FLOOR, 11.93, 4.98)
    for i, (x, y) in enumerate(POSITIONS):
        egg = intact_egg(bowl, x, y, salad_bowl.FLOOR)
        hit = 19+13*i
        z = egg.location.z
        for f in range(hit-16, hit+17):
            h = 14*(1-ease(f, hit-16, hit))+2.6*(1-ease(f, hit, hit+16))
            key(egg, f, (x, y, z+h), (0, h*.14, 0))
        ripple(water, (x, y), hit-4, 3.5, 23)
        ripple(water, (x, y), hit+14, 3.96, 25)
    camera((0, 0, 4.74), 34, 41 if view == 'main' else 62, 8)


def _peel(view):
    tray = plate.plate()
    for i in range(4):
        _, white, shells = boiled(tray, (i-1.5)*5.35, 0, plate.FLOOR)
        start = 6+18*i
        for side, half in zip((-1, 1), shells):
            for f in range(start, start+41):
                opening = ease(f, start, start+18)
                lift = ease(f, start+15, start+29)
                leave = ease(f, start+24, start+40)
                key(half, f, (0, side*(3.52*opening+27*leave), 2.5*lift+.94*leave),
                    (side*.79*lift, 0, 0))
        key(white, start+16, (0, 0, 0))
        key(white, start+20, (0, 0, -SHELL))
    camera((0, 0, 2.19), 32, 38 if view == 'main' else 62, 7)


def cool_and_peel(view):
    sequence(view, (37, _chill), (105, _peel))


def chop(view):
    blade = station()
    rows = (-8.04, -.83)
    strikes = [(9+8*(row*4+i), y+LENGTH*((i+1)/5-.5), 8) for row, y in enumerate(rows) for i in range(4)]
    herbs = [(74+8*i, 5.91+CHOP*i, 8) for i in range(4)]
    draw(blade, strikes+herbs, 5.59)
    for row, y in enumerate(rows):
        for lane, x in ((-1, -5.25), (1, 1.52)):
            for i in range(5):
                hit = strikes[4*row+min(i, 3)][0]
                for side in (-1, 1):
                    piece = chopped_half(side, i)
                    for f in range(hit, hit+10):
                        t = ease(f, hit, hit+9)
                        a = pi*t/2
                        dx = (1.72*lane+side*2.39)*sin(a)
                        z = RADIUS+.012+t*(piece['radius']-RADIUS-.012)
                        key(piece, f, (x+dx, y-.24*t*(4-i), z), (0, side*a, 0))
    chop_parsley(5.91, herbs)
