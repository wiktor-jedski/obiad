"""Draw through the link, roll onto the split faces, dice both meats in separate lanes."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.kielbasa import PITCH, die, link_section
from assets.ingredients.pancetta import COLS, ROWS, layers, slab
from assets.ingredients.pancetta import PITCH as BACON
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke

# Fine dice for folding into the 2.2 cm pasta squares, from the board to the plate.
BACON_SCALE = 1.3/BACON
SAUSAGE_SCALE = 1.4/PITCH


def _change(obj, hit, hidden):
    hidden_at(obj, hit-1, not hidden)
    hidden_at(obj, hit, hidden)


def cut_link(tool, start, end, *, x, y, scale=1):
    unit = (end-start)/26
    split, turn = start+round(2*unit), start+round(13*unit)
    across = [start+round(i*unit) for i in (18, 21, 24)]
    batch = group('Turn split link', (x, y, 0))
    batch.scale = (scale,)*3
    link = link_section(batch)
    link.location.z = PITCH
    _change(link, split, True)
    key(tool, start, (x-2, y, 4.8), (0, 0, 0))
    stroke(tool, split, (x, y), 0, 2, 4.8, 3*unit)
    for side, u in ((-1, 8), (1, 11)):
        hit = start+round(unit*u)
        lane = side*(PITCH+.26)
        stroke(tool, hit, (x, y+lane*scale), 0, 2, 4.8, 3*unit)
        half = link_section(batch, half=True)
        _change(half, split, False)
        _change(half, hit, True)
        for f in range(split, start+round(6*unit)+1):
            a = -side*pi/2*(1-ease(f, split, start+round(6*unit)))
            key(half, f, (0, lane*cos(a), PITCH*abs(sin(a))), (a, 0, 0))
        for flank in (-1, 1):
            for i in range(4):
                piece = die(batch, side=flank)
                piece['body'] = piece.name
                _change(piece, hit, False)
                px, py = (i-1.5)*PITCH, lane+flank*.5*PITCH
                key(piece, hit, (px, py, 0))
                py += .14*flank
                key(piece, hit+2*unit, (px, py, 0))
                cut = across[min(i, 2)]
                key(piece, cut, (px, py, 0), (0, 0, 0))
                free = 3-i
                key(piece, min(end, cut+4*unit), (px-.77*free, py*(1+.14*free), 0),
                    (0, 0, .062*free*sin(i+side-flank)))
    key(batch, turn, rot=(0, 0, 0))
    key(batch, across[0]-1.5*unit, rot=(0, 0, pi/2))
    for i, hit in enumerate(across):
        stroke(tool, hit, (x, y+(i-1)*PITCH*scale), 0, 2, 4.8, 3*unit)
    key(tool, end, (x-.7, y+PITCH*scale, 4.8))


def dice_meats(view):
    board()
    tool = knife()
    key(tool, 1, (-9, -4.25, 4.75))
    x, y = -8.13, -2.63
    batch = group('Turn bacon strips', (x, y, 0))
    batch.scale = (BACON_SCALE,)*3
    key(batch, 19, rot=(0, 0, 0))
    key(batch, 27, rot=(0, 0, pi/2))
    colors = layers()
    for i in range(ROWS-1):
        stroke(tool, 8+8*i, (x, y+(i-.5)*BACON*BACON_SCALE), 0, 2.6, 4.75, 8)
    for j in range(COLS-1):
        stroke(tool, 31+6*j, (x, y+(j-1.5)*BACON*BACON_SCALE), 0, 2.6, 4.75, 6)
    for i in range(ROWS):
        for j in range(COLS):
            piece = slab(batch, colors, i, j)
            hit = 8+8*min(i, 1)
            px, py = (j-2)*BACON, (i-1)*BACON
            key(piece, hit, (px, py, 0))
            py += (i-1)*.52
            key(piece, hit+4, (px, py, 0))
            hit = 31+6*min(j, 3)
            key(piece, hit, (px, py, 0), (0, 0, 0))
            key(piece, hit+6, (px-.84*(4-j), py+.23*sin(j*2.9+i), 0), (0, 0, .08*sin(i-j)))
    cut_link(tool, 57, 103, x=4.2, y=5.38, scale=SAUSAGE_SCALE)
    camera((1.45, .2, 2.83), 52, 44 if view == 'main' else 59, 5)
