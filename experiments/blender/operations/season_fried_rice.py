"""Pour loose cooked rice over the chicken, then stir in the sauces and seasoning."""

from math import cos
from random import Random

from assets.cookware.skillet import FLOOR
from assets.ingredients.fried_rice import GRAINS
from assets.ingredients.rice import rice_surface
from core.materials import mat, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, cyl, group, lathe
from core.timing import LAST
from effects.frying import sizzle
from effects.grain_motion import grain_shape
from effects.liquids import liquid
from operations.fry_chicken import SECOND_TURN, chicken_filling, rice_station
from operations.grain_pan import RAW
from operations.slide import pour_grains
from operations.spice_mix import add_spoonful, small_pour
from operations.stir_fry import stir_layer, sweep

STIR = 4.81
HEIGHT = FLOOR+2.65
BED_DEPTH = .66


def _pour_rice(pan):
    rng = Random(109)
    kernels = []
    for i in range(77):
        row, col = divmod(i, 11)
        x = (col-5)*.81+rng.uniform(-.06, .06)
        y = (row-3)*(.56+.05*col)+rng.uniform(-.08, .08)
        grain = ball('Cooked grain', (x, y, HEIGHT-.13), (.31, .144, .11), rng.choice(RAW), pan)
        grain['body'], grain['inside'] = grain.name, pan['wall']
        hidden_at(grain, 44, False)
        hidden_at(grain, 45, True)
        kernels.append(grain)
    pour_grains(pan, kernels)
    scoop = next(obj for obj in pan.children if obj.name == 'Grain scoop')
    exit_path = group('Scoop retreat', parent=pan)
    scoop.parent = exit_path
    key(exit_path, 34, (0, 0, 0))
    key(exit_path, 44, (40, 0, 0))


def _rice_layer(pan):
    rice = group('Cooked rice', parent=pan)
    rice['role'] = 'soft'
    palette = [tint(shade, [(67, plain), (97, shade)]) for plain, shade in zip(RAW, GRAINS)]
    radius = 9.16
    depth = HEIGHT-FLOOR

    def profile(r):
        return 1-.93*ease(r, 6.67, radius)

    contour = [(radius*i/32, profile(radius*i/32)) for i in range(32, -1, -1)]
    bed = lathe('Stirred rice', [(0, 0), (radius, 0), *contour], palette[0], parent=rice)
    grains = rice_surface(rice, radius-.24, 1530, lambda r: depth*profile(r)+.045*cos(3*r))
    for i, color in enumerate(palette):
        grains.data.materials[i] = color

    def spread(centres):
        centres[:, :2] *= 13.83/radius
        centres[:, 2] *= BED_DEPTH/depth

    flat = grain_shape(grains, 'Fold into chicken', spread)
    for f in range(21, 101):
        added = ease(f, 21, 43)
        mixed = ease(f, 67, 100)
        width = added**.25
        height = ease(f, 21, 22)
        pos = (-3.82*(1-added), 0, FLOOR)
        key(bed, f, pos)
        key(grains, f, pos, (0, 0, -.62*mixed))
        flat.value = mixed
        flat.keyframe_insert(data_path='value', frame=f)
        extent = width*(1+(13.83/radius-1)*mixed)
        scale_at(bed, f, (extent, extent, height*(depth+(BED_DEPTH-depth)*mixed)))
        scale_at(grains, f, (width, width, height))
    stir_layer(rice, 67, 100, STIR)
    return rice


def _sauces(rice):
    for name, shade, y, start in (('Tomato sauce', '#d53212', 5.31, 36),
                                  ('Fish sauce', '#854011', -5.31, 48)):
        x = -2.66
        small_pour(name, shade, (x-2.42, y, 11.46), lambda f: HEIGHT+.11,
                   start, start+13, height=1.38, width=.79)
        pool = liquid(cyl(name+' pool', (x, y, HEIGHT), 1.73, .37, shade, .14, rice))
        for f in range(start, 90):
            t = ease(f, start+5, start+18)**.5
            spread = ease(f, 67, 89)
            key(pool, f, (x, y, HEIGHT-2.23*spread), (0, 0, -spread))
            scale_at(pool, f, (t*(1+.9*spread), t*(1-.5*spread), t*(1-spread)))


def finish_fried_rice(view):
    pan = rice_station(view)
    aromatics, meat, veggies = chicken_filling(pan)
    _pour_rice(pan)
    rice = _rice_layer(pan)
    _sauces(rice)
    for name, shade, y, release in (('Salt', '#fffdf5', 5.31, 45), ('Pepper', '#413129', -5.31, 54)):
        heap = add_spoonful(rice, name, shade, 2.66, y, release, HEIGHT+.23, 86, powder=True)
        if name == 'Salt':
            # A level spoon beside a heaped spoon of pepper.
            heap.data.materials[1] = mat('#ede7d7')
            for v in heap.data.vertices:
                if v.co.z > 0:
                    v.co.z *= .13
    for layer, speed in ((aromatics, .7), (meat, 1), (veggies, .83)):
        yaw = layer.rotation_euler.z
        for f in range(67, 101):
            t = ease(f, 67, 100)
            key(layer, f, (0, 0, BED_DEPTH*t**.44), (0, 0, yaw+speed*STIR*t))
    sweep(pan, 67, 100, STIR, angle=SECOND_TURN, depth=.83)
    sizzle(pan, 1, LAST, FLOOR+.13)
