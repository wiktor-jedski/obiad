"""Tip minced meat into a skillet, then break the clumps apart with a wooden turner."""

from math import atan2, cos, hypot, sin, sqrt
from random import Random

from assets.ingredients.dice import minced_garlic
from assets.ingredients.mince import crumble
from core.motion import ease, key
from effects.frying import sizzle
from operations.slide import slide
from operations.stir_fry import feed_board, sweep


def _spots(radius, count):
    rng = Random(2471)
    spots = []
    for i in range(count):
        r = radius*sqrt((i+.5)/count)
        # Compensate for the faster sweep near the hub so the cooked
        # pieces don't collect into radial spokes.
        a = i*2.399963+4.7*.38*(r/radius)**2+rng.uniform(-.35, .35)/r
        spots.append((r*cos(a), r*sin(a), rng.uniform(-3, 3)))
    spots.sort()
    layers = (count+47)//48
    for i in range(0, count, 6*layers):
        spots[i:i+6*layers] = sorted(spots[i:i+6*layers], key=lambda p: p[1])
    return spots, layers


def _load(pan, floor, radius, count, garlic, timing=None):
    spots, layers = _spots(radius, count)
    if timing:
        start, end = timing
        first = start+10
        last = start+round(.38*(end-start))
        stir = last+12
        poses = feed_board(pan, first, last, approach=start, travel=10)
    pieces = []
    for i, (x, y, angle) in enumerate(spots):
        row, lane = divmod(i//layers, 6)
        level = i%layers
        is_garlic = (i+1)*garlic//count != i*garlic//count
        dz = .325 if is_garlic else .59
        a = atan2(y, x)
        r = hypot(x, y)
        arc = 4.7*(1-.38*(r/radius)**2)
        target = (r*cos(a+arc), r*sin(a+arc), floor+dz)
        if is_garlic:
            piece = minced_garlic(pan)
            piece['role'] = 'soft'
        else:
            brown = (last+2*(i%5), end-3*(i%4)) if timing else None
            piece = crumble(pan, target, i, brown=brown)
        pieces.append(piece)
        if not timing:
            piece.location = target
            piece.rotation_euler.z = angle+arc
            continue
        release = first+round((last-first-2)*row/7)+lane%2+round(level/layers)
        clump_x, clump_y = (row-3.5)*1.59, (lane-2.5)*1.65
        z = floor+dz+level*1.03
        slide(piece, poses, release, .99+row*1.76, clump_y, dz+level*1.04,
              0, (clump_x, clump_y, z), angle, clearance=1.02)
        for f in range(stir, end+1, 2):
            loose = ease(f, stir+(i%6), end-7)
            turn = arc*ease(f, stir, end)
            u, v = clump_x+(x-clump_x)*loose, clump_y+(y-clump_y)*loose
            key(piece, f, (u*cos(turn)-v*sin(turn), u*sin(turn)+v*cos(turn),
                           floor+dz+level*1.03*(1-loose)), (0, 0, angle+turn))
        key(piece, end, target, (0, 0, angle+arc))
    return pieces


def fry(pan, *, start=1, end=98, floor=.55, radius=12, count=240, garlic=0):
    """Tip and stir a batch. Optional minced garlic replaces part of the batch."""
    pieces = _load(pan, floor, radius, count, garlic, (start, end))
    sweep(pan, start+round(.38*(end-start))+12, end, 4.7, depth=floor+.17)
    sizzle(pan, start+20, end, floor+.28)
    return pieces


def bed(pan, *, floor=.55, radius=12, count=240, garlic=0):
    """Identical cooked state to the last frame of fry()."""
    return _load(pan, floor, radius, count, garlic)
