"""Remove the paper, halve a single onion and chop both halves side by side."""

from math import cos, pi, sin
from random import Random

from assets.cookware.board import board
from assets.ingredients.board_cuts import MOON_PITCH, onion_half_moon
from assets.ingredients.onion_grid import COUNT, PITCH, onion_grid
from assets.ingredients.peels import ONION_R, onion
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.cut import draw, spread
from operations.peel import peel_onion_skin

CENTER = -1.95
LANE = 3.24
HALVE = 39
FIRST = 60
PERIOD = 8


def _peel(peeled):
    bulb = onion(-8.1, LANE)
    if not peeled:
        skins = group('Onion papers', bulb.location)
        peel_onion_skin(skins, start=2, stagger=2, duration=12)
        key(skins, 29, skins.location)
        key(skins, 43, (-34, LANE, 0))
    key(bulb, 1 if peeled else 26, bulb.location)
    if not peeled:
        key(bulb, 29, (-5.1, LANE, 2.5))
    key(bulb, 32, (CENTER, LANE, 0))
    for obj in bulb.children:
        hidden_at(obj, HALVE-1, False)
        hidden_at(obj, HALVE, True)


def _roll(half, side, x):
    # Roll away from the seam with the cut face down. Don't close the gap
    # between the halves until there's a full bulb width between the lanes.
    for f in range(HALVE, FIRST-4):
        t = ease(f, HALVE, HALVE+10)
        a = -side*pi/2*(1-t)
        reach = ease(f, HALVE+10, FIRST-5)
        y = LANE+side*ONION_R*cos(a)*(1-reach)
        key(half, f, (CENTER+(x-CENTER)*t, y, ONION_R*abs(sin(a))), (a, 0, 0))


def _scatter(half, side):
    rng = Random(158+side)
    for row, col, layer, piece in onion_grid(half):
        hit = FIRST+PERIOD*min(row, COUNT-2)
        hidden_at(piece, HALVE-1, True)
        hidden_at(piece, HALVE, False)
        x, y, z = piece.location
        # Open each row towards the cook. The upper tier drops only
        # after the dice underneath have slipped forward clear of it.
        dx = side*2.98+(col-2.5)*.98+rng.uniform(-.24, .24)
        stagger = .26*sin(col*2.67+side)+rng.uniform(-.14, .14)
        dy = -10.16+row*3.54+layer*1.78+stagger-LANE-y
        turn = rng.uniform(-.44, .44)
        for f in range(hit, hit+11):
            move = ease(f, hit, hit+8)
            fall = ease(f, hit+6, hit+10)
            key(piece, f, (x+dx*move, y+dy*move, z*(1-fall)), (0, 0, turn*fall))


def _halve(view, peeled, *, dice):
    pitch, count = (PITCH, COUNT) if dice else (MOON_PITCH, 5)
    board()
    _peel(peeled)
    tool = knife()
    cuts = [(HALVE, LANE, 10)]
    cuts.extend((FIRST+PERIOD*i, LANE+(i+1-count/2)*pitch, PERIOD) for i in range(count-1))
    draw(tool, cuts, 7.6, initial_chops=len(cuts) if dice else 1)
    if not peeled:
        key(tool, 1, (36, LANE, 7.8))
        key(tool, 26, (36, LANE, 7.8))
    camera((0, 0, 2.8), 46 if view == 'main' else 49, 40 if view == 'main' else 62, 6)
    for side in (-1, 1):
        half = group('Turned onion')
        _roll(half, side, CENTER+3.68*side)
        yield half, side


def peel_and_dice(view, *, peeled=False):
    for half, side in _halve(view, peeled, dice=True):
        _scatter(half, side)


def peel_and_slice(view):
    for half, side in _halve(view, False, dice=False):
        for i in range(5):
            piece = onion_half_moon(half, i)
            for child in piece.children:
                hidden_at(child, HALVE-1, True)
                hidden_at(child, HALVE, False)
            hit = FIRST+PERIOD*min(3, i)
            spread(piece, hit, (4-i)*1.95, min(.42, (4-i)*.21), fan=side*(4-i)*1.36)
