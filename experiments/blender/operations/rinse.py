"""Swish and lift a filled strainer under running water."""

from math import cos, sin

from assets.cookware.strainer import strainer
from assets.fixtures.faucet import faucet
from assets.ingredients.grain_bed import grain_bed
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.rinse_water import rinse_water


def basket_position(f):
    swish = ease(f, 9, 21)*(1-ease(f, 71, 93))
    return 1.53*swish*sin(f*.156), .7*swish*cos(f*.156), 1.2*ease(f, 81, 103)


def rinse(view, *, fill=None, surface=4.02):
    """Parent the food to the basket; surface is the height of the food above its base."""
    steel = finish('Satin stainless', '#bdd4da', .31, .44)
    _, lever = faucet(steel)
    for f, angle in ((1, .31), (11, .99), (69, .99), (80, .31)):
        key(lever, f, rot=(0, angle, 0))
    basket = strainer(steel)
    basket.rotation_euler.z = .24
    for f in FRAMES:
        key(basket, f, basket_position(f))
    if fill is None:
        grain_bed(basket, dry_frame=12, wet_frame=62)
    else:
        fill(basket)
    rinse_water(basket, basket_position, surface=surface)
    camera((1.76, 0, 4.52), 31.7, 29 if view == 'main' else 41)
