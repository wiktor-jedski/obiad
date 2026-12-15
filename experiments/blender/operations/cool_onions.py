"""Tip crisp onion onto porcelain, acidulate, then let the steam dissipate."""

from math import cos, pi, sin, tau

import bpy
from mathutils import Vector

from assets.cookware.serving_bowl import INTERIOR, porcelain
from assets.cookware.skillet import skillet
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.steam import steam
from operations.citrus import squeeze_lemon
from operations.crisp_onion import fried_onions
from operations.crostini import frame_camera


def _tip(f):
    lift, pour, leave = ease(f, 1, 13), ease(f, 12, 31), ease(f, 49, 67)
    angle = 1.16*pour-.76*leave
    lip = Vector((9.5-6.7*ease(f, 10, 23)+64*leave, 0, 4.37+5.23*lift+4*leave))
    return lip, angle


def _project(f, x, y, z):
    lip, a = _tip(f)
    dx, dz = x+17.32, z-4.37
    return lip+Vector((dx*cos(a)-dz*sin(a), y, dz*cos(a)+dx*sin(a)))


def _transfer(bowl):
    strips = sorted(fried_onions(), key=lambda o: o.location.x)
    layout = []
    for i, piece in enumerate(strips):
        start = piece.location.copy()
        yaw = piece.rotation_euler.z
        release = 27+round(i*.46)
        piece['role'] = 'soft'
        piece['inside'] = bowl['wall']
        # Nest the curved strips in fans. Successive fans cross, spreading the
        # load over the bowl instead of balancing each strip on the last one.
        tier, lane = divmod(i, 7)
        a = 1.19*tier+.024*lane
        dx = .41*sin(i*1.14)
        dy = (lane-3)*(.87+.042*tier)-.12
        piece.location = (dx*cos(a)-dy*sin(a), dy*cos(a)+dx*sin(a), 0)
        piece.rotation_euler = (.044*sin(i), .053*cos(4*i), a)
        layout.append((piece, start, yaw, release))
    graph = bpy.context.evaluated_depsgraph_get()
    pile = [Surface.evaluated(bpy.context.scene.objects[bowl['wall']], graph)]
    for piece, start, yaw, release in layout:
        end = piece.location.copy()
        end.z = Surface.evaluated(piece, graph).drop(INTERIOR[0][1], pile)
        turn = piece.rotation_euler.copy()
        for f in range(1, release+1):
            slide = ease(f, 13, release-4)
            rim = ease(f, release-5, release)
            x = start.x*(1-slide)-12.3*slide-5.73*rim
            y = start.y*(1-.74*slide)
            z = start.z+4.41*rim
            a = _tip(f)[1]
            pos = _project(f, x, y, z)
            key(piece, f, pos, (0, -a+1.04*rim, yaw))
        spin = (turn.z-yaw+pi)%tau-pi
        for dt in range(1, 9):
            t = dt/8
            p = pos.lerp(end, t)
            p.z = pos.z+(end.z-pos.z)*t*t
            key(piece, release+dt, p, (turn.x*t, -.12*(1-t)+turn.y*t, yaw+spin*t))
    return max(s.hi[2] for s in pile[1:])


def cool_onions(view):
    bowl = porcelain(0)
    pivot = group('Tip skillet')
    pan = skillet()
    pan.parent = pivot
    pan.rotation_euler.z = -2.54
    top = _transfer(bowl)
    squeeze_lemon((0, 0, top-.22), 70, 88)
    # Approach from beyond the wider framing used for the skillet.
    key(bpy.context.scene.objects['Lemon half'], 55, (-48, 1.55, top+21))
    for i in (-1, 0, 1):
        curl = steam(bowl, 1.46*i, 1, 2.33, 6.42, 3*i)
        for f, amount in ((36, 0), (52, 1), (76, .64), (103, 0)):
            scale_at(curl, f, (amount,)*3)
    cam = camera((0, 0, 0), 72)
    for f in FRAMES:
        a = _tip(f)[1]
        key(pivot, f, _project(f, 0, 0, 0), (0, -a, 0))
        close = ease(f, 48, 69)
        tilt = ease(f, 4, 30)
        serve = ease(f, 94, 105)
        target = ((21-9*tilt)*(1-close), -4*(1-tilt), 3+17.6*tilt-11.2*close-5.3*serve)
        frame_camera(cam, f, target, 68+12*tilt-43*close-12*serve,
                     (38 if view == 'main' else 50)-12*(tilt-close))
