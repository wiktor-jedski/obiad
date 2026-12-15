"""Work butter into warm starch in three small additions, then lift a tasting portion."""

from math import atan2, cos, hypot, pi, sin

import bpy

from assets.cookware.trivet import trivet
from assets.ingredients.butter import GOLD, pat
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.grain_motion import stir_grains
from effects.liquids import liquid
from operations.crostini import frame_camera
from operations.grain_pan import CREAMY, bed, grain_pot, spice
from operations.rice_texture import REST, taste_rice
from operations.slide import slide, tip_board
from operations.spoon_work import stirring_spoon


def _melt_in(pan, board, row, col):
    release = 13+16*row+col
    hit = release+10
    x, y = 1.21+.53*row, 2.67*(col-1)
    radius, angle = hypot(x, y), atan2(y, x)
    chunk = pat(pan, (0, 0, 0), (1.19, 1.11, .96))
    slide(chunk, board, release, 1.27+4.15*row, y, .48, 0, (x, y, REST+.48), angle)
    butter = liquid(ball('Butter ribbon', (0, 0, 0), (.48, .85, .08), GOLD, pan))
    for f in range(hit, hit+24):
        u = ease(f, hit, hit+23)
        a = angle+3.46*u
        key(chunk, f, (radius*cos(a), radius*sin(a), REST+.48*(1-u)), (0, 0, a))
        scale_at(chunk, f, (1-u, 1-u, 1-u))
        key(butter, f, (radius*cos(a), radius*sin(a), REST+.095), (0, 0, a))
        size = sin(pi*u)**.5
        scale_at(butter, f, (size, size*(1+3*u), size))


def enrich(view):
    pan = grain_pot(heat=None)
    trivet()
    grains, core = bed(pan, REST, CREAMY)
    pan_steam(pan, warming=False)
    poses = tip_board(pan, 13, 47)
    board = next(part for part in pan.children if part.name == 'Maple board')
    key(board, 74, (42, 0, 13))
    for row in range(3):
        for col in range(3):
            _melt_in(pan, poses, row, col)
    stir_grains(grains, 14, 78, turns=3)
    paddle = stirring_spoon(14, 78, height=3.23, path=(2.51, 3.5), turns=3)
    approach = group('Left approach', (-1.84, 0, 0), pan)
    approach.rotation_euler.z = pi
    paddle.parent = approach
    key(approach, 78, (-1.84, 0, 0))
    key(approach, 92, (-32, 0, 0))
    taste_rice(core, REST, 63)
    tasting = bpy.data.objects['Tasting spoon']
    mount = group('Sample approach')
    tasting.parent = mount
    key(mount, 57, (0, -45, 0))
    key(mount, 69, (0, 0, 0))
    cam = camera((4, 0, 6), 49)
    for f in FRAMES:
        zoom = ease(f, 67, 104)
        frame_camera(cam, f, (4.72-1.6*zoom, 0, 5.61+1.12*zoom), 56-8*zoom,
                     49 if view == 'main' else 66)


def adjust(view):
    pan = grain_pot(-4.3, heat=None)
    trivet(-4.3)
    bed(pan, REST, CREAMY)
    pan_steam(pan, warming=False)
    spice(pan, REST)
    camera((.21, 0, 5.12), 55, 49 if view == 'main' else 64)
