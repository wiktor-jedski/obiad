"""Carry a skillet of onions through translucent, tomato, paprika and deglazed stages."""

from math import cos, sin, tau
from random import Random

from assets.cookware.skillet import FLOOR
from assets.ingredients.dice import minced_garlic, onion_dice
from core.materials import tint, translucent
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.liquids import liquid
from operations.cover import jug_pour
from operations.slide import slide
from operations.spice_mix import add_spoonful, sauce_pool
from operations.stir_fry import feed_board, fry_station, sweep

ONION = 1
GARLIC = 2
PASTE = 3
PAPRIKA = 4
WATER = 5
JUICE = '#aa441b'
ARC = 4.43
START = (0, 56, 49, 42, 37, 57)
FLESH = ('#fbe7d4', '#f0d396', '#efc475', '#df7535', '#ce5526', '#e88948')
SKIN = ('#ba5282', '#d2a467', '#c08e41', '#af451c', '#9d3516', '#b65629')


def fond(pan, *, searing=False, scraping=False):
    """Crust clings to the pan until the turner's working edge reaches each patch."""
    for i in range(19):
        angle = .18+.21*i
        r = 5.4+.98*sin(2.31*i)
        loc = r*sin(angle), -r*cos(angle), .652
        patch = ball('Browned bits', loc, (.42+.26*cos(i), .55, .152), '#50220c', pan,
                     (0, 0, angle))
        patch['role'] = 'soft'
        if searing:
            scale_at(patch, 6+4*i, (0,)*3)
            scale_at(patch, 16+4*i, (1,)*3)
        if scraping:
            for f in range(57, 102):
                delta = max(0, ease(f, 57, 95)*ARC-angle)
                lift = ease(delta, 0, .45)
                key(patch, f, (r*sin(angle+delta), -r*cos(angle+delta), loc[2]+.36*lift))
                scale_at(patch, f, (1-.7*lift, 1-.7*lift, 1+lift))


def aromatic_spots(garlic):
    rng = Random(31 if garlic else 215)
    circles = ((6, 8.93), (4, 3.34)) if garlic else ((17, 11.4), (13, 7.65), (8, 4.88), (2, 1.63))
    spots = [(r+rng.uniform(-.75, .75), i*tau/n+rng.uniform(-.09, .09))
             for n, r in circles for i in range(n)]
    spots.sort(key=lambda p: p[0]*cos(p[1]))
    for start in range(0, len(spots), 5):
        yield from sorted(spots[start:start+5], key=lambda p: p[0]*sin(p[1]))


def _tint(colors, stage):
    start = START[stage]
    return tint(colors[stage], [(start-4, colors[stage-1]), (90, colors[stage])])


def _alliums(pan, stage, garlic):
    first = GARLIC if garlic else ONION
    adding = stage == first
    if adding:
        poses = feed_board(pan, 12, 42, travel=10.4)
    flesh, skin = _tint(FLESH, stage), _tint(SKIN, stage)
    clove = _tint(('', '#fff4bd', '#ffec9f', '#febd65', '#ed8135', '#fab86d'), stage) if garlic else None
    for i, (radius, theta) in enumerate(aromatic_spots(garlic)):
        if garlic:
            piece = minced_garlic(pan)
            piece.active_material = clove
            piece['role'] = 'soft'
        else:
            piece = onion_dice(pan, pulp=flesh, peel=skin)
        height = .325 if garlic else .56
        turn = sin(i*31.7)*1.62
        if adding:
            row, col = divmod(i, 5)
            release = 12+(row*13+2*col if garlic else row*4+col%3)
            slide(piece, poses, release, 1.04+row*1.78, (col-2)*2.09, height, 0,
                  (radius*cos(theta), radius*sin(theta), FLOOR+height), turn)
        for f in range(START[stage]-1, 106, 2):
            moved = stage-first+ease(f, START[stage], 95)
            a = theta+ARC*moved*(.57 if radius > 9 else 1)
            wilt = min(1., moved)
            z = FLOOR+height*(1-.37*wilt)
            if stage == WATER:
                z += .24*ease(f, 22, 52)
            key(piece, f, (radius*cos(a), radius*sin(a), z), (0, 0, turn+ARC*moved))
            scale_at(piece, f, (1-.08*wilt, 1-.1*wilt, 1-.37*wilt))


def pan_sauce(view, *, stage):
    pan = fry_station(view)
    fond(pan, scraping=stage == WATER)
    _alliums(pan, stage, False)
    if stage >= GARLIC:
        _alliums(pan, stage, True)
    if stage in (PASTE, PAPRIKA):
        powder = stage == PAPRIKA
        label, color = ('Sweet paprika', '#ea4d0c') if powder else ('Tomato paste', '#981c0c')
        load = group('Stirred seasoning', parent=pan)
        load['inside'] = pan['wall']
        add_spoonful(load, label, color, 1.16, -5.13, 18, .845, 65, powder=powder)
        if powder:
            for grain in load.children:
                if grain.name.startswith('Ground spice'):
                    hidden_at(grain, 64, False)
                    hidden_at(grain, 65, True)
        for f in range(START[stage], 75):
            key(load, f, rot=(0, 0, ARC*ease(f, START[stage], 95)))
    if stage >= PASTE:
        color = '#b64718' if stage == PASTE else '#982e11'
        if stage == PAPRIKA:
            color = tint(color, [(37, '#b64718'), (89, color)])
        sauce_pool(pan, color, .698, 13.83, 43 if stage == PASTE else 0, 87 if stage == PASTE else 1)
    if stage == WATER:
        def level(f):
            return .698+.394*ease(f, 22, 52)

        jug_pour((2.3, .3, 15.4), level, start=17, end=47, contact=49.3, offset=13)
        color = translucent('Pan jus', JUICE, .49)
        sauce = liquid(cyl('Pan juices', (0, 0, 0), 14.78, 1, color, .09, pan, n=96))
        for f in FRAMES:
            depth = level(f)-.698
            key(sauce, f, (0, 0, .698+depth/2))
            scale_at(sauce, f, (1, 1, depth))
    sweep(pan, START[stage], 95, ARC, depth=.584 if stage == WATER else .67)
    sizzle(pan, 52 if stage == WATER else 2, 105, 1.1 if stage == WATER else .697)
