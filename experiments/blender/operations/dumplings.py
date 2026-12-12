"""Lay down the filling, wrap it, and progressively compress the curved double lip."""

from math import cos, pi, sin

import numpy as np
from mathutils import Euler, Vector

from assets.ingredients.pierogi import (
    ANGLES,
    RADIUS,
    THICKNESS,
    closed_rings,
    pastry,
    pierogi,
    pocket,
    spoonful,
    strip,
    wrapper,
)
from assets.utensils.pastry import PRESS_RADIUS, crimper
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from operations.drape import cover_board
from operations.pastry import flour_board, shape_poses


def fill_round(view):
    flour_board()
    wrapper('Cut round')
    spoon = tasting_spoon()
    filling = spoonful()
    for f in FRAMES:
        lower = ease(f, 5, 33)
        tilt = ease(f, 27, 55)
        lift = ease(f, 59, 80)
        reset = ease(f, 70, 99)
        loc = Vector((1.91*(1-lower)+2.73*lift, 1.38+.96*lift, 3.78-.68*lower+1.23*lift))
        rot = Euler((2.26*tilt*(1-reset), -.38*tilt*(1-reset), -.18*(1-tilt)-.29*reset))
        key(spoon, f, loc, rot)
        if f <= 56:
            # Keep the underside in the cup until it rolls over the low lip.
            release = ease(f, 47, 59)
            offset = Vector((-.41*release, -.55*release, -.52+1.44*release))
            key(filling, f, loc + rot.to_matrix() @ offset, rot)
    key(filling, 60, rot=(pi, 0, 0))
    # The upper pole now rests on the board-facing side of the round.
    key(filling, 60, (0, 0, THICKNESS+1.51))
    camera((3.72, 0, 3.21), 19.55, 46 if view == 'main' else 61, -2)


def _wrapping(frame):
    xy, bottom, top = pocket(0)
    # Lift the outer arc first, then roll the shoulder over the filling. The
    # other half stays flat. Both rims have exactly the same x coordinates.
    t = ease(frame, 7, 95)
    a = pi*t
    x, y = xy.transpose(2, 0, 1)
    flap_y = -y*cos(a)
    flap_z = -y*sin(a)+top*t**1.65+bottom*(1-t)
    upper = np.dstack((x, flap_y, flap_z))
    base = np.dstack((xy, bottom))
    outer = np.concatenate((base[:, :0:-1], upper), axis=1)
    inner = outer.copy()
    # Offset toward the filling along the rotating normal. Near the hinge the
    # underside of the lower layer stays level while the far flap bends over it.
    dy = np.gradient(outer[:, :, 1], axis=1)
    dz = np.gradient(outer[:, :, 2], axis=1)
    gauge = THICKNESS/np.hypot(dy, dz)
    inner[:, :, 1] -= dz*gauge
    inner[:, :, 2] += dy*gauge
    return np.concatenate((outer, inner[:, ::-1]), axis=1)


def fold_round(view):
    flour_board()
    sheet = strip('Folding wrapper', _wrapping(7), pastry(), (0, 0, 0), None)
    shape_poses(sheet, range(7, 96, 2), _wrapping, 'Bend')
    filling = spoonful()
    filling['role'] = 'soft'
    for f in FRAMES:
        move = ease(f, 13, 49)
        squeeze = ease(f, 43, 82)
        height = 1-.22*squeeze
        key(filling, f, (0, -1.32*move, THICKNESS+1.51*height), (pi, 0, 0))
        scale_at(filling, f, (1+.31*squeeze, 1-.16*squeeze, height))
    cam = camera((0, 0, 1.14), 12.96, 36 if view == 'main' else 59, 23)
    key(cam, 53, loc=cam.location)
    cam.location.y -= 1.67
    cam.location.z -= .46
    key(cam, 96, loc=cam.location)


def seal_round(view):
    flour_board()
    radius = RADIUS-.30
    head, wheel = crimper()
    dough = strip('Pressed crescent', closed_rings(0), pastry(), (0, 0, 0), None)

    def travel(frame):
        return pi*ease(frame, 12, 89)

    def axle(frame):
        lift = 1-ease(frame, 1, 12)+ease(frame, 92, 104)
        return .865+1.13*lift

    def press(frame):
        # The grooves stay in the pastry after the wheel leaves each station.
        pressure = np.clip((travel(frame)-ANGLES)*16+.58, 0, 1)
        pressure *= ease(frame, 6, 12)
        pressure += (1-pressure)*ease(frame, 89, 92)
        rings = closed_rings(pressure)
        # Dough yields immediately under the barrel, then springs back partway
        # between ridges. Use transverse distance, not just the rim angle.
        a = travel(frame)
        x, y, z = rings.transpose(2, 0, 1)
        tangent = x*sin(a)-y*cos(a)
        across = x*cos(a)+y*sin(a)+radius
        limit = axle(frame)-.65+.78*tangent**2+6*np.maximum(0, abs(across)-.35)**2
        z[:] = np.minimum(z, limit)
        return rings

    shape_poses(dough, range(6, 100), press, 'Seal')
    for f in FRAMES:
        a = travel(f)
        key(head, f, (-radius*cos(a), -radius*sin(a), axle(f)), (0, 0, a-pi/2))
        key(wheel, f, rot=(0, a*radius/PRESS_RADIUS, 0))
    camera((0, -1.45, 2.84), 13.42, 40 if view == 'main' else 61)


def cover_pierogi(view):
    flour_board()
    centres = []
    for row in range(3):
        for column in range(3):
            i = row*3+column
            x = 8.19*(column-1)+.26*sin(i)
            y = 5.12*(1-row)+.1*cos(2*i)
            centres.append((x, y))
            piece = pierogi('Shaped pieróg', (x, y, 0))
            piece.rotation_euler.z = angle = .082*sin(3.7*i)
            if row == 2:
                # Set down the last row in succession before covering the batch.
                for f in range(1, 50):
                    drop = 1-ease(f, 2+column*12, 24+column*12)
                    key(piece, f, (x+3.46*(column-1)*drop, y-5.31*drop, 2.2*drop+2.74*sin(pi*drop)),
                        (.126*drop, -.19*drop, angle+.23*drop))
    cover_board(centres, 50, 103)
    camera((0, 0, 1.35), 43 if view == 'main' else 46, 39 if view == 'main' else 61, 4)
