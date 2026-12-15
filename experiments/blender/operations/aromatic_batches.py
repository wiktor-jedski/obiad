"""Chop garlic and successive pairs of onion halves on one fixed board."""

from math import sin

from assets.cookware.board import board
from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import key
from operations.cut import draw


def _row(x, y, hits, offset, *, onion):
    width, columns = (3.17, 7) if onion else (1.51, 5)
    shade = '#eedab0' if onion else '#fff0bd'
    rows = len(hits)+1
    for i in range(rows):
        hit = hits[min(i, rows-2)]
        loc = x, y+(i+.5)*DICE_PITCH, 0
        for j in range(columns):
            chip = aromatic_die(loc, i, j, rows, columns, width, shade, onion=onion)
            spread = (columns//2-j)*(1.12 if onion else .56)
            stagger = .84*sin(4.52*i+x)+.32*sin(j*4.2+1.3*i)
            # Tip the pieces toward the cook onto the front edge of the cut.
            tilt = .36 if onion else .24
            step = x+offset+spread+stagger, loc[1]-.245*(rows-1-i), .53*sin(tilt)
            key(chip, hit, loc, (0, 0, 0))
            key(chip, hit+6, step, (tilt, 0, 0))


def chop_batches(view, *, bulbs, cloves):
    board()
    camera((.2, .75, 3.4), 52, 47 if view == 'main' else 63, 5)
    period = 86/(3+4*bulbs)
    strokes = []
    for batch in range(bulbs+1):
        onion = batch > 0
        rows = 5 if onion else 4
        # Front row first. The last row has room for the lifted knife at the back.
        y = 12.05-(bulbs-batch)*6.52-rows*DICE_PITCH
        hits = [round(10+period*(len(strokes)+i)) for i in range(rows-1)]
        strokes.extend((hit, y+(i+1)*DICE_PITCH, round(period)) for i, hit in enumerate(hits))
        lanes = 2 if onion else cloves
        for lane in range(lanes):
            index = lane-(lanes-1)/2
            x = -1.12+index*(6.78 if onion else 3.55)
            _row(x, y, hits, index*(8.86 if onion else 3.7), onion=onion)
    draw(knife(), strokes, 4.86, initial_chops=len(strokes))
