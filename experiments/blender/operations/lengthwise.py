"""Stage mirrored food halves at blade contact, then turn them onto the cut face."""

from math import cos, hypot, pi, sin

from assets.ingredients.boiled_egg import RADIUS, egg_quarter
from assets.ingredients.potato import BOILER, half_potato
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw, station


def halve_potatoes(view):
    tool = station()
    lanes = ((17, -8.55, 26), (49, 0, 26), (81, 8.55, 26))
    draw(tool, lanes, 5.66)
    for row, (hit, lane, _) in enumerate(lanes):
        for column, x in enumerate((-5.28, .71)):
            for side in (-1, 1):
                half = half_potato(loc=(x, lane, 0))
                for frame in range(hit, hit+18):
                    # Turn the flat section toward the viewer, rolling on the rounded jacket.
                    t = ease(frame, hit+2, hit+17)
                    angle = .32*t
                    dx = (-1 if not column else 1)*t*(2.15+.35*row)
                    dy = side*.22*ease(frame, hit, hit+5)
                    center = BOILER.radius*cos(angle)
                    height = hypot(center, BOILER.length*.5*sin(angle))
                    pos = (x+dx, lane+dy, height-center)
                    key(half, frame, pos, (-angle, 0, pi if side < 0 else 0))


def quarter_eggs(view):
    tool = station()
    hits = []
    for row, first in ((-5.31, 10), (5.31, 55)):
        hits.append((first, row, 19))
        for side in (-1, 1):
            lane = row+side*2.59
            hit = first+(20 if side < 0 else 33)
            hits.append((hit, lane, 14))
            for x in (-5.34, 1.03):
                half = group('Egg half')
                for f in range(first, first+16):
                    roll = ease(f, first+2, first+15)
                    a = side*(pi/2)*(1-roll)
                    y = row+side*(.015+.21*ease(f, first, first+4)+2.365*sin(roll*pi/2))
                    key(half, f, (x, y, RADIUS*abs(sin(a))), (-a, 0, 0))
                for direction in (-1, 1):
                    wedge = egg_quarter(half)
                    wedge['body'] = wedge.name
                    # Slide one quarter aside before rolling both onto their curved backs.
                    offset = -pi/2 if direction < 0 else 0
                    for f in range(hit, hit+18):
                        slide = ease(f, hit+1, hit+9)
                        turn = .75*pi*ease(f, hit+8, hit+17)
                        dx = 6.36*direction*slide if direction*x > 0 else 0
                        dy = direction*(.018+.21*ease(f, hit, hit+4))*(1-slide)
                        z = 2.212*sin(min(turn, pi/2))
                        key(wedge, f, (dx, dy, z), (0, offset+direction*turn, pi/2))
    draw(tool, hits, 5.26)
