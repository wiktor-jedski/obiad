"""Cross-cut scored onion halves, celery with leaves and carrot sticks; mince separately."""

from math import cos, sin

from assets.ingredients.aromatic_cuts import MINCE_PITCH, minced
from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.ingredients.celery import celery_leaf, stalk_piece
from core.motion import key
from core.primitives import box, group
from operations.cut import draw, spread, station


def chop_mirepoix(view):
    tool = station()
    hits = [(7+6*i, -5+i*DICE_PITCH, 6) for i in range(10)]
    fine = [(68+5*i, 8.18+i*MINCE_PITCH, 5) for i in range(7)]
    draw(tool, hits+fine, 4.5, initial_chops=len(hits+fine))
    key(tool, 105, (-1.9, 12.35, 3.8))
    for i in range(11):
        hit = hits[min(i, 9)][0]
        lane = hits[0][1]+(i-.5)*DICE_PITCH
        gap = (10-i)*.54
        for x in (-1.88, .18, 2.24):
            piece = stalk_piece() if i < 8 else celery_leaf(tier=i-8)
            piece.location = x, lane, 0
            spread(piece, hit, gap, .19 if i < 8 else 0, fan=.12*cos(x*3+i))
        if i >= 10:
            continue
        for j in range(5):
            piece = aromatic_die((-5.6, lane, 0), i%5, j, 5, 5, 2.72, '#edc274', onion=True)
            spread(piece, hit, gap, .19, fan=1.13*(2-j)-3.4+.12*sin(2*i+j))
        for j in range(3):
            stack = group('Carrot baton', (3.77+j*.99, lane, 0))
            for k in range(2):
                box('Carrot dice', (0, 0, .48+.96*k), (.99, DICE_PITCH, .96),
                    '#f67622' if j != 1 else '#ff9033', .072, stack)
            spread(stack, hit, gap, .22, fan=.62+.8*j+.17*sin(i+j))
    for side in (-1, 1):
        for i in range(8):
            y = fine[0][1]+(i-.5)*MINCE_PITCH
            hit = fine[min(i, 6)][0]
            for j in range(5):
                x = 2.25*side
                piece = minced((x, y, 0), i, 8, j, 5, ginger=False)
                key(piece, hit, piece.location)
                key(piece, hit+6, (x+side*2+(j-2)*.61+.08*sin(i+j), y-.16*(7-i), 0))
