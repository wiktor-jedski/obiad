"""Lift the cucumbers clear of their brine, drain, halve and julienne."""

from math import cos, pi

from assets.containers.food_box import BATH, FLOOR, container
from assets.ingredients.gherkin import PITCH, RADIUS, stick
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from effects.liquids import liquid
from effects.tray_water import pool
from operations.cut import draw, spread, station


def _brine():
    tray = container(BATH, (0, 7.5, 0))
    level = pool(tray, BATH, 'Pickling brine', translucent('Brine', '#abc064', .49), 2.67)
    scale_at(level, 1, (1, 1, 1))
    scale_at(level, 13, (1, 1, .934))
    for x in (-5.1, 1.65):
        for i in range(7):
            drop = liquid(ball('Draining brine', (0, 0, 0), (.17, .17, .41), '#d9e78b', tray))
            f = 8+2*i
            dx = x+2.55*cos(4*i)
            key(drop, f, (dx, -.33, 5.85))
            key(drop, f+5, (dx, -.33, 2.91))
            for dt, size in ((-1, 0), (0, 1), (4, 1), (5, 0)):
                scale_at(drop, f+dt, (size,)*3)


def drain_and_slice(view):
    tool = station()
    _brine()
    lane = -4.25
    hit = 45
    cuts = [(hit, lane, 16)]
    for side in (-1, 1):
        row = lane+side*2.7
        first = 60 if side < 0 else 81
        cuts.extend((first+5*i, row+(i-1.5)*PITCH, 5) for i in range(4))
        for x in (-5.1, 1.65):
            half = group('Drained cucumber')
            key(half, 1, (x, 7.5, FLOOR+RADIUS), (-side*pi/2, 0, 0))
            key(half, 11, (x, 7.5, 7.35))
            key(half, 22, (x, 7.5, 7.35))
            key(half, 30, (x, lane, 6.93))
            key(half, 37, (x, lane, RADIUS))
            for f in range(hit, hit+13):
                t = ease(f, hit, hit+12)
                a = pi/2*(1-t)
                key(half, f, (x, lane+side*2.7*cos(a), RADIUS*cos(pi/2-a)), (-side*a, 0, 0))
            for j in range(5):
                cut = group('Cucumber baton', (0, (j-2)*PITCH, 0), half)
                cut['body'] = cut.name
                stick(j, cut)
                n = 4-j
                spread(cut, first+5*min(j, 3), n*(.76 if side < 0 else .54), 0,
                       fan=n*(-1 if x < 0 else 1)*.84)
    draw(tool, cuts, 4.65)
    for frame in (1, 30):
        key(tool, frame, (-50, lane-3, 5.25))
