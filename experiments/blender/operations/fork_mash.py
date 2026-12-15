"""Press the fillets into ridged flakes with the four tines of a fork."""

from math import sin

from assets.cookware.plate import FLOOR, plate
from assets.ingredients.anchovy import fillet
from assets.utensils.fork import fork
from core.camera import camera
from core.motion import ease, key


def mash_anchovies(view, *, layers=1):
    dish = plate(glaze='#f9ebce')
    tool = fork()
    for lane in range(3):
        y = 2.92*(1-lane)
        start = 10+26*lane
        for row in (-1, 1):
            for i in range(layers):
                x = -2+.36*sin(i+row+lane)
                yy = y+row*.73+.12*sin(2*i+lane)
                piece = fillet(dish, (x, yy, FLOOR+i*.38), phase=2*row+lane+i)
                for j, shape in enumerate(piece.data.shape_keys.key_blocks[1:]):
                    hit = start+13*j
                    for f in range(hit-3, hit+4):
                        shape.value = ease(f, hit-3, hit+3)
                        shape.keyframe_insert('value', frame=f)
                key(piece, start-3, piece.location)
                key(piece, start+16, (x, yy, FLOOR+i*.24))
        for j in range(2):
            hit = start+13*j
            x = -5.72+3.45*j
            top = FLOOR+.38*layers
            down = FLOOR+.21+.21*(layers-1)
            key(tool, hit-6, (x, y, top+2), (0, -.33, 0))
            key(tool, hit-3, (x, y, top+.16), (0, -.23, 0))
            key(tool, hit, (x, y, down), (0, -.145, 0))
            key(tool, hit+4, (x+2.35, y, down), (0, -.16, 0))
            key(tool, hit+7, (x+2.59, y, top+2), (0, -.33, 0))
    key(tool, 96, (6, 1, 5), (0, -.57, .17))
    key(dish, 84, dish.location)
    key(dish, 104, (-5, 1, 0))
    camera((.8, 0, 1.7), 45 if view == 'high' else 41, 66 if view == 'high' else 48, 4)
