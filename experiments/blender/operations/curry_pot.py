"""Scrape two skillet batches into the wide rice pot, fold in and warm through."""

from math import cos, sin, sqrt
from random import Random

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import dutch_oven
from assets.cookware.skillet import skillet
from assets.cookware.trivet import trivet
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.grain_motion import stir_grains
from effects.steam import steam
from operations.crostini import frame_camera
from operations.curry_skillet import chicken, fond, vegetables
from operations.preheat import skillet_hob
from operations.sieve_rice import golden_rice, rice_height
from operations.skillet_spill import spill
from operations.stir_fry import sweep


def _landings(pieces, *, greens):
    # Lay the first batch over the left bank; leave the opposite side for the second.
    order = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
    slots = []
    for i in range(len(order)):
        a = i*2.399963
        r = 10.74*sqrt((i+.5)/len(order))
        x = .66*r*cos(a)+(4.87 if greens else -4.87)
        y = r*sin(a)
        slots.append((x, y))
    positions = [None]*len(pieces)
    for i, (x, y) in zip(order, sorted(slots), strict=True):
        if pieces[i].get('rolls'):
            offset = .37+.46*sin(i*1.72)
        else:
            offset = .41 if pieces[i].name.startswith('Onion dice') else -.08
        positions[i] = Vector((x, y, rice_height(sqrt(x*x+y*y))+offset))
    return positions


def _fold(pieces, starts, *, heat):
    # Mix the ingredients across the full disk, not in index order on a spiral.
    rng = Random(3418)
    slots = list(range(len(pieces)))
    rng.shuffle(slots)
    for i, (piece, p) in enumerate(zip(pieces, starts, strict=True)):
        slot = slots[i]
        r = 12.26*sqrt((slot+.5)/len(slots))
        a = slot*2.399963+rng.uniform(-.024, .024)
        u, v = r*cos(a), r*sin(a)
        offset = .32 if piece.name.startswith('Onion dice') else -.16
        if piece.get('rolls'):
            offset = .1+.41*sin(i*1.72)
        initial = p.z-rice_height(p.xy.length)
        for f in range(1, 106, 2) if heat else range(63, 106, 2):
            t = 1 if heat else ease(f, 67, 100)
            warm = ease(f, 21, 95) if heat else 0
            angle = (4.72-.19*r)*t+(5.93-.21*r)*warm
            x = p.x+(u-p.x)*t
            y = p.y+(v-p.y)*t
            z = rice_height(sqrt(x*x+y*y))+initial+(offset-initial)*t
            z += .25*sin(i*.65)*sin(3.14*t)
            key(piece, f, (x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle), z),
                (0, 0, .56*sin(i)+angle))


def transfer(view, *, greens=False):
    pot = dutch_oven()
    trivet()
    _, grains, _ = golden_rice(pot)
    pan = skillet()
    origin = (39, 0, 0)
    pan.location = origin
    skillet_hob(pan, Heat.MEDIUM)
    meat = chicken()
    left = _landings(meat, greens=False)
    if greens:
        fond(pan)
        for piece, pos in zip(meat, left, strict=True):
            piece.location = pos
        parts = vegetables()
        right = _landings(parts, greens=True)
        spill(pan, parts, right, origin, (7, 0, 13.41), 19, 50, oil=True)
        _fold(meat+parts, left+right, heat=False)
        stir_grains(grains, 67, 100)
        sweep(pot, 67, 99, 4.65, depth=2.24)
        paddle = next(o for o in pot.children if o.name.startswith('Wooden turner'))
        key(paddle, 46, (0, 40, 62))
    else:
        spill(pan, meat, left, origin, (1.42, 0, 13.41), 30, 79, oil=True, scrape=True)
    cam = camera((0, 0, 0), 85)
    for f in FRAMES:
        reach = ease(f, 2, 20 if greens else 30)
        leave = ease(f, 52 if greens else 81, 76 if greens else 104)
        focus = leave if greens else 0
        x = 19-9*(reach-leave)
        z = 7+12*(reach-leave)
        frame_camera(cam, f, (x, 4, z), 86+17*(reach-leave),
                     (43-8*(reach-leave)+9*focus) if view == 'main' else 56, 13)


def reheat(view):
    pot = dutch_oven()
    skillet_hob(pot, Heat.TO_MEDIUM)
    _, grains, _ = golden_rice(pot)
    meat = chicken()
    green = vegetables()
    _fold(meat+green, _landings(meat, greens=False)+_landings(green, greens=True), heat=True)
    stir_grains(grains, 21, 95, turns=1.28)
    sweep(pot, 21, 94, 6.32, depth=2.24)
    paddle = next(o for o in pot.children if o.name.startswith('Wooden turner'))
    key(paddle, 1, (0, 40, 43))
    for i, x in enumerate((-8.3, -4.22, -.31, 4.1, 8.32)):
        plume = steam(pot, x, 5, 4.35, 9.4+sin(i)*1.6, i)
        scale_at(plume, 29+i*6, (0,)*3)
        scale_at(plume, 75+i*5, (1,)*3)
    cam = camera((0, 0, 0), 68)
    for f in FRAMES:
        close = ease(f, 54, 95)
        frame_camera(cam, f, (4-2*close, -2.7, 5.2), 75-7*close,
                     47+7*close if view == 'main' else 64, 9)
