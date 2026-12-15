"""Fine board work: chopping, slicing and cutting narrow vegetable strips."""

from math import cos, pi, sin
from random import Random

from assets.ingredients.aromatic_cuts import (
    MINCE_PITCH,
    SCALLION_LENGTH,
    STICK_WIDTH,
    matchstick,
    minced,
    scallion,
)
from assets.ingredients.board_cuts import MOON_PITCH, onion_half_moon
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw, spread, station


def mince(view, *, garlic_only=False):
    tool = station()
    rows = 9
    strikes = [(12+i*11, (i+1)*MINCE_PITCH, 11) for i in range(rows-1)]
    draw(tool, strikes, 3.9, initial_chops=len(strikes))
    rng = Random(491)
    lanes = (-4.2, .28) if garlic_only else (-6.88, -3.4, .08, 3.94)
    center = .5 if garlic_only else 1.42
    for lane, x in enumerate(lanes):
        ginger = lane == 3
        columns = 5 if ginger else 6
        for i in range(rows):
            y = MINCE_PITCH*(i+.5)
            hit = strikes[min(i, rows-2)][0]
            for j in range(columns):
                piece = minced((x, y, 0), i, rows, j, columns, ginger=ginger)
                # Clear the blade before tumbling onto the freshly cut faces.
                offset = (j-(columns-1)/2)*.39 + (lane-center)*2.65
                dx = offset+.39*sin(i*1.74+lane)+rng.uniform(-.08, .08)
                dy = (rows-i-1)*1.13+rng.uniform(-.08, .08)
                for f in range(hit, hit+9):
                    move = ease(f, hit, hit+7)
                    tilt = pi/2*ease(f, hit+3, hit+8)
                    key(piece, f, (x+dx*move, y-dy*move, .22*sin(tilt)), (tilt, 0, 0))


def slice_onion(view):
    tool = station()
    half = group('Onion half', (2.9, 2.45, 0))
    count = 12
    pitch = MOON_PITCH*5/count
    strikes = [(12+8*i, half.location.y+(i+1-count/2)*pitch, 8) for i in range(count-1)]
    draw(tool, strikes, 4.65)
    for i in range(count):
        piece = onion_half_moon(half, i, count=count)
        n = count-1-i
        spread(piece, strikes[min(i, count-2)][0], n*.82, min(.32, n*.21), fan=-1.24*n)


def julienne(view):
    """Slice thin planks lengthwise, keeping the orange and pale cuts apart."""
    tool = station()
    rows = 13
    strikes = [(12+7*i, (i+1)*STICK_WIDTH, 7) for i in range(rows-1)]
    draw(tool, strikes, 2.8)
    for lane, x in enumerate((-6.8, -3.2, .5, 4.1)):
        for i in range(rows):
            y = STICK_WIDTH*(i+.5)
            piece = group('Root plank strip', (x, y, 0))
            length = 3.34-.72*((i-6)/6)**2+.09*cos(i*.54+lane)
            heart = '#ff9929' if lane < 2 else '#e2f2c1'
            matchstick(piece, length, carrot=lane < 2, material=heart if abs(i-6) < 3 else None)
            hit = strikes[min(i, rows-2)][0]
            key(piece, hit, (x, y, 0), (0, 0, 0))
            n = rows-1-i
            dx = (lane-1.5)*.32*n+.21*sin(i*.88)
            key(piece, hit+7, (x+dx, y-.78*n, 0), (0, 0, .145*sin(1.38*i+lane)))


def cut_green_onions(view):
    tool = station()
    strikes = [(15+18*i, (i-1.5)*SCALLION_LENGTH, 18) for i in range(5)]
    draw(tool, strikes, 8.25)
    for lane, x in enumerate((-6.18, -3.2, -.22, 2.76)):
        for i in range(6):
            piece = group('Scallion section', (x, (i-2)*SCALLION_LENGTH, 0))
            scallion(piece, i)
            n = 5-i
            spread(piece, strikes[min(i, 4)][0], .63*n, min(.13, n*.09), fan=(lane-1.5)*n*.97)
