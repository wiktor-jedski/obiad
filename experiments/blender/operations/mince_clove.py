"""Strip a garlic clove and mince it separately on the same board."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.aromatic_cuts import MINCE_PITCH, minced
from assets.ingredients.garlic import clove
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.peel import _garlic_paper


def mince(view):
    board()
    root = group('Garlic clove')
    flesh = clove(root)
    for side in (-1, 1):
        _garlic_paper(root, side, 1 if side < 0 else 10, 21)
    for f in range(31, 42):
        t = ease(f, 31, 41)
        key(flesh, f, (-5*t, 0, 0), (0, 0, pi/2*t))
    hidden_at(flesh, 41, False)
    hidden_at(flesh, 42, True)
    tool = knife()
    key(tool, 32, (18, 8, 6))
    hits = [48+7*i for i in range(8)]
    for i, hit in enumerate(hits):
        stroke(tool, hit, (-5, MINCE_PITCH*(i-3.5)), 0, 1.63, 2.67, 7)
    key(tool, 105, (-4, 3.47, 2.8))
    for i in range(9):
        y = (i-4)*MINCE_PITCH
        hit = hits[min(i, 7)]
        for j in range(5):
            chip = minced((-5, y, 0), i, 9, j, 5, ginger=False)
            for part in chip.children:
                hidden_at(part, 41, True)
                hidden_at(part, 42, False)
            dx = .76*(j-2)+.32*sin(i+j)
            key(chip, hit, (-5, y, 0))
            key(chip, hit+7, (-5+dx, y-(8-i)*.65+.08*sin(j*3), 0))
    cam = camera((0, 0, 0), 21)
    for f in range(1, 106):
        t = ease(f, 25, 42)
        frame_camera(cam, f, (-1.9*t, 0, 1+1.6*t), 17+22*t, 49 if view == 'main' else 63, 4)
