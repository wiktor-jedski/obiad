"""Split three long peppers and scoop out their cores, then cross-chop aromatics."""

from math import cos, pi, sin
from random import Random

from assets.cookware.board import board
from assets.ingredients.aji import RADIUS, pepper_die, pepper_half
from assets.ingredients.aromatic_cuts import MINCE_PITCH, minced
from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.utensils.corer import corer
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from operations.cut import draw

X = -2.13


def _scrape(spoon, y, pith, start):
    # Draw against the curved floor before lifting the freed core over the tip.
    for dt, x, height in ((0, -3.36, 3.8), (2, -3.36, .44), (5, .15, .55),
                           (6, 1.53, .78), (8, 6.77, 2.97), (9, 10.1, 3.2)):
        key(spoon, start+dt, (X+x, y, height))
    for dt, dx, dz in ((2, 0, 0), (5, 2.18, .64), (6, 3.65, 1.11),
                       (8, 10.32, 3.14), (9, 13.41, 2.75), (12, 14.37, 1.41-RADIUS)):
        key(pith, start+dt, (dx, 0, dz), (0, 0, .14*sin(y)*ease(dt, 9, 12)))


def clean_peppers(view):
    board()
    blade = knife()
    hits = [(9+i*11, (i-1)*7.76, 11) for i in range(3)]
    draw(blade, hits, 4.77)
    key(blade, 42, (-46, 7.76, 6.1))
    for item in blade.children:
        hidden_at(item, 42, False)
        hidden_at(item, 43, True)
    spoon = corer()
    key(spoon, 28, (8.59, -9.67, 4))
    for index, (hit, lane, _) in enumerate(hits):
        for side in (-1, 1):
            half, pith = pepper_half()
            for f in range(hit, hit+10):
                t = ease(f, hit, hit+9)
                y = lane+side*1.91*sin(t*pi/2)
                key(half, f, (X, y, RADIUS), (side*(1-t)*pi/2, 0, 0))
            _scrape(spoon, y, pith, 37+(index*2+(side > 0))*11)
    key(spoon, 105, (8.5, 8.95, 4.2))
    camera((.5, 0, 3.64), 47, 50 if view == 'main' else 68, 3)


def _onion(strokes):
    # Two pre-scored halves, cut across the layers.
    for half in range(2):
        for i in range(5):
            row = half*5+i
            hit, lane, _ = strokes[row]
            for j in range(6):
                piece = aromatic_die((-5.77, lane-DICE_PITCH/2, 0), i, j, 5, 6, 2.89,
                                     '#d888a4', onion=True)
                x, y, z = piece.location
                key(piece, hit, (x, y, z), (0, 0, 0))
                shift = -3.34+(2.5-j)*1.13+.28*sin(i*3+j)
                key(piece, hit+7, (x+shift, y-.7*(10-row)+.15*sin(i+j), 0),
                    (0, 0, .125*sin(row+j)))


def _peppers(strokes):
    # Flatten the cleaned walls into narrow stacks of strips. The separated
    # pieces have the same skin, cut edge and thickness as the incoming strips.
    rng = Random(71)
    for row, (hit, lane, _) in enumerate(strokes[:12]):
        for column in range(4):
            for tier in range(2):
                x = -2.07+.85*column
                y = lane-.45
                piece = pepper_die(None, (x, y, tier*.64))
                key(piece, hit+1, piece.location, (0, 0, 0))
                target = (-2.67+column*1.85+tier*.92+rng.uniform(-.041, .041),
                          y-.62*(12-row)+rng.uniform(-.26, .26), 0)
                key(piece, hit+6, (target[0], target[1]+.05, tier*.64))
                key(piece, hit+8, target, (0, 0, .095*sin(4*row+column)))


def _garlic(strokes):
    for row in range(12):
        hit, lane, _ = strokes[row]
        for column in range(2):
            x = 2.43+column*3.1
            for section in range(2):
                i = 2*(row%3)+section
                for j in range(4):
                    y = lane-MINCE_PITCH*(1.5-section)
                    piece = minced((x, y, 0), i, 6, j, 4, ginger=False)
                    key(piece, hit, piece.location, (0, 0, 0))
                    dx = 4.12+column*1.95+.54*(j-1.5)+.19*sin(2*row+j)
                    xy = (x+dx, y-.61*(12-row)+.29*section+.062*cos(3*j+row))
                    key(piece, hit+5, (*xy, 0), (0, 0, .13*sin(i+j)))
                    if row >= 9 and column == 1:
                        # Keep a small, distinct portion for the garlic rice.
                        key(piece, 91, (*xy, 0))
                        key(piece, 103, (xy[0]+2.71, xy[1]+1.72, 0))


def mince_aromatics(view):
    board()
    blade = knife()
    strokes = [(8+i*7, -3.51+DICE_PITCH*i, 7) for i in range(12)]
    draw(blade, strokes, 4.61, initial_chops=len(strokes))
    _onion(strokes)
    _peppers(strokes)
    _garlic(strokes)
    key(blade, 105, (-4.2, 9.18, 3.24))
    camera((0, 0, 3.87), 48, 45 if view == 'main' else 66, 6)
