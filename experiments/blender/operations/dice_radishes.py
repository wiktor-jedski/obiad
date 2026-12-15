"""Split the roasted bulbs, lay both halves flat, then crosscut the scored faces."""

from math import cos, pi, sin

from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.ingredients.red_radish import ROASTED
from core.motion import ease, key
from operations.cut import draw, station


def dice(view):
    knife = station()
    strikes = [(15, 0, 18)]
    for side, first in ((-1, 41), (1, 78)):
        lane = side*4.29
        strikes.extend((first+16*i, lane+(i-.5)*DICE_PITCH, 16) for i in range(2))
        for col in range(3):
            x = -2+(col-1)*4.37
            for i in range(3):
                dy = (i-1)*DICE_PITCH
                for j in range(3):
                    piece = aromatic_die((x, dy, 0), i, j, 3, 3, 1.52, ROASTED, onion=True)
                    piece.name = 'Radish segment'
                    piece.children[0].name = 'Diced radish'
                    for f in range(15, 33):
                        t = ease(f, 15, 32)
                        a = -side*pi/2*(1-t)
                        pos = x, (lane+dy)*cos(a)+side*.09*(1-t), 1.62*abs(sin(a))+dy*sin(a)
                        key(piece, f, pos, (a, 0, 0))
                    hit = first+16*min(i, 1)
                    key(piece, hit, piece.location)
                    shift = 1.79*(1-j)+(col-1)*(2.24+.32*(2-i))
                    gap = (2-i)*1.78+.21*sin(i+j+col)
                    key(piece, hit+10, (x+shift, lane+dy-gap, 0))
    draw(knife, strikes, 4.85)
