"""Carry the last ladleful to a hot plate and let it merge with the previous spoonfuls."""

from math import cos, pi, sin, sqrt

import numpy as np

from assets.cookware.plate import FLOOR, plate
from assets.cookware.trivet import trivet
from assets.ingredients.cooked_grains import mound
from assets.ingredients.rice import rice_surface
from assets.utensils.sauce_ladle import EXTERIOR, INTERIOR, LIP_RADIUS, RADIUS, ladle
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group, lathe
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.grain_motion import grain_shape
from effects.liquids import cut_liquid, horizontal_cut, set_level
from effects.steam import steam
from operations.crostini import frame_camera
from operations.grain_pan import CREAMY, bed, grain_pot
from operations.grain_stream import grain_stream
from operations.pour import tip_angles
from operations.rice_texture import REST
from operations.stock_ladle import AREA, CONTACT, DOSE

SUBMERGED = 13
PICKUP = 16
LIFTED = 29


def _pan_level(f):
    displaced = .46*(ease(f, 7, 12)-ease(f, 17, 23))
    return REST+displaced-DOSE/AREA*ease(f, SUBMERGED, PICKUP)


def _bank(grains, inner, outer):
    """Distribute whole grains across an annulus around the ladle."""
    def part(centres):
        x, y = centres[:, 0], centres[:, 1]
        angle = np.arctan2(y, x)
        r2 = x*x+y*y
        radius = np.sqrt(inner**2+(outer**2-inner**2)*r2/r2.max())
        x[:], y[:] = radius*np.cos(angle), radius*np.sin(angle)

    return grain_shape(grains, 'Displaced by ladle', part)


def _part_rice(grains):
    # Leave room for the longest grain between its centre and the cup wall.
    shape = _bank(grains, EXTERIOR[-1][0]+.5, 8.2)
    for f, weight in ((6, 0), (7, .74), (8, .95), (9, 1),
                      (21, 1), (22, .95), (23, .62), (24, 0)):
        shape.value = weight
        shape.keyframe_insert(data_path='value', frame=f)


def serve(view):
    left, right = -15.7, 15.7
    pan = grain_pot(left, heat=None)
    trivet(left)
    pan_steam(pan, warming=False)
    grains, core = bed(pan, _pan_level, CREAMY)
    _part_rice(grains)
    dish = plate(right, glaze='#cfe3e2')
    serving = mound(dish, (0, 0, FLOOR), 9.16, 2.24, CREAMY[2])
    for i, x in enumerate((-2.67, .18, 3.65)):
        steam(dish, x, 2.84, 2.54, 7.51, 2.44*i)
    spoon = ladle()
    displacement = lathe('Cup displacement', [*EXTERIOR, (3.92, LIP_RADIUS), (0, LIP_RADIUS)],
                         CREAMY[2], parent=spoon)
    cut_liquid(core, displacement, 'DIFFERENCE')
    fill = horizontal_cut('Carried risotto', [(0, INTERIOR[0][1]), *INTERIOR, (0, 0)], CREAMY[2], spoon)
    topping = group('Scoop surface', parent=spoon)
    topping['role'] = 'soft'
    rice = rice_surface(topping, 3.32, 132, lambda r: -.02-.13*(r/3.32)**2)
    # The loose grains follow the surface over the submerged lip before the lift.
    bank = _bank(rice, EXTERIOR[-1][0], 4.52)
    bank.value = 1
    bank.keyframe_insert(data_path='value', frame=SUBMERGED-1)
    bank.value = 0
    bank.keyframe_insert(data_path='value', frame=PICKUP)
    hidden_at(rice, SUBMERGED-2, True)
    hidden_at(rice, SUBMERGED-1, False)
    hidden_at(rice, 72, True)
    lip = (right-2.85, 0, 10.36)
    start, stop = 48, 73
    angles = tip_angles(INTERIOR, start, stop, CONTACT)

    def level(f):
        return FLOOR+2.24+.32*(ease(f, 54, 79)-ease(f, 74, 103))

    # The low point clears the pan base even when the lip is below the rice.
    low = REST-.151
    assert low+EXTERIOR[0][1] > pan['floor']+.05 and low+LIP_RADIUS < _pan_level(PICKUP)
    cam = camera((0, 0, 5), 66)
    for f in FRAMES:
        dip = ease(f, 1, SUBMERGED)-ease(f, PICKUP+1, LIFTED)
        transfer = ease(f, 27, 47)-ease(f, 79, 104)
        angle = angles.get(f, CONTACT*ease(f, 44, start) if f < start else pi/2*(1-ease(f, 74, 89)))
        x = left+RADIUS+(lip[0]-left-RADIUS)*transfer
        z = lip[2]+(low-lip[2])*dip
        key(spoon, f, (x-RADIUS*cos(angle), 0, z+RADIUS*sin(angle)), (0, angle, 0))
        head = RADIUS*sin(CONTACT-angle)/cos(CONTACT) if f < start else 0
        empty = 1-ease(f, SUBMERGED, PICKUP)
        set_level(fill, f, z-head+INTERIOR[0][1]*empty if f < stop else -2)
        drain = ease(f, 48, 72)
        surface = _pan_level(f)-z+.12 if f <= PICKUP+1 else -.14
        key(topping, f, (3.37*drain, 0, surface))
        scale_at(topping, f, (1-drain, sqrt(1-drain), 1))
        h = (level(f)-FLOOR)/2.24
        spread = sqrt((1-DOSE/410*(1-ease(f, 54, 79)))/h)
        scale_at(serving, f, (spread, spread, h))
        close = ease(f, 72, 105)
        frame_camera(cam, f, (right*close, 0, 4.65-2.1*close), 66-19*close, 49 if view == 'main' else 64)
    grain_stream('Creamy rice stream', CREAMY, lip, 2.85, level, angles)
