"""A pair in shallow oil; follow the turn with the crust and carry both to porcelain."""

from math import atan, cos, pi, sin, sqrt, tau

from mathutils import Vector

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT, Heat
from assets.cookware import plate, skillet
from assets.cookware.serving_bowl import porcelain
from assets.ingredients.croquette import RADIUS, croquette
from assets.utensils.slotted_turner import THICKNESS, slotted_turner
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import arc, lathe, tube
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.preheat import skillet_hob
from operations.tong_carry import carry

COUNTER = -(PLATE_HEIGHT+ELEMENT_Z+ELEMENT_WIRE_RADIUS)
PLATE_X = -34.2
LANES = (-3.29, 3.29)
PAN_X = -5.93
REST = skillet.FLOOR+RADIUS
LIP = LANES[0]-1.81
TURNS = (16, 61)


def _barszcz():
    bowl = porcelain(PLATE_X-16.5)
    bowl.location.y = 14.5
    bowl.location.z = COUNTER
    profile = [(0, .66), (3.68, .66), (5.97, 3.94), (5.87, 3.91), (5.62, 3.91), (0, 3.91)]
    liquid(lathe('Clear beet soup', profile, finish('Beet broth', '#ab1434', .17), parent=bowl))
    for r, a in ((4.83, .67), (5.32, 1.24), (5.4, 3.35)):
        liquid(tube('Soup glint', arc(r, a, a+.59, 3.92), .075, '#ff8583', bowl))
    steam(bowl, 1.4, 1, 3.94, 8, 3.2)


def _roll(t):
    """Three short pushes. Stop on each face to let the crumbs brown."""
    return sum(ease(t, start, start+8) for start in (0, 13, 26))/3


def _fry(f):
    # The lip touches the side of only one roll. Cross the other roll above its crown.
    turns = [_roll(f-start) for start in TURNS]
    centres = [PAN_X+lane+tau*RADIUS*(1-turn) for lane, turn in zip(LANES, turns)]
    change = ease(f, 53, 58)
    retreat = ease(f, 95, 101)
    x = centres[0]+(centres[1]-centres[0])*change+RADIUS+.011
    up = 1-ease(f, 8, 16)+ease(f, 50, 53)-ease(f, 58, 61)+retreat
    approach = 1-ease(f, 1, 11)
    lip = (x*(1-retreat)-.25*retreat+10*approach, REST+4.15*up, .91*(1-retreat)-.51*approach)
    return lip, [(x, REST, tau*t) for x, t in zip(centres, turns)]


def _support(distance, tilt):
    """Seat the round crust on the pan, the bevel or the flat ribs."""
    height = RADIUS
    for a, b, top, slope in ((0, .88, .03, atan((THICKNESS-.03)/.88)), (.88, 10.26, THICKNESS, 0)):
        angle = tilt+slope
        x = a*cos(tilt)-top*sin(tilt)
        z = a*sin(tilt)+top*cos(tilt)
        along = min((b-a)/cos(slope), max(0., (distance+RADIUS*sin(angle)-x)/cos(angle)))
        offset = x+along*cos(angle)-distance
        if abs(offset) < RADIUS:
            height = max(height, .024+z+along*sin(angle)+sqrt(RADIUS**2-offset**2))
    return height


def _serve(f):
    slide = ease(f, 12, 31)
    lower = ease(f, 1, 12)
    tilt = .22*ease(f, 76, 86)+.21*ease(f, 88, 92)
    withdraw = ease(f, 74, 92)
    away = ease(f, 97, 105)
    centre, floor = carry(f-32, 42, (PAN_X, skillet.FLOOR), (PLATE_X, COUNTER+plate.FLOOR), 9.7)
    x = -.25+(centre+LIP+.25)*slide+11.1*withdraw+31*away
    z = floor+.016+(RADIUS+4.15-.016)*(1-lower)+9*ease(f, 92, 99)
    load = []
    for lane in LANES:
        # Ride up the bevel only when the leading edge reaches this roll.
        # Let the heel rise over the plate rim as the lip slides back out.
        height = _support(centre+lane-x, tilt)
        load.append((centre+lane, floor+height, tau))
    return (x, z, tilt), load


def pan_to_plate(view, *, fry, serve):
    pan = skillet.skillet()
    skillet_hob(pan, Heat.MEDIUM)
    skillet.hot_oil(pan)
    if serve:
        plate.plate(PLATE_X).location.z = COUNTER
        if not fry:
            _barszcz()
    # The combined shot uses the same pan and plate poses as the separate steps.
    split = 60 if fry and serve else 105
    start = (split if fry else 1) if serve else 106
    tool = slotted_turner()
    pieces, trails = [], []
    for i, contact in enumerate(TURNS):
        first = 1+(contact-10)*(split-1)/104
        last = 1+(contact+37)*(split-1)/104
        piece = croquette('fry' if fry else 'golden', first, last, seed=i)
        if not serve:
            piece['inside'] = pan['wall']
        pieces.append(piece)
        trails.append(steam(None, 0, 0, 0, 6.8, i*3.1))
    sizzle(pan, 1, min(106, start+28), skillet.FLOOR+.094)
    width = 67 if view == 'main' else 73
    cam = camera((2.3, 5, 7.6), width, 44 if view == 'main' else 55, -23)
    home = cam.location.copy()
    for n in range(2, 211):
        f = n/2
        if f < start:
            lip, load = _fry(1+(f-1)*104/(split-1))
        else:
            t = 1+(f-start)*104/(105-start)
            lip, load = _serve(t)
            shift = ease(t, 26, 78)
            settle = ease(t, 87, 105)
            key(cam, f, home+Vector(((PLATE_X+1)*shift-(3.3 if fry else 10.1)*settle,
                                      -5*shift+(0 if fry else 5.2)*settle, -4.8*settle)))
            cam.data.ortho_scale = width+9*4*shift*(1-shift)-(width-(42 if fry else 53))*settle
            cam.data.keyframe_insert('ortho_scale', frame=f)
        x, z, tilt = lip
        key(tool, f, (x, 0, z), (-tilt, 0, pi/2))
        for piece, trail, (x, z, turn) in zip(pieces, trails, load):
            key(piece, f, (x, 0, z), (turn, 0, -pi/2))
            key(trail, f, (x, 1.24, z+RADIUS))
            if fry:
                scale_at(trail, f, (ease(f, 7, 27),)*3)
