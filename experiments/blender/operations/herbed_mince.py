"""Season hot mince, add a board of spinach and stir the leaves down."""

from math import cos, sin
from random import Random

from assets.ingredients.baby_spinach import ribbons
from assets.ingredients.seasoning import seasoning_flake
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import mat
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, group
from operations.mince_base import deep_pan, mince_layer
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep

TURN = 4.65


def _spoon_x(f):
    return -4.8+.58*(f-74)


def _herbs(parent, *, adding):
    colors = ('#a9b355', '#768d36', '#83943b', '#a8ab42')
    seasoning = group('Herbes de Provence', parent=parent)
    seasoning['role'] = 'soft'
    if adding:
        spoon = tasting_spoon()
        mound = ball('Dried herbs', (0, 0, -.01), (1.55, 1.53, .59), colors[1], spoon)
        mound['role'] = 'soft'
        for f in range(58, 106):
            tilt = 1.25*ease(f, 67, 75)+.86*ease(f, 75, 88)-2.11*ease(f, 90, 103)
            x = _spoon_x(f)-32*(1-ease(f, 58, 72))+28*ease(f, 90, 105)
            key(spoon, f, (x, 2, 11), (tilt, 0, 0))
            scale_at(mound, f, (1-ease(f, 73, 89),)*3)
    rng = Random(91)
    for i in range(64):
        start = 74+i//4
        x = _spoon_x(start)+.59*((i%4)-1.5)
        y = 1.82-rng.uniform(.75, 4.1)
        end = (x+.95, y, 1.68+.12*sin(i))
        flake = seasoning_flake(seasoning, end, i)
        flake.active_material = mat(colors[i%4])
        if adding:
            hidden_at(flake, start-1, True)
            hidden_at(flake, start, False)
            for dt in range(10):
                t = dt/9
                key(flake, start+dt, (x+.95*t, 1.8+(y-1.8)*t, 9.6+(end[2]-9.6)*t*t))
    return seasoning


def season_mince(view):
    pan = deep_pan()
    mince_layer(pan)
    occupied = []
    for first, pepper in ((14, False), (44, True)):
        holder = group('Season meat', parent=pan)
        holder['wall'] = pan['wall']
        # Clear the deeper rim with the upright heel, keeping the landing in pan space.
        holder.location.z = 1.8
        shake(holder, occupied, pepper=pepper, level=1.69, first=first, duration=13,
              surface=lambda x, y: .02)
        jar = next(obj for obj in holder.children if obj.type == 'EMPTY')
        for f in (first-23, first+41):
            key(jar, f, (41, -11 if pepper else 11, 13.32))
    _herbs(pan, adding=True)
    camera((0, .54, 4.8), 63, 41 if view == 'main' else 55)


def wilted(pan, *, adding=False):
    base = group('Seasoned mince', parent=pan)
    _, *meat = mince_layer(base)
    greens = []
    _herbs(base, adding=False)
    if adding:
        poses = feed_board(None, 12, 42, travel=10.4)
        stir_layer(base, 54, 97, TURN)
        sweep(pan, 54, 97, TURN, depth=.85)
    else:
        base.rotation_euler.z = TURN
    rng = Random(428)
    for i in range(120):
        row, col = divmod(i//4, 5)
        level = i%4
        x, y = 2.71*(row-2.5)+rng.uniform(-1, 1), 3.37*(col-2)+rng.uniform(-1, 1)
        release = 12+row*5+col%3+level
        z = 1.78+.67*level
        bundle = ribbons(pan, i, adding=adding)
        greens.append(bundle)
        if adding:
            slide(bundle, poses, release, 1.28+row*2.35, (col-2)*2.02, .69*level, 0,
                  (x, y, z), i%6, clearance=1.62)
        for f in range(54, 104, 2) if adding else (103,):
            mix = ease(f, 54, 97)
            wilt = ease(f, 54+level*3, 103)
            angle = TURN*(1-.003*(x*x+y*y))*mix
            u = 1+.09*mix
            key(bundle, f, (u*(x*cos(angle)-y*sin(angle)), u*(x*sin(angle)+y*cos(angle)),
                            z+(1.46+.085*level-z)*wilt), (0, 0, i%6+angle))
            scale_at(bundle, f, (1-.24*wilt, 1-.34*wilt, 1-.54*wilt))

    return meat, greens


def wilt_spinach(view):
    pan = deep_pan()
    wilted(pan, adding=True)
    camera((0, .54, 4.9), 63, 42 if view == 'main' else 57)
