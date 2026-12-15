"""Cut across two tomatoes, grate the four cut faces and set skins aside."""

from math import pi

from assets.cookware.board import board
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.tomato_pulp import RADIUS, grated_tomato, tomato_half
from assets.utensils.box_grater import box_grater
from assets.utensils.knife import knife
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from operations.crosscuts import stroke as draw
from operations.grate import stroke
from operations.prep_cut import cut_to_station


def _grate():
    dish = bowl().parent
    grater = box_grater((0, 0, 3.3))
    working_plane = group('Grating plane', grater.location)
    pulp = grated_tomato(dish, FLOOR, 8.86)
    progress = []
    for i in range(4):
        tomato = tomato_half()
        tomato['body'] = tomato.name
        tomato['role'] = 'soft'
        start = 27+i*18
        end = start+11
        side = -1 if i%2 else 1
        key(tomato, start-7, (side*(37+8*(i//2)), -7, 9.5), (.88, 0, 0))
        key(tomato, start-3, (side*7.5, -8, 11.6), (.32, 0, 0))
        for f, fraction in stroke(tomato, working_plane, start, end, cycles=2, bottom=6.9):
            scale_at(tomato, f, (1-.11*fraction, 1-.947*fraction, 1-.11*fraction))
            progress.append((f, (i+fraction)/4))
        for mesh in tomato.children_recursive:
            if mesh.name.startswith('Roma seed pockets'):
                hidden_at(mesh, end-1, False)
                hidden_at(mesh, end, True)
        key(tomato, end+4, (-side*10, -8.67, 8), (-1.36, 0, 0))
        key(tomato, end+8, (-side*17, -1.7+8.8*(i//2), -3.29), (-pi/2, 0, 0))
    for f, t in progress:
        scale_at(pulp, f, (t**.35, t**.35, t**.3))
    for f in FRAMES:
        key(grater, f, (0, 0, 3.3+38*ease(f, 100, 105)))


def grate_tomato(view):
    board()
    blade = knife()
    draw(blade, 9, (-1, 0), 0, 1.65, 8.66, 16)
    key(blade, 19, (0, 6, 9.8))
    for x in (-5.76, 2.27):
        for sign in (-1, 1):
            piece = tomato_half()
            for f in range(9, 20):
                t = ease(f, 9, 19)
                key(piece, f, (x, -sign*4.86*t, RADIUS), (1.26*t, 0, 0 if sign > 0 else pi))
    cut_to_station(20, ((0, 0, 2.7), 46, 39 if view == 'main' else 55, 2),
                   ((0, 0, 9.65), 51, 35 if view == 'main' else 48, 24), _grate)
