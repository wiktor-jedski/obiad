"""Cook a shallow pan of vegetable rice and fold in the reserved mince and juices."""

from math import cos, pi, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.rice import WHITE, rice_surface
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.cover import jug_pour
from operations.floret_fry import COOKED, DRY, FOLD_TURN, RICE_TURN, station, vegetables
from operations.preheat import skillet_hob
from operations.slide import pour_grains
from operations.stir_fry import stir_layer, sweep
from operations.stock_powder import stock_spoon
from operations.tip_mince import return_meat

WET = 3.38


def rice_bed(parent, *, pouring=False, cooking=False):
    grains = group('Rice bed', parent=parent)
    grains['role'] = 'soft'
    rice_surface(grains, 14.19, 1745, lambda r: .041*cos(r*3))
    packed = cyl('Packed rice', (0, 0, 0), 14.61, 1, WHITE, .16, grains, n=96)
    for f in FRAMES if pouring or cooking else (1,):
        growth = ease(f, 21, 46) if pouring else 1
        top = DRY if pouring else DRY+(COOKED-DRY)*ease(f, 20, 72) if cooking else COOKED
        depth = (top-FLOOR)*growth
        key(grains, f, (0, 0, FLOOR+depth))
        scale_at(grains, f, (growth**.5, growth**.5, 1))
        key(packed, f, (0, 0, -depth/2))
        scale_at(packed, f, (1, 1, depth))
    return grains


def _broth(pan, level, *, cooking=False):
    top = liquid(group('Stock surface', parent=pan))
    water = liquid(cyl('Vegetable stock', (0, 0, 0), 15.32, 1,
                       translucent('Amber broth', '#db9a36', .42), .1, pan, n=96))
    if cooking:
        simmer(top, True)
    for f in FRAMES:
        h = level(f)
        depth = max(0, h-DRY)
        key(top, f, (0, 0, h))
        scale_at(top, f, (1-ease(f, 47, 62),)*3)
        key(water, f, (0, 0, DRY+depth/2))
        scale_at(water, f, (1, 1, depth))


def _scatter(layer, displacement):
    """The falling grains displace loose dice. Fold them back into the mixture later."""
    rng = Random(107)
    for part in layer.children:
        if part.name.startswith('Divided fork'):
            continue
        x, y = part.location.xy
        dx, dy = rng.uniform(-.57, .57), rng.uniform(-.57, .57)
        for f in range(1, 106, 4):
            amount = displacement(f)
            part.location.x = x+amount*dx
            part.location.y = y+amount*dy
            for index in (0, 1):
                part.keyframe_insert('location', index=index, frame=f)


def add_rice(view):
    pan = station(view)
    hot_oil(pan)
    veg = vegetables(pan, level=lambda f: FLOOR+(DRY-FLOOR)*ease(f, 21, 46))
    _scatter(veg, lambda f: ease(f, 21, 45))
    pan_steam(pan, warming=False)
    rice_bed(pan, pouring=True)
    kernels = []
    for i in range(77):
        grain = ball('Loose rice', ((i%11-5)*1.1, (i//11-3)*1.34, DRY+.1), (.31, .14, .11), WHITE, pan)
        grain['inside'], grain['body'] = pan['wall'], grain.name
        kernels.append(grain)
    pour_grains(pan, kernels)
    scoop = next(obj for obj in pan.children if obj.name == 'Grain scoop')
    key(scoop, 54, (48, -42, 13.48))
    stock_spoon(-4, 6, DRY+.15, 41, 79)
    stock_spoon(1, -3, DRY+.15, 54, 91)

    def level(f):
        return DRY+(WET-DRY)*.5*(ease(f, 70, 83)+ease(f, 86, 100))

    _broth(pan, level)
    # The half-litre graduated jug holds 375 ml at this contact angle.
    for y, start in ((5.1, 65), (-5.1, 81)):
        jug = jug_pour((3, y, 17.4), level, start=start, end=start+13, contact=28.05,
                       offset=57, approach=start-11)
        if start == 65:
            # Clear the rear lane before the second jug reaches the pour.
            for f in range(79, 106):
                t = ease(f, 78, 89)
                key(jug, f, (3+55*t, y, 21.4-4*t), (0, -pi/2*(1-t), 0))
        vapour = steam(jug, -.8, 0, 0, 4.1, y)
        scale_at(vapour, start-7, (1,)*3)
        scale_at(vapour, start+1, (0,)*3)


def lower_lid(pan, *, remove=False):
    lid = skillet_lid()
    lid.parent = pan
    plume = steam(lid, -8.23, 5.95, 1.99, 5.1, .63)
    for f in FRAMES:
        opening = ease(f, 54, 71) if remove else 0
        lift = 1-ease(f, 1, 23)+opening
        key(lid, f, (-5*lift-63*opening**2, 0, SKILLET_SEAT+13*lift), (0, .24*lift, 0))
        scale_at(plume, f, ((1-lift)*(1-.77*ease(f, 45, 99)),)*3)
    return lid


def absorb(view):
    pan = skillet()
    skillet_hob(pan, Heat.TO_LOW)
    camera((3, 5, 5.2), 77, 39 if view == 'main' else 48, 9)
    grains = rice_bed(pan, cooking=True)
    veg = vegetables(pan, level=lambda f: DRY+(COOKED-DRY)*ease(f, 20, 72))
    _scatter(veg, lambda f: 1)
    _broth(pan, lambda f: WET-(WET-DRY)*ease(f, 19, 69), cooking=True)
    lower_lid(pan, remove=True)
    for layer in (grains, veg):
        stir_layer(layer, 75, 97, RICE_TURN)
    sweep(pan, 75, 97, RICE_TURN, depth=1.77)
    turner = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    key(turner, 56, (0, 27, 38))


def _sites():
    rng = Random(2134)
    sites = []
    for i in range(240):
        a, r = i*2.399963, 13.6*(i/240)**.5
        sites.append((r*cos(a), r*sin(a), COOKED+rng.uniform(.06, .46)))
    return sorted(sites)


def fold(view):
    pan = station(view, heat=Heat.MEDIUM_LOW)
    pan_steam(pan, warming=False)
    grains = rice_bed(pan)
    veg = vegetables(pan, level=lambda _: COOKED, rotate=RICE_TURN)
    _scatter(veg, lambda f: 1-ease(f, 61, 99))
    spots = _sites()
    # First receive the meat below the pouring rim. The turner then folds
    # it gently outwards through the grains, keeping the bright vegetables visible.
    land = [(x*.59-2.8, y*.72, z+1.04*(1-(x*x+y*y)/190)) for x, y, z in spots]
    pieces = return_meat(land)
    for piece, src, dst in zip(pieces, land, spots, strict=True):
        for f in range(61, 100, 2):
            t = ease(f, 61, 99)
            x, y, z = (a+(b-a)*t for a, b in zip(src, dst))
            a = FOLD_TURN*t
            key(piece, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z))
    for f in range(61, 100):
        a = RICE_TURN+FOLD_TURN*ease(f, 61, 99)
        for layer in (grains, veg):
            key(layer, f, rot=(0, 0, a))
    sweep(pan, 61, 99, FOLD_TURN, depth=1.86)
    turner = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    key(turner, 43, (0, 27, 38))
