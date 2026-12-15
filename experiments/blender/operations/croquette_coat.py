"""Whisk the egg bath, pour the dry bed and turn a roll once through each."""

from math import pi, sin, tau

import bpy
from mathutils import Vector

from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.ingredients.croquette import (
    BED_DEPTH,
    CRUMBS,
    RADIUS,
    breadcrumbs,
    croquette,
    crumb_bed,
)
from assets.ingredients.custard import DEPTH, custard
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.transfer import grain_scoop
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import box
from core.timing import FRAMES
from operations.beat_eggs import BEATEN, beat_pair
from operations.grain_stream import grain_stream
from operations.tong_carry import carry

SECOND = 18.5
LIFT = 5.51
TRAVEL = 2.08


def breading_station(view):
    beat_pair(view)
    dry = dipping_dish(SECOND)
    bed = crumb_bed(dry)
    scoop = grain_scoop()
    mound = box('Loose crumbs', (0, 0, .98), (8.9, 6.2, 1.96), breadcrumbs(), .54, scoop)
    mound['role'] = 'soft'
    lip = (SECOND+2.65, 0, 6.73)
    angles = {}
    for f in FRAMES:
        angle = .52*ease(f, 44, 58)+.36*ease(f, 58, 84)-.88*ease(f, 86, 102)
        retreat = 1-ease(f, 41, 58)+ease(f, 86, 103)
        key(scoop, f, (lip[0]+22*retreat, 0, lip[2]), (0, -angle, 0))
        if 58 <= f <= 84:
            angles[f] = angle
        full = 1-ease(f, 58, 84)
        key(mound, f, (4.45*full+.49*(1-ease(f, 52, 58)), 0, .98))
        scale_at(mound, f, (full, 1, 1))
        portion = ease(f, 64, 90)
        scale_at(bed, f, (portion**.38, portion**.38, portion**.24))
    grain_stream('Falling breadcrumbs', CRUMBS, lip, -2.65,
                 lambda f: FLOOR+BED_DEPTH*ease(f, 64, 90)**.24, angles)
    cam = bpy.context.scene.camera
    home = cam.location.copy()
    for f in FRAMES:
        wide = ease(f, 22, 50)
        key(cam, f, home+Vector((13*wide, 0, 1.87*wide)))
        cam.data.ortho_scale = 27.1+22*wide
        cam.data.keyframe_insert('ortho_scale', frame=f)


def _grip(t):
    """Make four quarter turns. Release the ends before resetting the wrist."""
    stroke = min(3, int(4*t))
    phase = 4*t-stroke
    turn = ease(phase, 0, .56)
    reset = ease(phase, .66, .91)
    opening = ease(phase, .56, .66)-ease(phase, .91, 1)
    return (stroke+turn)/4, -2.94+(turn-reset)*pi/2, opening


def roll_coat(view, *, eggs, crumbs=False):
    wet = dipping_dish()
    bath = custard(wet, BEATEN)
    bath.name = 'Egg wash'
    place = SECOND if crumbs else 0
    if crumbs:
        bed = crumb_bed(dipping_dish(SECOND))
    start = 38 if crumbs else 23
    end = 88
    piece = croquette('crumb' if crumbs else 'egg', start-4, end)
    if not crumbs:
        piece['inside'] = wet['wall']
    handle, _, jaws = grill_tongs('for croquettes')
    cam = camera((0, 5.85, 6.7), 45, 37 if view == 'main' else 54, 14)
    home = cam.location.copy()
    for n in range(2, 211):
        f = n/2
        roll, angle, opening = _grip(min(1., max(0., (f-start)/(end-start))))
        advance = ease(f, 2, start-3)
        exit_bath = ease(f, 90, 104)
        depth = DEPTH+.24*(eggs == 3)-.097*(1 if crumbs else roll)
        if crumbs:
            x, z = carry(f-2, 33, (0, LIFT), (place, FLOOR+RADIUS+.25), 7.1)
            scale_at(bed, f, (1, 1, 1-.17*roll))
            follow = ease(f, 7, 29)
            key(cam, f, home+Vector((SECOND*follow, 0, 0)))
            cam.data.ortho_scale = 45+6*sin(pi*follow)
            cam.data.keyframe_insert('ortho_scale', frame=f)
        else:
            x = 0
            z = FLOOR+RADIUS+.045+(LIFT-FLOOR-RADIUS-.045)*(1-advance)
            depth += .12*max(0, 1-(z-RADIUS-FLOOR+exit_bath*3)/depth)
        scale_at(bath, f, (1, 1, depth/DEPTH))
        y = TRAVEL*(1-2*roll) - (2*TRAVEL*(1-advance) if crumbs else 0)
        pos = (x, y, z+(LIFT-z)*exit_bath)
        key(piece, f, pos, (tau*roll, 0, 0))
        key(handle, f, pos, (angle, 0, 0))
        for side, jaw in zip((-1, 1), jaws):
            key(jaw, f, rot=(0, 0, -side*(.0284+.019*opening)))
