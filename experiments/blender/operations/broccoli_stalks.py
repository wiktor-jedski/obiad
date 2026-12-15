"""Draw across the peeled stalks from the thin ends of the branches."""

from assets.cookware.board import board
from assets.ingredients.broccoli_stem import LENGTHS, PITCH, stem_piece
from assets.utensils.knife import knife
from core.camera import camera
from operations.cut import draw, spread
from operations.peel import peel_roots


def peel(view):
    peel_roots(view, row=tuple(zip(LENGTHS, (-10.5, -3.8, 3.2, 9.8))))


def chop(view):
    board()
    strikes = [(18+32*i, -.91+i*PITCH, 27) for i in range(3)]
    draw(knife(), strikes, 4.2)
    for lane, (root, x) in enumerate(zip(LENGTHS, (-7.15, -3.25, .48, 3.7))):
        count = round(root.length/PITCH)
        for i in range(count):
            piece = stem_piece(root, i)
            piece.location = x, -.91+(i-.5)*PITCH, 0
            n = count-i-1
            spread(piece, strikes[min(i, count-2)][0], n*2.35, min(.68, n*.42), fan=(lane-1.6)*n*.92)
    camera((.21, -.51, 2.82), 44, 49 if view == 'main' else 64, 5)
