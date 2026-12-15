"""Transfer strained vegetables, curds, whole yolks, meal and sliced greens in sequence."""

from math import atan, pi, sqrt

import bpy
from mathutils import Vector

from assets.cookware.mixing_bowl import BOWL_INNER, mixing_bowl
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.cookware.serving_bowl import INTERIOR, porcelain
from assets.cookware.strainer import wire_height
from assets.ingredients.custard import raw_egg
from assets.ingredients.fritter_ingredients import PORTIONS, heap
from assets.ingredients.minced_scallion import ring
from assets.utensils.transfer import grain_scoop
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.liquids import horizontal_cut
from operations.crostini import frame_camera
from operations.drain_squash import COUNT, drained_shreds, screen
from operations.fritter_prep import grated_roots
from operations.grain_stream import grain_stream
from operations.pour import flow, tip
from operations.slide import _on_slope
from operations.spice_flight import sprinkle


# Source lips travel in the same frame as the flow origins; only the
# receiving solids move with the subsequent stir.
def _source(label, color, lip, start, end, *, height, large=False, offset=-32):
    dish, profile = (porcelain(0), INTERIOR) if large else (mixing_bowl(), BOWL_INNER)
    radius, rim = profile[-1]
    liquid = horizontal_cut(label, [(0, profile[0][1]), *profile, (0, rim)], color, dish)
    angles = tip(dish, liquid, profile, lip, atan((rim-height)/radius), start, end,
                 approach=max(1, start-8), retreat=(end+2, end+10), offset=offset)
    return dish, angles


def _mound(parent, kind, xy, interval):
    x, y = xy
    portion = heap(parent, kind)
    portion.location = (x, y, FLOOR)
    if interval:
        start, end = interval
        _, color, pale, dark, _, _, height = PORTIONS[kind]
        lip = x-3.54, y, 12.22
        large = kind in ('curds', 'bran')
        source, angles = _source(kind.capitalize()+' measure', color, lip, start, end, large=large,
                                 height=4.33 if large else 2.19 if kind == 'semolina' else 3.43,
                                 offset=-1.24 if kind == 'curds' else -34)
        if kind == 'curds':
            tray = group('Withdraw empty curd bowl')
            source.parent = tray
            key(tray, end+2, (0, 0, 0))
            key(tray, end+12, (-57, -42, 0))

        def level(f):
            return FLOOR+height*ease(f, start+6, end+6)**.42

        grain_stream(kind.capitalize()+' cascade', (pale, dark, color), lip, 3.54, level,
                     angles, pulses=kind == 'curds')
        for f in range(start+6, end+7):
            growth = ease(f, start+6, end+6)
            scale_at(portion, f, (growth**.29, growth**.29, growth**.42))
    return portion


