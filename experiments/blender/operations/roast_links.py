"""Seat curved sausages on the measured apple surfaces. Paint and bake the open dish."""

from math import pi

import bpy

from assets.cookware.board import board
from assets.cookware.mixing_bowl import mixing_bowl
from assets.ingredients.white_sausage import GLAZE, HEIGHT, bow, white_sausage
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.pastry_brush import pastry_brush
from core.camera import camera
from core.geometry import Surface
from core.materials import tint
from core.motion import ease, key
from core.timing import FRAMES
from operations.apple_roaster import FRUIT_Z, apple_bed
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.honey_mustard import marinade
from operations.score_links import board_spot
from operations.tong_carry import carry

BOARD_X = -39.5
BOWL_X = -24.1


def _paint(i):
    start = 10+20*i
    return [(f, 6.24-12.48*ease(f, start, start+7)) for f in range(start, start+8)]


def _arrangement(*, painting=False, baking=False):
    dish = apple_bed(baking=baking)
    fruit = [c for c in dish.children_recursive if c.name.startswith('Apple flesh')]
    links = []
    for i in range(5):
        link = white_sausage(dish, glaze=_paint(i) if painting else None, bake=baking)
        link.location.x = (i-2)*4.69
        links.append(link)
    graph = bpy.context.evaluated_depsgraph_get()
    settled = [Surface.evaluated(c, graph) for c in fruit]
    for link in links:
        surface = Surface.evaluated(link.children[0], graph)
        link.location.z = surface.drop(FRUIT_Z, settled)
    return dish, links


def place_links(view):
    _, links = _arrangement()
    board().location.x = BOARD_X
    handle, _, jaws = grill_tongs('for sausages')
    for n, link in enumerate(reversed(links)):
        start = 5+20*n
        x, y, _ = board_spot(4-n)
        source = (BOARD_X+x, 0)
        final = (link.location.x, link.location.z)
        next_x, next_y, _ = board_spot(3-n)
        for f in range(start-3 if n else 1, start+14):
            t = f-start
            px, z = carry(t, 10, source, final, 13.1)
            py = y*(1-ease(t, 2, 8))
            key(link, f, (px, py, z))
            if t < 0:
                z += 8.48*(1-ease(t, -3, -1))
                open_by = 1-ease(t, -1, 0)
            else:
                open_by = ease(t, 10, 11)
                z += (8.48-final[1])*ease(t, 11, 13)
            # The paddle's lower corner sits 1.66 cm below its pivot after
            # closing. Grip just above the widest part of the link.
            key(handle, f, (px, py, z+4.04), (-pi/2, 0, 0))
            for side, jaw in zip((-1, 1), jaws):
                key(jaw, f, rot=(0, 0, side*(.1667-.0027*open_by)))
        if n < 4:
            key(handle, start+17, (BOARD_X+next_x, next_y, 12.52))
        else:
            key(handle, 105, (px, 17, 39))
    cam = camera((0, 0, 0), 86)
    for f in FRAMES:
        detail = ease(f, 97, 105)
        frame_camera(cam, f, (-20*(1-detail), 0, 7.7-3*detail), 85-45*detail,
                     (43 if view == 'main' else 56)+14*detail, 3)


def brush_links(view):
    _, links = _arrangement(painting=True)
    bowl = mixing_bowl()
    bowl.location.x = BOWL_X

    def used(f):
        return sum(ease(f, 3+20*i, 6+20*i) for i in range(5))/5

    marinade(bowl, brush=used)
    brush = pastry_brush(wide=True)
    for child in brush.children:
        if child.name.startswith('Bristle'):
            child.active_material = tint(GLAZE, [(2, '#ffc161'), (6, GLAZE)])
    for i, link in enumerate(links):
        first = 10+20*i
        x, _, z = link.location
        key(brush, first-9, (BOWL_X, 0, 10.77))
        key(brush, first-7, (BOWL_X, 0, .63))
        key(brush, first-5, (BOWL_X, 0, 11.85))
        key(brush, first-2, (x, 5.86, 11.85))
        for f, y in _paint(i):
            reach = 5.86*y/6.24
            height = HEIGHT-.14*ease(abs(reach), 4.65, 5.86)
            key(brush, f, (x+bow(reach), reach, z+height), (0, 0, pi/2))
        key(brush, first+8, (x, -4.46, 11.85))
    key(brush, 105, (14.2, -2.6, 14.41))
    camera((-5.7, 0, 8.4), 55, 60 if view == 'main' else 69, 3)


def bake_links(view):
    dish, _ = _arrangement(baking=True)
    bake(view, dish, size=44)
    heat_curls(dish, 7.9, start=71)
