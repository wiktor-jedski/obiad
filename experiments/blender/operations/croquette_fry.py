"""A pair in shallow oil; follow the turn with the crust and carry both to porcelain."""

from math import tau

from mathutils import Vector

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT, Heat
from assets.cookware import plate, skillet
from assets.cookware.serving_bowl import porcelain
from assets.ingredients.croquette import RADIUS, croquette
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import arc, group, lathe, tube
from core.timing import FRAMES
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.croquette_coat import impale, turn_on_fork
from operations.preheat import skillet_hob
from operations.tong_carry import carry

COUNTER = -(PLATE_HEIGHT+ELEMENT_Z+ELEMENT_WIRE_RADIUS)
PLATE_X = -34.2


def _barszcz():
    bowl = porcelain(PLATE_X-16.5)
    bowl.location.y = 14.5
    bowl.location.z = COUNTER
    profile = [(0, .66), (3.68, .66), (5.97, 3.94), (5.87, 3.91), (5.62, 3.91), (0, 3.91)]
    liquid(lathe('Clear beet soup', profile, finish('Beet broth', '#ab1434', .17), parent=bowl))
    for r, a in ((4.83, .67), (5.32, 1.24), (5.4, 3.35)):
        liquid(tube('Soup glint', arc(r, a, a+.59, 3.92), .075, '#ff8583', bowl))
    steam(bowl, 1.4, 1, 3.94, 8, 3.2)


def pan_to_plate(view, *, fry, serve):
    pan = skillet.skillet()
    skillet_hob(pan, Heat.MEDIUM)
    skillet.hot_oil(pan)
    if serve:
        plate.plate(PLATE_X).location.z = COUNTER
        if not fry:
            _barszcz()
    end = 57 if serve else 96
    lift = 61 if fry else 10
    span = 23 if fry else 52
    for i in range(2):
        start = 10+6*i
        piece = croquette('fry' if fry else 'golden', start, end-3*i, seed=i)
        if not serve:
            piece['inside'] = pan['wall']
        pick = impale(piece, 1, lift+span+10 if serve else 105)
        sizzle(group('Frying oil', (1, 1-3*i, 0), pan), start if fry else 1,
               lift if serve else 106, skillet.FLOOR+.094)
        trail = steam(None, 0, 0, 0, 6.8, i*3.1)
        for f in FRAMES:
            roll = ease(f, start+3, end-3*i) if fry else 1
            x, z = 0, skillet.FLOOR+RADIUS
            if fry:
                z += 5.3*(1-ease(f, 1+i*3, start))
                scale_at(trail, f, (ease(f, start+9, start+32),)*3)
            y = 8.78-6.21*i-11.35*roll
            withdraw = 0
            if serve:
                t = f-lift
                x, z = carry(t, span, (0, z), (PLATE_X, COUNTER+plate.FLOOR+RADIUS), 10)
                y += 5.65*ease(t, span*.24, span*.76)
                withdraw = ease(t, span, span+5)+4.6*ease(t, span+5, span+18)
            turn_on_fork(piece, pick, f, x, y, z, tau*roll, withdraw)
            key(trail, f, (x-2+3*i, y+.6, z+RADIUS))
    width = 62 if view == 'main' else 69
    cam = camera((0, 5.8, 3.54), width, 42 if view == 'main' else 51, 9)
    if not serve:
        return
    home = cam.location.copy()
    for f in FRAMES:
        shift = ease(f, lift-3, lift+span+5)
        settle = ease(f, lift+span+6, 105)
        key(cam, f, home+Vector(((PLATE_X+6)*shift-(6 if fry else 12)*settle,
                                  -5*shift+(0 if fry else 3.7)*settle, -2.05*settle)))
        cam.data.ortho_scale = width+7*4*shift*(1-shift)-(width-(39 if fry else 51))*settle
        cam.data.keyframe_insert('ortho_scale', frame=f)
