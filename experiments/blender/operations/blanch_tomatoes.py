"""Score four tomatoes, scald, chill, remove four flaps, then dice on cut faces."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.cookware.pot import INTERIOR, POT_FLOOR, RIM, STOCK_FLOOR, stockpot
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.blanch_tomato import (
    HALF,
    HEIGHT,
    PITCH,
    cell,
    cross,
    panel,
    tomato,
)
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import translucent
from core.motion import ease, hidden_at, key, scale_at
from core.palette import WATER
from core.primitives import arc, group, tube
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid, set_level
from effects.simmer import ripple
from effects.steam import steam
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.peel import _release
from operations.pour import flow, tip
from operations.tong_carry import carry


def _bath(x, hot, level):
    wall = bowl()
    body = wall.parent
    body.location.x = x
    bath = translucent('Blanching water' if hot else 'Cold water', '#b9ebee' if hot else '#60c6ff', .27)
    plane = horizontal_cut('Hot bath' if hot else 'Cold bath', [(0, FLOOR), *wall['cavity'], (0, 6.65)], bath, body)
    surface = liquid(group('Water level', parent=body))
    for k in range(3):
        tube('Water glint', arc(9.78, k*2+.4, k*2+.98, .005), .078, '#bdebf4', surface)
        if hot:
            wisp = steam(surface, -4.4+k*2, 1.7, .07, 6.44, 2.3*k)
            for f in FRAMES:
                scale_at(wisp, f, (min(1, max(0, level(f)-1)),)*3)
    for f in FRAMES:
        h = level(f)
        set_level(plane, f, h)
        key(surface, f, (0, 0, h if h > FLOOR else -1))
    return wall, surface


PLACES = ((-4, -4), (4, -4), (-4, 4), (4, 4))


def scald(view):
    def level(f):
        return FLOOR-.03+5.52*ease(f, 33, 80)

    wall, _ = _bath(-9, True, level)
    for i, (x, y) in enumerate(PLACES):
        fruit = tomato(wall.parent)
        fruit['inside'] = wall.name
        start = 1+4*i
        for f in range(start, start+13):
            key(fruit, f, (x, y, FLOOR+8.1*(1-ease(f, start, start+12))))
    pour_hot((-5.9, 0, 19.8), level, 28, 75)
    cam = camera((0, 0, 0), 54)
    for f in FRAMES:
        wide = ease(f, 9, 26)-ease(f, 82, 98)
        frame_camera(cam, f, (-9+10*wide, 0, 5.1+8.8*wide), 43+24*wide,
                     44 if view == 'main' else 55, 4)


def pour_hot(lip, level, start, end):
    # Turn the ear handles perpendicular to the low lip of the stockpot.
    vessel = group('Scalding pot')
    pan = stockpot(0)
    pan.parent = vessel
    pan.rotation_euler.z = pi/2
    profile = [(r, z+STOCK_FLOOR-POT_FLOOR) for r, z in INTERIOR[:-1]]+[INTERIOR[-1]]
    plane = horizontal_cut('Boiling water', [(0, STOCK_FLOOR), *profile, (0, RIM)], WATER, vessel)
    angles = tip(vessel, plane, profile, lip, .61, start, end, approach=max(1, start-14),
                 retreat=(end+5, min(end+30, 105)), offset=44)
    flow('Water jet', WATER, lip, -3.1, level, 1.08, angles, 5, highlight='#b0e6f4')
    for i in range(3):
        wisp = steam(None, lip[0]+.6+i, lip[1], lip[2]-.1, 5.2, i)
        for f in (start-5, start, end-1, end+4):
            scale_at(wisp, f, (int(start <= f < end),)*3)


def chill(view):
    # The free surfaces respond to the displaced volume in each bowl.
    def count(f):
        return sum(ease(f, start, start+5) for start in (5, 31, 57, 83))

    _, hot = _bath(-14, True, lambda f: 6.41-.37*count(f))
    _, cold = _bath(14, False, lambda f: 4.93+.37*count(f-12))
    tool, _, jaws = grill_tongs('for tomatoes')
    for i, (x, y) in enumerate(PLACES):
        start = 5+i*26
        fruit = tomato()
        angle = -pi/4 if x*y > 0 else pi/4
        for t in range(-4, 22):
            f = start+t
            u, h = carry(t, 16, (x-14, FLOOR), (x+14, FLOOR), 9.3)
            key(fruit, f, (u, y, h))
            lift = 7.91*(1-ease(t, -4, -1)+ease(t, 17, 21))
            opening = 1-ease(t, -1, 0)+ease(t, 16, 17)
            key(tool, f, (u, y, h+HALF+.33+lift), (-pi/2, 0, angle))
            for side, jaw in zip((-1, 1), jaws):
                key(jaw, f, rot=(0, 0, side*(.075-.025*opening)))
        ripple(hot, (x, y), start, 3.73, 7)
        ripple(cold, (x, y), start+12, 4.3, 9)
    camera((0, 0, 7.25), 62, 57 if view == 'main' else 69, 0)


def score(view):
    board()
    tool = knife()
    # Draw once across each pair; rotate the fruit, not the board, for the cross.
    for i, y in enumerate((-5, 5)):
        start = 13+48*i
        for f in (start, start+24):
            for k, x, z in ((-10, -3.1, 7.3), (-4, -2.12, 5.01), (3, .92, 4.81), (10, 1.13, 7.3)):
                key(tool, f+k, (x, y, z))
        for x in (-5, 5):
            whole = tomato(scored=False)
            key(whole, start+8, (x, y, 0), (0, 0, 0))
            key(whole, start+16, (x, y, 0), (0, 0, pi/2))
            for k in range(2):
                line = cross(whole, 1-k)
                hidden_at(line, start+24*k, True)
                hidden_at(line, start+24*k+1, False)
    key(tool, 105, (1, 9.1, 5.85))
    camera((.5, 0, 3.2), 47, 45 if view == 'main' else 59, 5)


def peel(view):
    board()
    for i, (x, y) in enumerate(((-5, -5), (5, -5), (-5, 5), (5, 5))):
        whole = tomato(peeled=True)
        whole.location = x, y, 0
        for k in range(4):
            sheet, uv, surface = panel(whole, k, x/5)
            _release(sheet, uv, 2+22*i+4*k, 23, surface)
    camera((0, 0, 2.8), 38, 48 if view == 'main' else 62, 3)


def dice(view):
    board()
    tool = knife()
    camera((0, 0, 5.2), 58 if view == 'main' else 68, 32 if view == 'main' else 45, 24)
    for bank in (-1, 1):
        hit = 7 if bank < 0 else 15
        center = bank*5.88
        stroke(tool, hit, (1.34, center), 0, 1.53, 6.1, 8)
        for lane in (-1, 1):
            x = lane*3.86
            fruit = tomato(peeled=True)
            fruit.location = x, center, 0
            for child in fruit.children:
                hidden_at(child, hit-1, False)
                hidden_at(child, hit, True)
            for side in (-1, 1):
                y = center+side*2.94
                half = group('Cut tomato')
                for f in range(hit, hit+10):
                    t = ease(f, hit, hit+9)
                    a = -side*pi/2*(1-t)
                    key(half, f, (x, center+side*2.94*cos(a), HALF*abs(sin(a))), (a, 0, 0))
                for row in range(3):
                    for col in range(3):
                        piece = cell(half, row, col)
                        hidden_at(piece, hit-1, True)
                        hidden_at(piece, hit, False)
                        cut = 27+4*(round((y+8.82)/5.88)*2+min(row, 1))
                        key(piece, cut, (0, 0, 0))
                        dy = .215*(row-1)
                        key(piece, cut+4, (0, dy, 0))
                        outside = (1-lane)*(col == 0)+(1+lane)*(col == 2)
                        cut = 64+5*((bank > 0)*4+(lane > 0)*2+int(not outside))
                        key(piece, cut, (0, dy, 0))
                        key(piece, cut+6, (lane*3.1+(col-1)*1.64+.57*sin(3*row+col), dy, 0),
                            (0, 0, .058*sin(row+col)))
    for k in range(8):
        stroke(tool, 27+4*k, (-.36, -8.82+5.88*(k//2)+(k%2-.5)*HEIGHT/3), 0, 1.4, 4.52, 4)
    for k in range(8):
        side = -1 if k < 4 else 1
        x = (-1 if k%4 < 2 else 1)*(3.86+(.5-k%2)*PITCH)
        stroke(tool, 64+5*k, (x, side*5.88), side*pi/2, 1.66, 4.53, 5)
    key(tool, 105, (4, 6, 5.2), (0, 0, .18))
