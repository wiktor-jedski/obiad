"""Drop butter from a moving board, always releasing the leading flakes first."""

from mathutils import Vector

from assets.cookware.gratin_dish import gratin_dish
from assets.ingredients.gratin import flakes, layers, sauce
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.slide import slide


def scatter_butter(view):
    dish = gratin_dish()
    list(layers(dish))
    sauce(dish)
    board = transfer_board()
    poses = {}
    for f in FRAMES:
        reach = ease(f, 1, 21)
        leave = ease(f, 84, 105)
        x = -4.25+14*(1-reach)+sum(5.15*ease(f, first, first+11) for first in (29, 47, 65))
        lip = Vector((x+4.4*leave, 0, 9.54+1.23*(1-reach+leave)))
        tilt = .48*(reach-leave)
        poses[f] = lip, tilt
        key(board, f, lip, (0, -tilt, 0))
    for i, piece in enumerate(flakes(dish)):
        column, row = divmod(i, 3)
        slide(piece, poses, 24+18*column+2*row, 1.64+3.03*column, 3.49*(row-1), .25,
              0, piece.location.copy(), piece.rotation_euler.z, clearance=1.38)
    camera((7.78, 0, 6), 49, 45 if view == 'main' else 59, 5)
