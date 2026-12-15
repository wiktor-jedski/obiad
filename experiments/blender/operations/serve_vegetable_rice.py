"""Taste the finished rice, rest it off the heat, then serve two plates."""

from assets.appliances.hob import Heat
from assets.cookware.glass_lid import SKILLET_SEAT, skillet_lid
from assets.cookware.plate import plate
from assets.cookware.skillet import skillet
from assets.cookware.trivet import trivet
from assets.ingredients.mince import crumble
from assets.ingredients.rice_portion import heaped, serving
from assets.utensils.spoons import tasting_spoon
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.steam import steam
from operations.crostini import frame_camera
from operations.floret_fry import COOKED, FOLD_TURN, RICE_TURN, vegetables
from operations.preheat import skillet_hob
from operations.rice_absorption import _sites, lower_lid, rice_bed
from operations.seasoning import shake


def _cooked():
    pan = skillet()
    rice_bed(pan).rotation_euler.z = RICE_TURN+FOLD_TURN
    vegetables(pan, level=lambda _: COOKED, rotate=RICE_TURN+FOLD_TURN)
    meat = group('Folded mince', parent=pan)
    meat.rotation_euler.z = FOLD_TURN
    for i, site in enumerate(_sites()):
        crumble(meat, site, i).rotation_euler.z = .7*i+1
    return pan


def taste(view):
    pan = _cooked()
    skillet_hob(pan, Heat.MEDIUM_LOW)
    pan_steam(pan, warming=False)
    spoon = tasting_spoon()
    sample = heaped(spoon, tasting=True)
    for f in range(1, 47):
        down = ease(f, 1, 12)
        scoop = ease(f, 10, 19)
        lift = ease(f, 18, 30)
        taste = ease(f, 31, 46)
        key(spoon, f, (1.7-5*scoop, -2-76*taste, 11-9.17*down+11*lift+7*taste),
            (0, -.54*(down-scoop), .29))
        scale_at(sample, f, (ease(f, 14, 19),)*3)
    occupied = []
    for pepper, first, duration in ((True, 49, 13), (False, 81, 3)):
        shake(pan, occupied, pepper=pepper, level=3.12, first=first, duration=duration,
              surface=lambda x, y: 3.14)
    camera((3, 5, 3.8), 68, 40 if view == 'main' else 50, 20)


def rest(view):
    pan = _cooked()
    skillet_hob(pan, Heat.MEDIUM_LOW)
    lower_lid(pan)
    trivet(35)
    cam = camera((0, 0, 0), 72)
    for f in FRAMES:
        move = ease(f, 37, 73)
        lift = ease(f, 29, 42)-ease(f, 71, 82)
        key(pan, f, (35*move, 0, 4.12*lift))
        frame_camera(cam, f, (12+9*move, 4, 4), 85, 38 if view == 'main' else 49, 5)


def _spoonful(spoon, first, y, final):
    load = heaped(None)
    for dt in range(44):
        frame = first+dt
        dip = ease(dt, 0, 7)
        scoop = ease(dt, 5, 11)
        lift = ease(dt, 10, 17)
        cross = ease(dt, 15, 25)
        tip = ease(dt, 24, 31)
        back = ease(dt, 34, 43)
        angle = 1.99*(tip-back)
        pos = (16-4*scoop-31*cross+(62 if final else 35)*back,
               -2.5+(y+4.4)*(cross-back), 10-7.6*dip+8.1*lift-1.6*cross+1.1*back)
        rot = (angle, -.45*(dip-scoop), 0)
        key(spoon, frame, pos, rot)
        if dt <= 30:
            key(load, frame, pos, rot)
            scale_at(load, frame, (ease(dt, 7, 11),)*3)
        elif dt <= 37:
            t = (dt-30)/7
            key(load, frame, (-19, y+1.9-2.37*t, 8.9-5.3*t*t), (1.88*(1-t), 0, 0))
        else:
            settle = ease(dt, 37, 43)
            key(load, frame, (-19, y-.47, 3.6-.41*settle), (0, 0, 0))
            scale_at(load, frame, (1+.31*settle, 1+.43*settle, 1-.34*settle))


def plate_rice(view):
    pan = _cooked()
    pan.location.x = 16
    trivet(16)
    lid = skillet_lid()
    for f in range(1, 18):
        key(lid, f, (16+53*ease(f, 6, 17), 0, SKILLET_SEAT+18*ease(f, 1, 11)))
    spoon = tablespoon()
    key(spoon, 1, (12, -71, 13))
    key(spoon, 9, (12, -65, 13))
    for j, y in enumerate((14.6, -14.6)):
        dish = plate(-17, y)
        serving(dish, j)
        steam(dish, -2, 1, 3.77, 5.34, j)
        steam(dish, 2, 2, 3.77, 4.87, j+2)
        _spoonful(spoon, 16+44*j, y, j == 1)
    cam = camera((0, 0, 0), 82)
    for f in FRAMES:
        close = ease(f, 91, 105)
        frame_camera(cam, f, (1-14*close, 1, 3), 88-14*close, 40 if view == 'main' else 49, 6)
