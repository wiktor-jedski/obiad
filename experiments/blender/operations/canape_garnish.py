"""Scatter fine herbs over individual mozzarella rounds before dressing them."""

from math import cos, sin

import bpy

from assets.ingredients.baguette import COUNT
from assets.ingredients.chiffonade import STRIPS, oregano, ribbon
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key
from core.timing import FRAMES
from operations.canapes import PLATES, TOP, arrange, cheese_centre
from operations.crostini import frame_camera


def _herbs(i):
    row, col = divmod(i, 6)
    x, y = cheese_centre(i)
    for j in range(STRIPS):
        # Two loose fans per leaf. Shorter outer strips stay close to the rim.
        t = j-2.5 if j < 6 else j-8
        a = i*1.78+(.9 if j >= 6 else 0)+.054*sin(i+j)
        u, v = .25*cos(j*2.7), .55*t
        strip = ribbon(i+j, 3.75-.32*t*t)
        strip.location = (x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a), 0)
        strip.rotation_euler.z = a
        yield strip, 16+row*4+col*4+j*2
    for j in range(6):
        a = 1.46*i+j*1.047
        r = 1.55+.18*sin(4*i+j)
        flake = oregano(i+j)
        flake.location = (x+r*cos(a), y+r*sin(a), 0)
        flake.rotation_euler.z = a*.82
        yield flake, 64+col*4+row*2+j


def sprinkle(*, moving=False):
    plates = arrange()
    garnish = [list(_herbs(i)) for i in range(COUNT)]
    graph = bpy.context.evaluated_depsgraph_get()
    supports = []
    for pieces in garnish:
        settled = []
        for piece, land in pieces:
            z = Surface.evaluated(piece, graph).drop(TOP, settled)
            if not moving:
                piece.location.z = z
                continue
            x, y, _ = piece.location
            angle = piece.rotation_euler.z
            for f in (1, *range(max(2, land-25), land+1)):
                dt = land-f
                spin = ease(dt, 2, 20)
                key(piece, f, (x, y, z+dt*2.35), (.54*spin, .43*spin, angle+2*spin))
        supports.append(settled)
    return plates, garnish, supports


def herbs(view):
    sprinkle(moving=True)
    cam = camera((0, 0, 3), 59)
    for f in FRAMES:
        wide = ease(f, 18, 54)
        height = 3.2-1.6*ease(f, 78, 105)
        frame_camera(cam, f, (PLATES[0]*(1-wide), 0, height), 48+19*wide,
                     53 if view == 'high' else 41, 3)
