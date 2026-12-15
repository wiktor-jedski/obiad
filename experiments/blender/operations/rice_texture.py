"""Lift an intact sample, draw a channel to test the flow, then rest off the hob."""

import numpy as np

from assets.appliances.hob import Heat
from assets.cookware.trivet import trivet
from assets.ingredients.rice import rice_surface
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from effects.absorbing_stock import wash
from effects.frying import pan_steam
from effects.simmer import simmer
from operations.crostini import frame_camera
from operations.grain_pan import CREAMY, bed, grain_pot
from operations.pan_ingredients import STOCK
from operations.spoon_work import taste
from operations.stock_ladle import AREA, DOSE, ladle_stock
from operations.stock_rice import COOKED

REST = COOKED+DOSE/AREA


def taste_rice(core, height, start):
    def grains(parent):
        sample = rice_surface(parent, 1.24, 23, lambda r: .18-.14*r*r)
        sample.name = 'Tasting grains'
        sample['role'] = 'soft'

    taste(core, lambda f: height, CREAMY[2], start=start, add_sample=grains)


def sample(view):
    pan = grain_pot()
    _, core = bed(pan, COOKED, CREAMY)
    pan_steam(pan, warming=False)
    taste_rice(core, COOKED, 15)
    cam = camera((0, 0, 5), 38)
    for f in FRAMES:
        lift = ease(f, 38, 93)
        frame_camera(cam, f, (1+5*lift, 0, 4.65+5.25*lift), 40-15*lift,
                     (54 if view == 'main' else 71)-8*lift)


def _furrow(grains):
    # The first scrape holds its shape. After loosening, the banks creep
    # back together behind the second stroke instead of leaving a channel.
    data = np.empty((len(grains.data.vertices), 3), dtype=np.float32)
    grains.data.vertices.foreach_get('co', data.ravel())
    seeds = data.reshape(-1, 24, 3)
    centres = seeds.mean(axis=1)
    x, y = centres[:, 0], centres[:, 1]
    grains.shape_key_add(name='Even spread')
    weights = np.exp(-.064*x*x)*np.sign(x)
    for i in range(-4, 5):
        band = (y >= i-.5) & (y < i+.5)
        moved = seeds.copy()
        moved[band, :, 0] += 1.82*weights[band, None]
        moved[band, :, 2] += .28*np.abs(weights[band, None])
        shape = grains.shape_key_add(name=f'Channel {i}')
        shape.data.foreach_set('co', moved.ravel())
        start = 10-2*i
        for f, u in ((start-2, 0), (start+2, 1), (29, 1), (46, 0),
                     (start+52, 0), (start+56, 1), (start+61, .93), (start+83, 0)):
            shape.value = u
            shape.keyframe_insert('value', frame=f)


def consistency(view):
    source = grain_pot(-13, Heat.MEDIUM_LOW)
    pan = grain_pot(13)

    def level(f):
        return COOKED+(REST-COOKED)*ease(f, 28, 40)

    def extent(f):
        return ease(f, 28, 42)-ease(f, 43, 64)

    def top(f):
        return level(f)+.31*extent(f)

    grains, _ = bed(pan, level, CREAMY)
    _furrow(grains)
    pan_steam(pan, warming=False)
    pool = wash(pan, 'Loosening stock', STOCK, top, extent)
    simmer(pool, gentle=False)
    ladle_stock(source, (10.33, 0, 11.46), top, repeats=1, initial_ml=1040-2*DOSE)
    blade = wooden_turner(pan)
    cam = camera((0, 0, 6), 56)
    for f in FRAMES:
        up = ease(f, 18, 22)-ease(f, 51, 55)+ease(f, 72, 76)
        out = ease(f, 22, 30)-ease(f, 44, 51)+ease(f, 76, 84)
        y = 4.45-8.9*ease(f, 1, 19)+8.9*ease(f, 27, 44)-8.9*ease(f, 55, 73)
        key(blade, f, (28*out, y, level(f)-.48+4.96*up), (-.18, .16, 0))
        close = ease(f, 47, 76)
        frame_camera(cam, f, (13*close, 0, 6.5-2.32*close), 58-19*close, 53 if view == 'main' else 69)


def rest(view):
    pan = grain_pot(-14)
    trivet(14)
    bed(pan, REST, CREAMY)
    pan_steam(pan, warming=False)
    cam = camera((0, 0, 5), 63)
    for f in FRAMES:
        up = 3.78*(ease(f, 4, 18)-ease(f, 43, 58))
        key(pan, f, (-14+28*ease(f, 15, 47), 0, up))
        settle = ease(f, 43, 98)
        frame_camera(cam, f, (2+12*settle, 0, 4.15), 63-14*settle, 48 if view == 'main' else 65)
