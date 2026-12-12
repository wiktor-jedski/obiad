"""Fold the sliced meats into the purée and top a ladled serving from a separate board."""

from math import atan2, cos, pi, sin

from mathutils import Vector

from assets.cookware.pot import stockpot
from assets.ingredients.celery import celery_leaf
from assets.ingredients.pork import LINK_PITCH, belly_slice, chop_slice, sausage_slice
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.simmer import ripple
from operations.pea_stock import COOKED, PUREE, soup
from operations.serve import serve
from operations.slide import slide
from operations.spoon_work import stir
from operations.vegetable_soup import tip_across_pot

# Leave room for the returning spoon and, next, the ladle at the centre.
# Builder, board X/Y, clearance at the lip, release, floating X/Y.
SLICES = (
    (chop_slice, 1.59, 0, 1.2, 16, -6.4, 0),
    (belly_slice, 4.18, -2.37, 1.37, 30, -2.32, -6.46),
    (belly_slice, 4.18, 2.37, 1.37, 30, -2.32, 6.46),
    (sausage_slice, 8.19, -2.61, 2.53, 46, 2.54, -6.56),
    (sausage_slice, 8.19, 2.61, 2.53, 46, 2.54, 6.56),
    (chop_slice, 12.56, 0, 1.2, 57, 6.4, 0),
)


def _slices(parent, poses=None):
    batch = group('Sliced meats', parent=parent)
    batch['inside'] = parent.parent['wall']
    for make, x, y, clearance, release, tx, ty in SLICES:
        piece = group('Floating slice', parent=batch)
        piece['body'] = piece.name
        cut = make(piece)
        coin = make is sausage_slice
        if coin:
            # The round sections bob on edge in the circulating soup.
            for f in FRAMES if poses else (1,):
                tilt = 1.12*ease(f, release+2, release+10) if poses else 1.12
                key(cut, f, (-LINK_PITCH/2*sin(tilt), 0, -LINK_PITCH/2*cos(tilt)), (0, tilt, 0))
        else:
            cut.rotation_euler = (pi/2, 0, pi/2)
            cut.location.x = -1.26 if make is belly_slice else -1.04
        target = tx, ty, -1.18 if coin else -.21
        angle = atan2(ty, tx) if coin else pi/2 if make is belly_slice else 0
        if poses:
            slide(piece, poses, release, x, y, LINK_PITCH/2 if coin else .41,
                  0, target, angle, clearance)
            ripple(parent, (tx, ty), release+9, 1.37)
        else:
            piece.location = target
            piece.rotation_euler.z = angle
    # Turn the gap between the slices to face the ladle handle.
    if poses:
        key(batch, 69, rot=(0, 0, 0))
        key(batch, 99, rot=(0, 0, pi/2))
    else:
        key(batch, 1, rot=(0, 0, pi/2))
        key(batch, 9, rot=(0, 0, pi/2+.065))
        key(batch, 25, rot=(0, 0, pi/2+.065))
        key(batch, 43, rot=(0, 0, pi/2))


def return_meats(view):
    _, surface = soup(PUREE, COOKED)
    poses = tip_across_pot(16, 57)
    local = {f: (lip-Vector((0, 0, COOKED)), tilt) for f, (lip, tilt) in poses.items()}
    _slices(surface, local)
    spoon = stir(surface, 76, 98)
    spoon.parent = group('Approach after transfer')
    key(spoon.parent, 51, (-37, 0, 0))
    key(spoon.parent, 68, (0, 0, 0))
    camera((5.52, 0, 4.16), 50, 50)


def _top_bowl(bowl):
    tray = transfer_board(bowl)
    poses = {}
    for f in FRAMES:
        reach, leave = ease(f, 67, 83), ease(f, 94, 105)
        tilt = .54*reach-.5*leave
        lip = Vector((5.1+17*(1-reach+leave), 0, 9.55))
        key(tray, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    for side in (-1, 1):
        coin = sausage_slice(bowl)
        coin['body'] = coin.name
        coin['inside'] = bowl['wall']
        slide(coin, poses, 86, 2.91, side*2.55, .02, 0, (0, side*2.48, 3.51), 0, 2.58)
        for i in range(3):
            leaf = celery_leaf(bowl, tier=i)
            leaf['body'] = leaf.name
            leaf['inside'] = bowl['wall']
            x, y, yaw = ((-3.31, .71, .32), (-3.82, 2.21, -.47), (-3.39, 3.7, .54))[i]
            slide(leaf, poses, 93+i, 7.24, side*(.8+1.22*i), .02, 0, (x, y*side, 3.79), yaw*side, 1)


def _toppings(surface, *, ladling=False, serving=False):
    if ladling:
        _slices(surface)
    if serving:
        _top_bowl(surface.parent)


def serve_hot(view):
    cam = serve(view, color=PUREE, initial_level=COOKED, garnish=_toppings, vessel=stockpot)
    cam.location.z -= 5.87
    cam.data.ortho_scale = 49
    # Widen only for the garnish pass; keep the initial pickup close.
    key(cam, 59, cam.location)
    cam.data.keyframe_insert(data_path='ortho_scale', frame=59)
    cam.location.x = 2.4
    cam.data.ortho_scale = 55
    key(cam, 80, cam.location)
    cam.data.keyframe_insert(data_path='ortho_scale', frame=80)
