"""A single layer of shanks, three-quarters covered, from the hob to the oven."""

from math import cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.appliances.oven import RACK, oven
from assets.cookware.dutch_oven import FLOOR, SEAT, dutch_oven, lid
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.shank import HALF, LANES, SEARED, shank
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import arc, ball, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.boil import rolling_boil
from effects.liquids import liquid
from effects.simmer import ripple
from effects.steam import steam
from operations.crostini import frame_camera
from operations.preheat import skillet_hob
from operations.soffritto import BED, vegetables

LEVEL = BED+1.5*HALF
TOP = BED+2*HALF
BROTH = '#c65c2a'
JUS = '#9b4020'
GLOSS = '#b95720'


def loaded(dish):
    vegetables(dish)
    for i, (x, y) in enumerate(LANES):
        piece = shank(i, (x, y, BED+HALF), SEARED, parent=dish)
        piece['inside'] = dish['wall']


def liquid_layer(dish, level, color):
    surface = liquid(group('Sauce surface', parent=dish))
    pool = liquid(cyl('Braising liquid', (0, 0, 0), 14.9, 1, color, .13, dish, n=96))
    for f in FRAMES if callable(level) else (1,):
        h = level(f) if callable(level) else level
        depth = h-FLOOR
        scale_at(pool, f, (1, 1, depth))
        key(pool, f, (0, 0, FLOOR+depth/2))
        key(surface, f, (0, 0, h))
    return surface


def bay(surface, *, adding=False, braised=False):
    sites = ((0, -12.64, 0), (-12.52, 0, pi/2), (0, 12.41, 0)) if braised else (
        (0, -7.86, pi/2), (0, 2.26, pi/2), (0, 9.55, pi/2))
    for i, (x, y, angle) in enumerate(sites):
        leaf = bay_leaf(surface, (x, y, .085), angle+.065*sin(i))
        leaf['role'] = 'rigid'
        leaf['inside'] = surface.parent['wall']
        if adding:
            for f in range(47, 74):
                up = 1-ease(f, 47+i*4, 63+i*4)
                key(leaf, f, (0, y, .085+37*up+95*up**4), (.67*up, 0, pi/2+.065*sin(i)+up))


def wisps(parent, *, start=None, end=None):
    for x in (-7.3, .7, 7.24):
        vapor = steam(parent, x, 6, 1., 9.1+.77*sin(x), x)
        if start is not None:
            scale_at(vapor, start, (0,)*3)
            scale_at(vapor, start+19, (1,)*3)
        if end is not None:
            scale_at(vapor, end-10, (1,)*3)
            scale_at(vapor, end, (0,)*3)


def _gentle(surface):
    for i in range(12):
        a = i*tau/12
        x, y = 12.98*cos(a), 12.98*sin(a)
        bubble = liquid(group('Simmer', (x, y, 0), surface))
        ball('Simmer bubble', (0, 0, -.05), (.64, .64, .52), '#ffbc68', bubble)
        tube('Bubble glint', arc(.46, 1.71, 3.69, .33), .077, '#fff3ba', bubble)
        for start in range(32+i*3, 72, 23):
            for f, size in ((start, 0), (start+7, 1), (start+9, 0)):
                scale_at(bubble, f, (size,)*3)
            ripple(surface, (x, y), start+7, 1.21, 10)


def covered_braise(view, *, load_oven=False):
    dish = dutch_oven()
    loaded(dish)
    sauce = liquid_layer(dish, LEVEL, BROTH)
    bay(sauce)
    cover = lid(dish)
    if load_oven:
        _, door = oven()
        cam = camera((0, -26, 20), 69)
        for f in FRAMES:
            insert = ease(f, 24, 67)
            close = ease(f, 69, 98)
            key(door, f, rot=(pi/2*(1-close), 0, 0))
            key(dish, f, (0, -26+43.5*insert, RACK+1.4*(1-insert)))
            wide = ease(f, 4, 25)
            frame_camera(cam, f, (0, -26*(1-wide), 20+2*wide), 68+37*wide,
                         8+(1-wide)*(41 if view == 'main' else 53), 7)
        return
    skillet_hob(dish, Heat.TO_MEDIUM_LOW)
    wisps(sauce, start=23, end=84)
    _gentle(sauce)
    for f in FRAMES:
        above = 1-ease(f, 75, 96)
        key(cover, f, (-48*(1-ease(f, 53, 78)), 0, SEAT+7.8*above))
    camera((2.3, 0, 7), 65, 46 if view == 'main' else 61, 3)


def reduce_jus(view):
    dish = dutch_oven()
    skillet_hob(dish, Heat.TO_HIGH)
    vegetables(dish)
    color = tint(JUS, [(31, JUS), (99, GLOSS)])
    color.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .25
    sauce = liquid_layer(dish, lambda f: 2.35-1.17*ease(f, 39, 101), color)
    bay(sauce, braised=True)
    wisps(sauce, start=18)
    rolling_boil(sauce, 34, 96, color='#f48e32')
    # The second ring of bubbles boils briskly at the perimeter.
    rim = liquid(group('Boiling perimeter', parent=sauce))
    rim.scale = (1.63, 1.63, 1)
    rolling_boil(rim, 43, 99, color='#ed8532')
    for f in range(34, LAST+1):
        key(sauce, f, rot=(0, 0, .068*sin(.31*f)))
    camera((3, 0, 3.9), 58, 46 if view == 'main' else 64, 3)