def _eggs(parent, count, interval):
    # The whites and their yolks share the same moving low point of the bowl.
    pitch = 3.82
    y, z = -4.85, 11.84
    if interval:
        start, end = interval
        base = 2.71, y, z
        shade = '#ffedb9'
        height = 1.53+.47*count
        source, angles = _source('Egg whites', shade, base, start, end, height=height, offset=48)
        carriage = group('Spread eggs')
        source.parent = carriage

        def sweep(f):
            return pitch*(count-1)*(max(0, min(1, (f-start-1)/(end-start-3)))-.5)

        def mouth(f):
            return base[0]+sweep(f), y, z

        for f in FRAMES:
            key(carriage, f, (sweep(f), 0, 0))
        flow('Pouring eggs', shade, mouth, -2.71, lambda _: FLOOR+.42, 1.46, angles, 5,
             highlight='#fff4c9', ripples=False)
    for i in range(count):
        white, yolk = raw_egg(parent)
        x = pitch*(i-(count-1)/2)
        white.location = x, y, FLOOR+.28
        white.rotation_euler.z = pi/2
        width = .64 if abs(x) > 5 else .9
        white.scale.x = width
        yolk.location = x, y, FLOOR+1.32
        if interval:
            release = round(start+1+(end-start-3)*i/(count-1))
            for f in range(start-8, release+1):
                enter = 1-ease(f, start-8, start)
                roll = ease(f, start-2, release)
                u = 3.05+3.86*(i//2)
                v = 1.85*(2*(i%2)-1)
                key(yolk, f, (mouth(f)[0]+48*enter+u*(1-roll), y+v*(1-roll),
                              z+.51-(4-height)*enter+.52*roll))
            for dt in range(1, 7):
                t = dt/6
                key(yolk, release+dt, (x+2.71*(1-t), y, z+1.03-(z+1.03-FLOOR-1.32)*t*t))
            for dt in range(8):
                u = ease(dt, 0, 7)
                key(white, release+4+dt, (x, y, FLOOR+.28*u))
                scale_at(white, release+4+dt, (width*sqrt(u), sqrt(u), u))
        yield white
        yield yolk


def _greens(parent, interval):
    if interval:
        start, end = interval
        tool = grain_scoop()
        poses = {}
        for f in FRAMES:
            arrive = ease(f, max(1, start-11), start-3)
            away = ease(f, end+1, end+10)
            p = Vector((9.95+32*(1-arrive+away), 15*(1-arrive+away), 10.96))
            a = .63*ease(f, start-6, end-3)-.47*away
            key(tool, f, p, (0, -a, 0))
            poses[f] = p, a
    for col in range(3):
        for lane in range(5):
            cut, radius = ring(1+(lane+col)%3, parent)
            x, y = 6.19+1.32*col, (lane-2)*1.31
            cut.location = (x, y, FLOOR+.167)
            if interval:
                release = round(start+(end-start-2)*col/2)+lane%3
                for f in range(1, release+1):
                    p, a = poses[f]
                    along = min(1.02+2.22*col, .44*(release-f)-radius)
                    point = _on_slope(p, a, along, y, .167)
                    key(cut, f, point, (0, -a, 0))
                for dt in range(1, 8):
                    t = dt/7
                    loc = point.lerp(Vector((x, y, FLOOR+.167)), t)
                    loc.z = point.z+(FLOOR+.167-point.z)*t*t
                    key(cut, release+dt, loc, (0, -a*(1-t), 0))
            yield cut


def _screen_pose(f):
    a = .41+1.25*ease(f, 2, 20)
    away = ease(f, 21, 31)
    lip = Vector((2.3+33*away, 16*away, 10.7))
    return _on_slope(lip, a, 5.7, 0, -4), a


def _zucchini(parent, pouring):
    if pouring:
        basket = screen()
        for f in range(1, 32):
            p, a = _screen_pose(f)
            key(basket, f, p, (0, -a, 0))
    for i, cut in enumerate(drained_shreds(parent)):
        x, y, z = cut.location
        angle = cut.rotation_euler.z
        # Travel in sheets towards the low side. The near side clears first.
        rank = (x+4.12)/8.24
        target = Vector((x*.97-1.43, y*.86, FLOOR+.13+2.96*i/COUNT))
        if pouring:
            release = round(8+12*rank)
            for f in range(1, release+1):
                pos, a = _screen_pose(f)
                slide = ease(f, 3+round(4*rank), release)
                u, v = x-(6.12+x)*slide, y*(1-.65*slide)
                h = max(z, min(4.5, wire_height((u*u+v*v)**.5)+.52))
                point = _on_slope(pos, a, u, v, h)
                key(cut, f, point, (0, -a, angle+(pi/2-angle)*slide))
            for dt in range(1, 7):
                t = dt/6
                loc = point.lerp(target, t)
                loc.z = point.z+(target.z-point.z)*t*t
                key(cut, release+dt, loc, (0, -a*(1-t), pi/2+(angle-pi/2)*t))
        else:
            cut.location = target
        yield cut


def _pinch(label, color, release, target, dose, lane):
    sprinkle(label, color, release, target, 12, dose=dose, dissolve=46)
    # Keep the two measures in separate approach lanes until over the
    # vegetables. Both leave the working area before the next utensil tips.
    holder = group(label+' approach')
    bpy.context.scene.objects[label].parent.parent = holder
    for dt, y, z in ((-12, lane, 11), (-5, 0, 0), (3, 0, 0), (13, lane, 11)):
        key(holder, release+dt, (0, y, z))


def ingredients(parent, meal, *, adding):
    if meal == 38:
        yield _mound(parent, 'curds', (-3.86, .86), (6, 18) if adding else None)
        yield from _eggs(parent, 4, (29, 46) if adding else None)
        yield _mound(parent, 'bran', (1.74, 3.98), (55, 67) if adding else None)
        yield from _greens(parent, (80, 94) if adding else None)
    elif meal == 40:
        yield from _greens(parent, (12, 29) if adding else None)
        yield from _eggs(parent, 3, (43, 61) if adding else None)
        yield _mound(parent, 'semolina', (.12, 5.16), (76, 93) if adding else None)
    else:
        yield from _zucchini(parent, adding)
        yield from _eggs(parent, 2, (34, 46) if adding else None)
        yield _mound(parent, 'chickpea', (2.42, 3.51), (55, 66) if adding else None)
        if adding:
            _pinch('Salt', '#fffef3', 77, (-1.9, -.53, 3.48), .43, -9)
            _pinch('Pepper', '#4b2a1c', 94, (-1.04, -.53, 3.36), .45, 5)


def additions(view, *, meal):
    shell = bowl()
    if meal == 40:
        list(grated_roots(shell.parent))
    list(ingredients(shell.parent, meal, adding=True))
    cam = camera((0, 0, 0), 45)
    for f in FRAMES:
        sieve = (1-ease(f, 22, 32)) if meal == 43 else 0
        zoom = ease(f, 96, 105)
        right = (ease(f, 69, 80) if meal == 38 else 1-ease(f, 29, 41) if meal == 40 else 0)*(1-zoom)
        frame_camera(cam, f, (6*right+2*sieve, 1.3*(1-zoom), 9.4+3*sieve-4.7*zoom),
                     51+8*sieve+3*right-11*zoom, 42 if view == 'main' else 56, 6)
