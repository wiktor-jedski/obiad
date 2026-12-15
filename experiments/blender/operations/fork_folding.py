"""Split the crusted feta with a pair of steel forks."""

from math import pi, sin

from mathutils import Vector

from assets.utensils.fork import fork
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES
from operations.baked_feta import CURD, filled_dish
from operations.roast_vegetables import TOP


class Pick:
    """Origin midway between the points of the four tines."""

    def __init__(self, side):
        self.tool = fork()
        self.angles = (0, -1.21, -pi/4 if side > 0 else -3*pi/4)
        self.windows = {}

    def engage(self, piece, start, end):
        self.windows[piece.name] = (start, end)
        for tooth in self.tool.children:
            if tooth.name.startswith('Tine'):
                tooth['insertions'] = self.windows


def opened_curd(i, j):
    return Vector((2.72*i, (3.17+.13*sin(i))*j, TOP))


def split_feta(view):
    _, _, cheese, *_ = filled_dish(baked=True, crack=17)
    for (i, j), piece in cheese.items():
        start = piece.location.copy()
        end = opened_curd(i, j)
        for f in FRAMES:
            pull = ease(f, 21, 46)
            split = ease(f, 67, 94)
            key(piece, f, start+Vector(((end.x-start.x)*pull, (end.y-start.y)*split, 0)),
                (0, 0, .081*sin(i+4*j)*split))
    for side in (-1, 1):
        pick = Pick(side)
        pick.engage(cheese[2*side, -1], 17, 54 if side > 0 else 100)
        if side > 0:
            pick.engage(cheese[2*side, side], 61, 100)
        for f in FRAMES:
            x = side*2*(CURD+(2.72-CURD)*ease(f, 21, 46))
            y = -CURD+CURD*(side+1)*ease(f, 54, 60)
            y += side*(3.17+.13*sin(2*side)-CURD)*ease(f, 67, 94)
            up = 1-ease(f, 1, 20)+ease(f, 46, 54)-ease(f, 60, 67)+ease(f, 94, 105)
            key(pick.tool, f, (x, y, TOP+2.6-.41+5.25*up), pick.angles)
    camera((0, 0, 8.67), 42, 49 if view == 'main' else 64, 5)
