"""Rinse and blot pepper halves. Crosscut fine strips before dicing a larger onion."""

from math import pi, sin

from mathutils.bvhtree import BVHTree

from assets.cookware.board import board
from assets.ingredients.onion_grid import COUNT, PITCH, onion_grid
from assets.ingredients.pepper_halves import HEIGHT, half
from assets.ingredients.red_pepper_dice import red_die
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.pat_dry import pat_dry
from operations.wash_produce import rinse_row


def blot(view):
    heights = {f: -8 for f in FRAMES}
    for i, side in enumerate((-1, 1)):
        shell = half('Clean pepper')
        shell.rotation_euler.y = pi
        patch = BVHTree.FromPolygons([(-v.co.x, v.co.y, HEIGHT-v.co.z) for v in shell.data.vertices],
                                     [tuple(p.vertices) for p in shell.data.polygons])
        track = {}
        for f in FRAMES:
            shift = 4-8*ease(f, 17, 33)
            dry = ease(f, 48, 65)
            x = side*4+shift+(18-shift)*dry
            y = 1.53*sin(f*.22)*(1-dry)
            bottom = -4.25*(1-dry)
            key(shell, f, (x, y, bottom+HEIGHT))
            hit = patch.ray_cast((-x, .36-y, 8), (0, 0, -1))[0]
            if hit:
                heights[f] = bottom+hit.z-.04
            track[f] = (x+side*3.35, y, bottom+.13)
        runoff(track, 10+i*20, 34+i*20)
        for j in range(7):
            u, v = 1.27*sin(j*3.71), j*.84-2.52
            h = patch.ray_cast((u, v, 8), (0, 0, -1))[0].z
            drop = liquid(ball('Clear beads', (-u, v, HEIGHT-h), (.16, .22, .15), '#98def6', shell))
            for f, size in ((9+i*19, 0), (15+i*19, 1), (70+15*i, 1), (74+15*i, 0)):
                scale_at(drop, f, (size,)*3)
    rinse_row(2, 42, heights.__getitem__)
    towel = pat_dry((18, 0, HEIGHT), 14, 8, 66, 104, water=True)
    key(towel, 51, (33, 5, 15))
    key(towel, 102, (27, 1, 7.5))
    key(towel, 104, (41, 2, 8))
    cam = camera((0, 0, 0), 34)
    for f in FRAMES:
        t = ease(f, 46, 65)
        frame_camera(cam, f, (18*t, 0, 3.44), 34-4*t, 34 if view == 'main' else 49, 4)


def dice(view):
    board()
    tool = knife()
    camera((.7, 0, 2.64), 51, 42 if view == 'main' else 62, 4)
    for row in range(10):
        hit = 7+5*min(row, 8)
        y = -4+row*.765
        if row < 9:
            stroke(tool, hit, (-6, y+.3825), 0, 2.4, 3.1, 5)
        for col in range(10):
            x = -6+(col-4.5)*.828
            cut = red_die(None, (x, y, 0))
            key(cut, hit, cut.location, (0, 0, 0))
            finish_x = -10.75+(col-4.5)*1.21+.11*sin(row*2+col)
            finish_y = -10.7+row*1.35+.17*sin(col*3+row)
            key(cut, hit+6, (finish_x, finish_y, 0), (0, 0, .36*sin(col*3+row)))
    key(tool, 52, (-4, 4, 5.3))
    onion = group('Scored onion half', (2.1, 7.3, 0))
    for i in range(COUNT-1):
        stroke(tool, 59+8*i, (1.5, 7.3+(i+1-COUNT/2)*PITCH), 0, 2, 4.43, 8)
    for row, col, layer, piece in onion_grid(onion):
        hit = 59+8*min(row, COUNT-2)
        x, y, z = piece.location
        for f in range(hit, hit+7):
            move = ease(f, hit, hit+5)
            fall = ease(f, hit+3, hit+6)
            dx = -1.42+(col-2.5)*.51+10.4*layer+.14*sin(2*row+col)
            dy = -9.32+row*1.44+.36*sin(col*2+row)
            key(piece, f, (x+move*dx, y+move*dy, z*(1-fall)), (0, 0, .17*fall*sin(row+col)))
