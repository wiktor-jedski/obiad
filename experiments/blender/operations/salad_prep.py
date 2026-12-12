"""Draw across the salad vegetables; chop the sprigs with short, vertical strokes."""

from math import sin

from assets.ingredients.salad_sections import (
    BITE,
    CHOP,
    ROUND,
    parsley_section,
    pepper_bite,
    salad_round,
    tomato_bite,
)
from core.motion import key
from operations.cut import draw, spread, station


def slice_salad(view):
    tool = station()
    strikes = [(12+13*i, .66+(i+.5)*ROUND, 13) for i in range(7)]
    draw(tool, strikes, 5.8)
    for column, x in enumerate((-6.88, -3.11, 1.45)):
        for i in range(8):
            piece = salad_round((x, .66+i*ROUND, 0), i, bulb=column == 2)
            count = 7-i
            gap = count*(1.55+.074*column)+.22*sin(i+column)
            spread(piece, strikes[min(i, 6)][0], gap, min(.51+.06*sin(i), count*.265),
                   fan=(column-1)*count*1.14+.27*sin(i*1.18+column)*min(count, 1))


def cut_bites(view):
    tool = station()
    strikes = []
    for make, row, start, shift in ((tomato_bite, -2.25, 16, -3.2), (pepper_bite, 4.82, 61, -.24)):
        hits = [start, start+21]
        strikes.extend((hit, row+BITE*(i-.5), 21) for i, hit in enumerate(hits))
        for x, direction in ((-5.01, -1), (2.05, 1)):
            for i in range(3):
                for side in (-1, 1):
                    piece = make((x, row+(i-1)*BITE, 0), i, side)
                    gap = (1-i)*1.69-shift+.19*sin(i+direction+side)
                    spread(piece, hits[min(i, 1)], gap, .38 if gap > 1.15 else 0.,
                           delay=2 if i == 2 and gap > 0 else 0,
                           fan=direction*(1.9+(2-i)*.94)+side*(1.1+.44*sin(i+side)))
    draw(tool, strikes, 6.5)


def chop_parsley(view):
    tool = station()
    strikes = [(12+13*i, -2.8+(i+.5)*CHOP, 13) for i in range(7)]
    draw(tool, strikes, 3.52, initial_chops=len(strikes))
    for column, x in enumerate((-6.9, -3.46, 0, 3.44)):
        for i in range(8):
            y = -2.8+i*CHOP
            piece = parsley_section((x, y, 0), i, column)
            hit = strikes[min(i, 6)][0]
            key(piece, hit, piece.location, (0, 0, 0))
            dx = (column-1.5)*(.87+.52*(7-i))+.93*sin(i*2.1+column)
            angle = .62*sin(3*column+1.79*i)
            key(piece, hit+7, (x+dx, y-1.12*(7-i)+.25*sin(i+column), 0), (0, 0, angle))
