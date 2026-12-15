"""Warm a briny garlic base, fold in preserved vegetables and reduce over low heat."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import DIAL_INCREMENT, Heat
from assets.cookware.batter_bowl import FILL, INTERIOR, RADIUS, RIM, batter_bowl
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.anchovy import fillet
from assets.ingredients.capers import cut_bud
from assets.ingredients.dice import minced_garlic
from assets.ingredients.dried_chile import pod_ring
from assets.ingredients.olive_sections import olive
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.boil import rolling_boil
from effects.frying import pan_steam, sizzle
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer
from operations.oil import drizzle
from operations.pour import flow, tip
from operations.preheat import skillet_hob
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, stir_layer, sweep
from operations.tomato_puree import LEVEL, PUREE

FRESH = '#d53114'
REDUCED = '#bd2b12'
OIL = FLOOR+.14
FULL = 2.27
FINISH = 1.93
FIRST_TURN = 3.66
SECOND_TURN = 4.12


def _station(view, heat):
    pan = skillet()
    plate = skillet_hob(pan, heat)
    if heat in (Heat.TO_HIGH, Heat.TO_LOW):
        # The previous shot leaves the knob at medium or high, not at off.
        dial = next(child for child in plate.children_recursive if child.name == 'Heat knob')
        if heat == Heat.TO_HIGH:
            key(dial, 30, rot=(0, 0, 0))
        else:
            key(dial, 12, rot=(0, 0, -2*DIAL_INCREMENT))
    pan_steam(pan, warming=heat == Heat.TO_MEDIUM)
    camera((2.8, 4.85, 3.18), 68 if heat != Heat.MEDIUM else 73,
           38 if view == 'main' else 47, 12)
    return pan


def _stir(pan, start, end, arc, *, depth=.67, angle=0):
    sweep(pan, start, end, arc, depth=depth, angle=angle)
    # Enter from above the wide setup rather than parking the tip over the grip.
    paddle = next(child for child in pan.children if child.name == 'Wooden turner')
    key(paddle, start-20, (5.39*sin(angle), 23-5.39*cos(angle), 33.4))


def _base(pan, warming):
    pool, glints = hot_oil(pan)
    paste = group('Fish paste and garlic', parent=pan)
    paste['inside'] = pan['wall']
    for i in range(30):
        lane = i%6-2.5
        piece = fillet(paste, (0, 0, 0), crushed=True, phase=i)
        for f in (66, 79, 93) if warming else (93,):
            stir = ease(f, 66, 93)
            x = .39*sin(i)+stir*2.7*sin(i*7.1)
            y = lane*(1.46+.47*stir)+.21*cos(i*3)
            z = FLOOR+(.24-.09*stir)*(i//6)
            key(piece, f, (x, y, z), (0, 0, .13*sin(i)+stir*.47*cos(3*i)))
    # Two heaps on either side of the anchovies, with the turner's entry
    # lane between them. The outer garlic stays clear of the incoming olives.
    for i in range(32):
        row, col = divmod(i%16, 5)
        side = -1 if i < 16 else 1
        x = side*(4.84+1.23*row+.07*sin(i))
        y = (col-2)*1.3+.046*cos(3*i)
        if row == 3:
            x, y = 5.38*side, 4.19
        piece = minced_garlic(paste)
        piece['body'] = piece.name
        piece.location = (x, y, FLOOR+.325)
        piece.rotation_euler.z = 2*i
    if warming:
        drizzle((3, 0, 16.5), lambda f: FLOOR+(OIL-FLOOR)*ease(f, 19, 57),
                start=14, end=52, width=.95, travel=7, ripples=True)
        _stir(pan, 67, 93, FIRST_TURN)
        stir_layer(paste, 67, 93, FIRST_TURN)
        sizzle(pan, 42, LAST, OIL)
    else:
        paste.rotation_euler.z = FIRST_TURN
    for f in FRAMES if warming else (LAST,):
        spread = ease(f, 19, 57)**.5
        scale_at(pool, f, (spread, spread, 2))
        key(pool, f, (0, 0, OIL-.07))
        for glint in glints:
            glint.location.z = .07
            scale_at(glint, f, (spread,)*3)


def warm_garlic(view):
    _base(_station(view, Heat.TO_MEDIUM), True)


def _pour(level):
    bowl = batter_bowl()
    plane = horizontal_cut('Tomato purée', FILL, PUREE, bowl)
    lip = (-3.05, 0, 14.11)
    contact = atan((RIM-LEVEL)/RADIUS)
    angles = tip(bowl, plane, INTERIOR, lip, contact, 38, 63,
                 approach=21, retreat=(64, 80), offset=-42)
    flow('Purée stream', PUREE, lip, 3.05, level, 1.91, angles, 5, highlight='#ff9577')


def morsel(parent, i):
    """Lay olive rounds, caper halves and dry chile rings on their cut faces."""
    piece = group('Chopped condiment', parent=parent)
    piece['body'] = piece.name
    if i%6 == 1:
        cut_bud(piece)
    elif i%6 == 4:
        ring = pod_ring(piece, 3+i%5)
        ring.rotation_euler.x = pi/2
        ring.location = (0, .37, .36)
    else:
        section = (0, 1, 2, 1)[i%4]
        olive(piece, section).location.z = 1.02-.68*section
    return piece


def _places():
    # The outer rings leave a working lane for the turner. Sort the flight
    # destinations into ranks so the pieces by the board lip depart first.
    spots = [(r+.66*cos(i*2.4), (i+phase)*tau/count+.058*sin(3.3*i))
             for count, r, phase in ((15, 9.55, .27), (20, 12.96, .44)) for i in range(count)]
    spots.sort(key=lambda p: p[0]*cos(p[1]))
    for i in range(0, len(spots), 5):
        yield from sorted(spots[i:i+5], key=lambda p: p[0]*sin(p[1]))


def _seasonings(pan, level, *, adding=False, salting=False):
    if adding:
        poses = feed_board(pan, 12, 36, travel=22.8, height=11.46)
    cuts = group('Chopped condiments', parent=pan)
    cuts['inside'] = pan['wall']
    occupied = []
    for i, (radius, theta) in enumerate(_places()):
        piece = morsel(cuts, i)
        row, lane = divmod(i, 5)
        release = 12+4*row
        x, y = radius*cos(theta), radius*sin(theta)
        turn = .45*sin(i)
        if adding:
            slide(piece, poses, release, 1.22+1.91*row, (lane-2)*1.94, .012, 0,
                  (x, y, OIL), turn, 1.01)
        # The inner cuts wash in toward the centre as the purée fills the pan.
        drift = .29*(1+cos(2*theta+.4)) if radius < 11 else 0
        for f in range(release+11 if adding else 1, LAST+1):
            rise = max(OIL, level(f)-.26-.09*cos(i))
            first = ease(f, 71, 95) if adding else 1
            second = 0 if adding else ease(f, 62, 92) if salting else 1
            angle = FIRST_TURN*first+SECOND_TURN*second
            a = theta+angle*(.53 if radius > 11 else 1)
            r = radius*(1-drift*(ease(f, 61, 81) if adding else 1))
            x, y = r*cos(a), r*sin(a)
            if salting and f == 1:
                occupied.append((x, y, 1.03))
            key(piece, f, (x, y, rise), (0, 0, turn+angle))
    return occupied


def _sauce(pan, level, color, *, adding=False):
    sauce = liquid(cyl('Olive tomato sauce', (0, 0, 0), 1, 1, color, .054, pan, n=96))
    surface = group('Sauce surface', parent=pan)
    for i in range(5):
        a = i*tau/5+.14
        liquid(tube('Red sauce glint', arc(14.03, a, a+.33, .02), .086, '#ff864f', surface))
    for f in FRAMES:
        z = level(f)
        spread = ease(f, 43, 62)**.5 if adding else 1
        radius = 15.58*spread
        key(sauce, f, (0, 0, (z+FLOOR)/2))
        scale_at(sauce, f, (radius, radius, z-FLOOR))
        key(surface, f, (0, 0, z))
        scale_at(surface, f, (spread,)*3)
    return surface


def mix_sauce(view):
    pan = _station(view, Heat.MEDIUM)
    _base(pan, False)

    def level(f):
        return OIL+(FULL-OIL)*ease(f, 43, 68)

    _seasonings(pan, level, adding=True)
    _pour(level)
    _sauce(pan, level, tint(PUREE, [(66, PUREE), (98, FRESH)]), adding=True)
    _stir(pan, 71, 95, FIRST_TURN, depth=1.36)


def salt_sauce(view):
    pan = _station(view, Heat.TO_HIGH)
    surface = _sauce(pan, lambda _: FULL, FRESH)
    occupied = _seasonings(pan, lambda _: FULL, salting=True)
    shake(pan, occupied, pepper=False, level=FULL, first=21, duration=15)
    _stir(pan, 62, 92, SECOND_TURN, depth=FULL-.36, angle=FIRST_TURN)
    rolling_boil(surface, 64, LAST, color='#f58a4c')


def simmer_sauce(view):
    pan = _station(view, Heat.TO_LOW)

    def level(f):
        return FULL-(FULL-FINISH)*ease(f, 24, LAST)

    _seasonings(pan, level)
    surface = _sauce(pan, level, tint(FRESH, [(24, FRESH), (98, REDUCED)]))
    rolling_boil(surface, 1, 31, color='#f58a4c')
    simmer(surface, gentle=True)
