"""Scald tomatoes in a removable wire basket, let the hot water drain and rinse cold."""

from math import cos, pi, sin, sqrt

import bpy

from assets.cookware.basket import basket
from assets.cookware.salad_bowl import FLOOR
from assets.fixtures.faucet import faucet
from assets.ingredients.blanch_tomato import HALF, RADIUS, tomato
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key
from core.palette import WATER
from core.primitives import group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.rinse_water import tap_jet
from operations.blanch_tomatoes import PLACES, _bath, pour_hot
from operations.crostini import frame_camera

BOWL_X = -9
TAP_X = -51


def scald_and_rinse(view):
    def level(f):
        return FLOOR-.03+5.61*ease(f, 18, 39)-1.51*ease(f, 47, 55)

    _bath(BOWL_X, True, level)
    pour_hot((BOWL_X+3.1, 0, 21.3), level, 13, 34)
    insert = basket(radius=9.79)
    for x, y in PLACES:
        fruit = tomato(insert, scored=False)
        fruit.location = x, y, 0
    sink = group('Cold tap station', (TAP_X, 0, 0))
    tap, lever = faucet(finish('Mixer steel', '#b6c8ca', .28, .54))
    tap.parent = sink
    for f, angle in ((69, .31), (76, .99), (98, .99), (105, .31)):
        key(lever, f, rot=(0, angle, 0))
    heights, positions = {}, {}
    cam = camera((0, 0, 0), 54)
    for f in FRAMES:
        lift = ease(f, 45, 59)
        carry = ease(f, 56, 76)
        # Clear the bath first, then get the rim below the tap before
        # crossing the spout centreline.
        lower = ease(f, 66, 72)
        x = BOWL_X+(TAP_X+5.66-BOWL_X)*carry
        z = FLOOR+.236+11.7*lift-16.2*lower
        angle = pi/4*carry+1.5*pi*ease(f, 76, 102)
        key(insert, f, (x, .36, z), (0, 0, angle))
        positions[f] = x, z
        # Ray through the spout on each ellipsoid. The jet continues through
        # the grid between fruit rather than terminating on an invisible plane.
        nearest = min((x-TAP_X+u*cos(angle)-v*sin(angle))**2+(v*cos(angle)+u*sin(angle))**2
                      for u, v in PLACES)
        heights[f] = z+HALF*(1+sqrt(1-nearest/RADIUS**2))-.03 if nearest < RADIUS**2 else z-4
        dry = ease(f, 35, 54)
        frame_camera(cam, f, (x+10*(1-dry)-4*carry, 0, 13.9-2.3*dry+1.1*lift-9.9*lower),
                     69-22*dry-6*carry, (43 if view == 'main' else 54)-14*dry+11*carry, 4)
    tap_jet(translucent('Cold rinse', WATER, .77), heights.__getitem__, 72, 99)
    bpy.context.scene.objects['Running water'].parent = sink
    for i in range(7):
        edge = {f: (x+6*cos(i*2.39), 6*sin(i*2.39), z-.21) for f, (x, z) in positions.items()}
        runoff(edge, 52+i, 65+i)
    for i in range(4):
        runoff({f: (TAP_X+.93*(i-1), .75*sin(i*2.4), z-.2) for f, (_, z) in positions.items()},
               79+i, 102+i)
