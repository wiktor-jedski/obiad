"""Fold a pan of greens and crumbles through the noodles with two tong lifts."""

from math import cos, exp, sin

import numpy as np
from mathutils.kdtree import KDTree

from assets.ingredients.spaghetti import THICKNESS, paths
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from operations.crostini import frame_camera
from operations.herbed_mince import TURN, wilted
from operations.mince_base import deep_pan
from operations.spaghetti import DEPTH, NEST, tip

BASE = 1.65
LOAD = 400
MIX = 4.36
LIFTS = ((54, -3.2, -.7), (77, -.4, 4.2))


def resting_paths():
    return paths(NEST, DEPTH, LOAD)


def surface(lines):
    """Find the uppermost strand under a bite, not the top of an imaginary cylinder."""
    points = lines.reshape(-1, 3)
    tree = KDTree(len(points))
    for i, (x, y, _) in enumerate(points):
        tree.insert((x, y, 0), i)
    tree.balance()

    def level(x, y):
        hits = tree.find_range((x, y, 0), .76)
        return BASE+max((points[i, 2]+THICKNESS for _, i, _ in hits), default=0.)

    return level


def _lift(f, start):
    return ease(f, start+3, start+11)-ease(f, start+12, start+18)


def _pinch(mesh):
    mesh.shape_key_add(name='Rest')
    points = np.empty((len(mesh.data.vertices), 3), dtype='f')
    mesh.data.vertices.foreach_get('co', points.ravel())
    for start, x, y in LIFTS:
        lift = mesh.shape_key_add(name='Tong fold')
        verts = points.copy()
        weight = np.exp(-((verts[:, 0]-x)**2+(verts[:, 1]-y)**2)/24)
        verts[:, 2] += 5.2*weight
        lift.data.foreach_set('co', verts.ravel())
        for f in range(start, start+19):
            lift.value = _lift(f, start)
            lift.keyframe_insert('value', frame=f)


def _toss(food):
    handle, _, jaws = grill_tongs('for pasta')
    for f in range(43, 106):
        angle = MIX/2*sum(ease(f, s+2, s+16) for s, _, _ in LIFTS)
        key(food, f, rot=(0, 0, angle))
        change = ease(f, 71, 77)
        _, x1, y1 = LIFTS[0]
        _, x2, y2 = LIFTS[1]
        x, y = x1+(x2-x1)*change, y1+(y2-y1)*change
        grip = sum(ease(f, s, s+4)-ease(f, s+11, s+15) for s, _, _ in LIFTS)
        lift = sum(_lift(f, s) for s, _, _ in LIFTS)
        enter = 1-ease(f, 43, 54)
        leave = ease(f, 95, 105)
        clear = 63*enter**2+42*leave**2
        key(handle, f, (x*cos(angle)-y*sin(angle)+clear, x*sin(angle)+y*cos(angle),
                        4.25+5.2*lift+7.8*(enter+leave)), (-1.24, 0, .7+.11*angle))
        for jaw, side in zip(jaws, (-1, 1)):
            key(jaw, f, rot=(0, 0, side*.195*grip))


def filling(food, lines, *, tossing=False):
    meat, greens = wilted(food)
    level = surface(lines)
    mixed = []
    for batch, angle in ((meat, TURN), (greens, 0)):
        for i, piece in enumerate(batch):
            # Express the two independently stirred layers in the common tong frame.
            piece.animation_data_clear()
            u, v, z = piece.location
            x, y = u*cos(angle)-v*sin(angle), u*sin(angle)+v*cos(angle)
            piece.parent = food
            piece.rotation_euler.z += angle
            h = level(x, y)
            if i%4 == 0:
                h = z
            elif i%4 == 1:
                h = (z+h)*.5
            else:
                h = max(z, h-.12-.22*cos(2.4*i))
            if tossing:
                for f in range(54, 100, 2):
                    t = ease(f, 55+i%11, 94)
                    up = sum(5.2*_lift(f, s)*exp(-((x-a)**2+(y-b)**2)/24) for s, a, b in LIFTS)
                    key(piece, f, (x, y, z+(h-z)*t+up*t))
            else:
                piece.location = x, y, h
            mixed.append(piece)
    return mixed


def toss(view):
    pan = deep_pan()
    food = group('Pasta and greens', parent=pan)
    nest = tip(food, (0, 0, BASE), 1, 47, radius=NEST, height=DEPTH, grams=LOAD, exit_x=-60)
    _pinch(nest.children[0])
    filling(food, resting_paths(), tossing=True)
    _toss(food)
    high = view == 'high'
    cam = camera((0, 0, 11), 90)
    for f in range(1, 65):
        zoom = ease(f, 43, 63)
        frame_camera(cam, f, (-5+5*zoom, 0, 15.8-9.3*zoom), 94-30*zoom,
                     (48 if high else 32)+10*zoom)
