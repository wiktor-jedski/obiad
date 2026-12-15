"""Wash whole summer vegetables off-board, trim together, and chop fresh herbs."""

from math import cos, pi, sin, sqrt

import numpy as np

from assets.cookware.board import board
from assets.ingredients.courgette import HALF, R, whole
from assets.ingredients.cut_rosemary import needle
from assets.ingredients.pepper_cups import RIM, cap, cup
from assets.ingredients.salad_sections import CHOP, parsley_section
from assets.utensils.knife import knife
from assets.utensils.tea_towel import U, V, tea_towel
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.wash_produce import rinse_row


def wash(view):
    # One row, from the sink to the draining board. Keep the queue below
    # the mixer base. Wash the flanks, then blot with the same folded towel.
    stations = (0, 5.85, 11.7, 18.9, 26.95)
    reach = stations[-1]
    levels = {f: -9 for f in FRAMES}
    for i, offset in enumerate(stations):
        pepper = i >= 3
        radius = 3.63 if pepper else R
        if pepper:
            item = group('Rolling pepper')
            body = cup(0, item)
            cap(0, body).location.z = RIM
            body.rotation_euler.x = pi/2
            body.location.y = 4.25
        else:
            item, _, _ = whole()
        wet = round(8+offset*1.72)
        runoff_path = {}
        for f in FRAMES:
            x = min(reach, max(0, (f-8)/1.72))-offset
            dry = ease(f, 56, 71)
            x += 8*dry
            y = (2.12 if pepper else 5.82)*sin((f-wet)*.31)*(1-dry)
            z = radius*dry-3.88*(1-dry)
            spin = 2*pi*ease(f, wet-7, wet+7)
            key(item, f, (x, y, z), (0, spin, 0))
            if abs(x) < radius:
                levels[f] = z+sqrt(radius**2-x*x)-.23
            runoff_path[f] = (x, y, z-radius+.1)
        runoff(runoff_path, wet+2, wet+12)
        for j in range(8):
            a = sin(j*3.7)*.81
            y = (j-3.5)*(.71 if pepper else 1.91)
            r = (3.32+.24*cos(a*4)-.065*(y+1)) if pepper else R-.005*y*y
            bead = liquid(ball('Water bead', (r*sin(a), y, r*cos(a)), (.16, .23, .153), '#98def6', item))
            for f, size in ((wet-3, 0), (wet+3, 1), (76, 1), (81, 0)):
                scale_at(bead, f, (size,)*3)
    rinse_row(2, 55, levels.__getitem__)
    x, y = 21.45+17.6*U, 10.1*V
    # The linen bridges the two heights and sags slightly between the skins.
    h = np.maximum.reduce([2*r-.079*(x-(reach+8-offset))**2 for offset, r in
                           zip(stations, (R, R, R, 3.63, 3.63), strict=True)])
    towel = tea_towel(np.dstack((x, y, h+.04*np.cos(18*V))))
    towel['role'] = 'soft'
    for f, dy, z in ((1, 38, 17), (56, 38, 17), (71, 0, 5), (79, 0, 0),
                     (83, 0, 0), (88, 0, 1.62), (92, 0, 0), (96, 0, 0), (105, 31, 16)):
        key(towel, f, (0, dy, z))
    cam = camera((0, 0, 0), 48)
    for f in FRAMES:
        dry = ease(f, 50, 72)
        centre = min(reach, max(0, (f-8)/1.72))-reach/2
        frame_camera(cam, f, (centre+8*dry, 0, .6+3*dry), 56, 32 if view == 'main' else 47, 5)


def trim(view):
    board()
    tool = knife()
    camera((1.5, 0, 3.45), 51, 49 if view == 'main' else 61, 4)
    vegetables = [whole() for _ in range(3)]
    for i, (root, _, _) in enumerate(vegetables):
        root.location = ((i-1)*5.48, 0, R)
    key(tool, 1, (-4.2, -HALF, 6.7))
    for hit, side, index, drop in ((24, -1, 1, .24), (75, 1, 2, .11)):
        stroke(tool, hit, (1.35, side*HALF), 0, 3.76, 6.4, 26)
        for j, vegetable in enumerate(vegetables):
            piece = vegetable[index]
            for f in range(hit, hit+19):
                t = ease(f, hit, hit+18)
                key(piece, f, ((j-1)*3.9*t, side*(1.74+.17*j)*t, -drop*t))
    key(tool, 105, (-1, -3.4, 6.32))


def chop(view):
    board()
    tool = knife()
    cam = camera((0, 0, 0), 54)
    for f in FRAMES:
        detail = ease(f, 62, 78)-ease(f, 93, 105)
        frame_camera(cam, f, (-1+9*detail, -.1+1.24*detail, 1.65), 48-10*detail,
                     49 if view == 'main' else 62, 5)
    # Stalks and lobes cut across, with the stripped rosemary leaves in a
    # separate group so their narrow silver undersides remain distinguishable.
    for i in range(7):
        stroke(tool, 10+9*i, (-6, -1.65+(i+.5)*CHOP), 0, 2.54, 3.4, 9)
    for col in range(3):
        for i in range(8):
            x, y = -10.52+col*3.53, -1.65+i*CHOP
            piece = parsley_section((x, y, 0), i, col)
            hit = 10+9*min(6, i)
            key(piece, hit, piece.location, (0, 0, 0))
            key(piece, hit+7, (x+(col-1)*(.83+.29*(7-i))+.27*sin(i), y-1.08*(7-i), 0),
                (0, 0, .35*sin(2.4*i+col)))
    for row in range(3):
        hit = 77+10*row
        y = -2.35+row*3.64
        stroke(tool, hit, (7, y), 0, 2.83, 3.52, 10)
        for col in range(12):
            x = 4.13+col*.57
            for tip in (False, True):
                piece = needle(tip=tip, silver=(col+row)%3 == 2)
                key(piece, hit, (x, y, 0), (0, 0, 0))
                key(piece, hit+7, (x+(col-5.5)*.49, y-(2-row)*1.84-(0 if tip else 1.12), 0),
                    (0, 0, .32*sin(col*3.5+row+tip)))
    key(tool, 105, (3, 7, 4.8))
