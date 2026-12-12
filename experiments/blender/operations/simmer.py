"""Compose simmering, finishing and tasting actions around the same pot of soup."""

from typing import NamedTuple

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import pot
from assets.ingredients.buckwheat import tender_grains
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.mushroom import slice_mushroom
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.palette import CREAM
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.liquids import liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.finish_soup import (
    BAY,
    YAW,
    pour_cream,
    pour_vinegar,
    retrieve_bay,
    scatter,
)
from operations.pan_ingredients import COOKED, COVERED, STOCK, toppings
from operations.spoon_work import stir, taste


class _Soup(NamedTuple):
    surface: object
    stock: object
    sprigs: list
    leaf: object


def _grain_level(f):
    return COVERED + 1.47*ease(f, 1, 63)


def _cream_level(f):
    return 3.66 + (COOKED-3.66)*ease(f, 24, 58)


def _finished_level(f):
    return COOKED


def _soup(pan, level_at, color, *, with_parsley, tint_keys=(), releasing_bay=False):
    surface = group('Soup surface', (0, 0, level_at(1)), pan)
    surface['body'] = 'Floating garnish'
    sprigs = toppings(surface, with_parsley=with_parsley)
    slice_mushroom('Right slice', .83, -.35, (6.98, 0, -.16), surface)
    leaf = bay_leaf(surface, BAY, YAW)
    leaf['body'] = 'Bay'
    for ingredient in surface.children:
        if ingredient != leaf or not releasing_bay:
            ingredient['inside'] = pan['wall']
    for r, a in [(7.89, .93), (4.3, 2.64), (7.86, 3.96), (5.46, 5.05)]:
        liquid(tube('Stock glint', arc(r, a, a+.33, .014), .061, '#ffdb91', surface))
    broth = tint(color, tint_keys) if tint_keys else mat(color)
    stock = liquid(cyl('Soup', (0, 0, 0), 8.965, 1, broth, parent=pan, n=96))
    for f in FRAMES:
        level = level_at(f)
        key(stock, f, (0, 0, (level+.55)/2))
        scale_at(stock, f, (1, 1, level-.55))
        key(surface, f, (0, 0, level))
    return _Soup(surface, stock, sprigs, leaf)


def _steam(pan, level_at, *, heating=False, width=1):
    for index, (x, y) in enumerate([(-4.33, 4.05), (.6, 5.3), (4.16, 3.9)]):
        wisp = steam(pan, x, y, 0, 6.84+index*.83, index*2.33)
        for f in (1, 22, 43, 61, 83, LAST):
            key(wisp, f, (x, y, level_at(f)+.09))
            size = (.17+.83*ease(f, 1, 61)) if heating else .71
            scale_at(wisp, f, (size*width, size, size))


def _cooktop_camera():
    camera((4.65, 0, 5.41), 39, 49)


def simmer_grains(view):
    pan = pot(0)
    hob(pan, Heat.TO_LOW)
    soup = _soup(pan, _grain_level, STOCK, with_parsley=False)
    _steam(pan, _grain_level, heating=True)
    simmer(soup.surface, gentle=False)
    taste(soup.stock, _grain_level, STOCK, start=32, add_sample=tender_grains)
    _cooktop_camera()


def mix_cream(view):
    pan = pot(0)
    soup = _soup(pan, _cream_level, STOCK, with_parsley=False,
                 tint_keys=[(30, STOCK), (61, '#dd9851'), (90, CREAM)])
    _steam(pan, _cream_level)
    pour_cream(soup.surface, _cream_level)
    stir(soup.surface, 40, 94)
    camera((-3.57, 0, 7.93), 40, 51)


def _finished_soup(*, releasing_bay=False):
    pan = pot(0)
    soup = _soup(pan, _finished_level, CREAM, with_parsley=True, releasing_bay=releasing_bay)
    _steam(pan, _finished_level)
    return soup


def add_parsley(view):
    soup = _finished_soup()
    scatter(soup.surface, soup.sprigs)
    stir(soup.surface, 58, 97)
    camera((-2.42, 0, 7.91), 39, 51)


def add_vinegar(view):
    soup = _finished_soup()
    taste(soup.stock, _finished_level, CREAM, start=58)
    pour_vinegar(soup.surface)
    camera((-1.48, 0, 7.93), 40, 51)


def warm_gently(view):
    pan = pot(0)
    hob(pan, Heat.TO_LOW)
    soup = _soup(pan, _finished_level, CREAM, with_parsley=True)
    _steam(pan, _finished_level, heating=True, width=1.32)
    simmer(soup.surface, gentle=True)
    _cooktop_camera()


def discard_bay(view):
    soup = _finished_soup(releasing_bay=True)
    retrieve_bay(soup.leaf)
    camera((5.67, 0, 7.82), 41, 51)
