"""Brown and season minced meat in a shallow skillet."""

from math import cos, sin

from assets.appliances.hob import Heat
from assets.cookware.skillet import hot_oil, skillet
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from effects.frying import pan_steam, sizzle
from operations.brown_mince import bed, fry
from operations.garlic_press import squeeze
from operations.preheat import skillet_hob
from operations.seasoning import shake
from operations.spice_mix import sauce_pool, small_pour
from operations.stir_fry import stir_layer, sweep

SOY = '#582c20'
TURN = 3.8


def _station(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    oil, lights = hot_oil(pan)
    for obj in [oil, *lights]:
        obj.scale.x = obj.scale.y = .5**.5
    pan_steam(pan, warming=False)
    camera((3, 5, 3.8), 66, 40 if view == 'main' else 50, 23)
    return pan


def brown(view):
    fry(_station(view))


def season(view):
    pan = _station(view)
    filling = group('Seasoned meat', parent=pan)
    seasoning = group('Ground pepper', parent=pan)
    seasoning['wall'] = pan['wall']
    bed(filling)
    garlic = squeeze((-4, -.8, 1.65), 1, 29, cloves=1)
    garlic.parent = filling
    small_pour('Soy sauce', SOY, (-2.42, 0, 14), lambda _: 1.58, 38, 51, width=.87)
    sauce_pool(pan, SOY, .91, 12.5, 43, 61)
    # Keep whole pepper fragments in the inner and outer bands of meat,
    # clear of the wooden edge that runs between them.
    occupied = [(5.4*cos(j*.25), 5.4*sin(j*.25), 2.19) for j in range(26)]
    shake(seasoning, occupied, pepper=True, level=1.68, first=57, duration=10)
    stir_layer(seasoning, 79, 99, TURN)
    jar = next(obj for obj in seasoning.children if obj.type == 'EMPTY')
    jar.parent = pan
    key(jar, 32, (46, -5.7, 13.32))
    key(jar, 96, (46, -5.7, 13.32))
    stir_layer(filling, 79, 99, TURN)
    sweep(pan, 79, 99, TURN)
    paddle = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    key(paddle, 60, (0, 20, 33))
    for f in range(79, 101):
        t = ease(f, 79, 99)
        scale_at(garlic, f, (1+t, 1+t, 1-t))
        key(garlic, f, (-4, -.8, 1.65-.67*t))
    sizzle(pan, 47, 105, 1.59)
