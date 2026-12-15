"""Lift an entire screen of stock solids; save both carrots and one small ladle of broth."""

from math import cos, pi, sin

from assets.containers.measuring_jug import DEPTH, RADIUS, measuring_jug
from assets.cookware.dipping_dish import FLOOR as PLATE
from assets.cookware.dipping_dish import dipping_dish
from assets.cookware.pasta_pot import FLOOR, GRID, boiler
from assets.cookware.pasta_pot import RADIUS as POT_R
from assets.ingredients.bouquet import root_cut
from assets.ingredients.drumstick import HEIGHT
from assets.ingredients.peels import CARROT
from assets.utensils.sauce_ladle import EXTERIOR, INTERIOR, LIP_RADIUS, ladle
from assets.utensils.sauce_ladle import RADIUS as CUP
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import cyl, lathe
from core.timing import FRAMES
from effects.liquids import cut_liquid, horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.crostini import frame_camera
from operations.pour import flow, tip_angles, volume
from operations.prep_sequence import sequence
from operations.soup_kettle import AMBER, AREA, stock
from operations.spaghetti import lift
from operations.stock_infuse import LEVEL, _vegetables, grips

CLEAR = FLOOR+2550/AREA


def _strain(view):
    def drain(f):
        return ease(f, 19, 51)
    _, insert, _, _ = stock(None, lambda f: LEVEL+(CLEAR-LEVEL)*drain(f), AMBER)
    grips(insert, lambda f: ease(f, 1, 16))
    for obj, x, y, yaw, bottom, _ in _vegetables():
        obj.parent = insert
        obj.rotation_euler.z = yaw
        rest = GRID if abs(x) > 8 else GRID+HEIGHT if abs(y) > 8 else bottom
        for f in FRAMES:
            key(obj, f, (x, y, bottom-GRID+(rest-bottom)*drain(f)))
    lift(insert, 17, 91)
    cam = camera((0, 0, 7), 62)
    for f in FRAMES:
        t = ease(f, 18, 85)
        frame_camera(cam, f, (0, 0, 3+10*t), 49+27*t, (48 if view == 'main' else 64)-16*t, -7)


def _save(view):
    pot = boiler()
    jug = measuring_jug()
    jug.location = (24, 0, 5.55)
    bottom = jug.location.z-DEPTH
    broth = liquid(cyl('Clear broth', (0, 0, 0), POT_R-.04, 1, AMBER, parent=pot, n=96))
    measure = liquid(cyl('Reserved broth', (0, 0, 0), RADIUS-.035, 1, AMBER, n=64))
    spoon = ladle()
    displaced = lathe('Cup displacement', [*EXTERIOR, (3.92, LIP_RADIUS), (0, LIP_RADIUS)], AMBER, parent=spoon)
    cut_liquid(broth, displaced, 'DIFFERENCE')
    plane = horizontal_cut('Carried stock', [(0, INTERIOR[0][1]), *INTERIOR, (0, 0)], AMBER, spoon)
    # Calibrate the dose by the clipped volume, not by an arbitrary fill depth.
    a, b = .001, .5
    for _ in range(14):
        contact = (a+b)/2
        if volume(INTERIOR, contact, 0) > 100:
            a = contact
        else:
            b = contact
    contact = (a+b)/2
    dose = volume(INTERIOR, contact, 0)
    angles = tip_angles(INTERIOR, 59, 82, contact)
    lip = (21.5, 0, 11.7)
    def level(f):
        return bottom+dose/(pi*RADIUS**2)*ease(f, 64, 87)
    flow('Measured stock stream', AMBER, lip, 2.5, level, .89, angles, 5)
    for f in FRAMES:
        dip = ease(f, 3, 18)-ease(f, 27, 44)
        travel = ease(f, 42, 59)-ease(f, 86, 105)
        take = ease(f, 19, 26)
        surface = CLEAR-dose/AREA*take
        key(broth, f, (0, 0, (surface+FLOOR)/2))
        scale_at(broth, f, (1, 1, surface-FLOOR))
        key(measure, f, (24, 0, (bottom+level(f))/2))
        scale_at(measure, f, (1, 1, level(f)-bottom))
        tilt = angles.get(f, contact*ease(f, 48, 59) if f < 59 else pi/2*(1-ease(f, 84, 97)))
        x = CUP+(lip[0]-CUP)*travel
        z = lip[2]+(CLEAR-.53-lip[2])*dip
        key(spoon, f, (x-CUP*cos(tilt), 0, z+CUP*sin(tilt)), (0, tilt, 0))
        head = CUP*sin(contact-tilt)/cos(contact) if f < 59 else 0
        set_level(plane, f, z-head+INTERIOR[0][1]*(1-take) if f < 82 else -9)
    dish = dipping_dish(40)
    dish.location.z = jug.location.z-9.93
    for i in range(4):
        piece = root_cut(CARROT, i%2, dish)
        piece.location = (-2.21+4.42*(i//2), 2.58-5.16*(i%2), PLATE)
        piece['inside'] = dish['wall']
    for x in (-5.8, .2, 4.5):
        steam(pot, x, 4, CLEAR, 9.18, x)
    cam = camera((8, 0, 4), 56)
    for f in FRAMES:
        t = ease(f, 38, 89)
        frame_camera(cam, f, (6+21*t, 0, 4-2*t), 54+4*t, 53 if view == 'main' else 67)


def strain(view):
    sequence(view, (43, _strain), (105, _save))
