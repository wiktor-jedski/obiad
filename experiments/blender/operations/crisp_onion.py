"""Halve one onion, draw across the halves and fry separated layers in olive oil."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.board_cuts import MOON_PITCH, onion_half_moon
from assets.ingredients.onion_strip import onion_strip
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import LAST
from effects.frying import sizzle
from effects.steam import steam
from operations.cut import draw, spread, station
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.sweat_onion import _slide_board, _spoonful, _turn


def slice_onion(view, *, strips=False):
    tool = station()
    count, interval = (13, 6) if strips else (10, 8)
    # Leave a fine kerf: the two growth-ring reliefs project .018 cm in total.
    pitch = MOON_PITCH*5/count+.012
    hits = [(28+i*interval, 2.6+(i+1-count/2)*pitch, interval) for i in range(count-1)]
    draw(tool, [(9, 0, 15), *hits], 7.45)
    for side in (-1, 1):
        half = group('Split onion')
        for f in range(9, 25):
            part = ease(f, 9, 18)
            turn = ease(f, 15, 24)
            a = -side*pi/2*(1-turn)
            x = -1.6+side*3.59*part
            y = side*(.025+1.93*part)*(1-turn)+2.6*turn
            key(half, f, (x, y, pitch*count/2*abs(sin(a))), (a, 0, 0))
        for i in range(count):
            moon = onion_half_moon(half, i, count=count)
            moon.location.y = (i-(count-1)/2)*pitch
            ahead = count-1-i
            spread(moon, hits[min(i, count-2)][0], 10.1*ahead/count, min(.49, .19*ahead),
                   fan=side*6.8*ahead/count)


def _landings():
    rng = Random(257)
    for row in range(7):
        for lane in range(6):
            x = -7.46+row*2.39+rng.uniform(-.51, .51)
            y = (lane-2.5)*2.65+rng.uniform(-.39, .39)
            yield row, lane, x, y, rng.uniform(-pi, pi)


def _stir(x, y, yaw, t):
    r = hypot(x, y)
    a = atan2(y, x)-(4.67-.13*r)*t
    r += t*(1.17+.54*sin(3*y))
    return (r*cos(a), r*sin(a), FLOOR+.244), (0, 0, yaw-4.1*t)


def fried_onions(*, strips=False):
    for i, (_, _, x, y, yaw) in enumerate(_landings()):
        piece = onion_strip(i, strips=strips)
        piece.location, piece.rotation_euler = _stir(x, y, yaw, 1)
        yield piece


def fry_onion(view, *, strips=False):
    pan = skillet()
    pan.rotation_euler.z = 1.07
    skillet_hob(pan, Heat.MEDIUM)
    _spoonful(pan)
    poses = _slide_board()
    for i, (row, lane, x, y, yaw) in enumerate(_landings()):
        release = 40+row*4+lane%2
        land = release+10
        piece = onion_strip(i, strips=strips, cooking=(land, 96+i%7))
        piece['inside'], piece['role'] = pan['wall'], 'soft'
        scale_at(piece, 1, (1.14, 1, 1.29))
        scale_at(piece, land, (1.14, 1, 1.29))
        scale_at(piece, 99, (1, 1, 1))
        start = 1.11+1.87*row
        slide(piece, poses, release, start, (lane//3-.5)*5.45, .32+.59*(lane%3), pi/2,
              (x, y, FLOOR+.314), yaw, clearance=1.38)
        for f in range(land+1, LAST+1):
            pos, rot = _stir(x, y, yaw, ease(f, max(64, land), 100))
            key(piece, f, (*pos[:2], pos[2]+.07*(1-ease(f, land, 99))), rot)
    _turn()
    sizzle(pan, 50, LAST+1, .63)
    for x, y in ((-6.7, 3.2), (-2.8, 4.65), (2.12, 4.42)):
        vapor = steam(None, x, y, .94, 8.82, x)
        scale_at(vapor, 55, (0,)*3)
        scale_at(vapor, 91, (1,)*3)
    camera((-1.4, .54, 3.38), 56 if view == 'main' else 59, 44 if view == 'main' else 60)
