"""Bake uncovered, set the dish on cork and take out a warm corner portion."""

from math import tau

from assets.cookware.gratin_dish import FLOOR, gratin_dish
from assets.cookware.plate import FLOOR as PLATE_FLOOR
from assets.cookware.plate import plate
from assets.cookware.trivet import trivet
from assets.ingredients.gratin import COLUMNS, CREAM, TOP, flakes, layers, sauce
from assets.utensils.fork import fork
from core.camera import camera
from core.materials import finish, linear, tint
from core.motion import ease, key, scale_at
from core.primitives import box, group
from core.timing import FRAMES
from effects.gratin_crust import crust
from effects.liquids import cut_liquid
from effects.steam import steam
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera

SET = '#ffcb68'
CORNER = 9


def bake_gratin(view):
    dish = gratin_dish()
    gold = crust(True)
    list(layers(dish, top_colors=[gold]*len(COLUMNS)))
    pool = sauce(dish)
    pool.active_material = tint(CREAM, [(34, CREAM), (66, SET)])
    for pat in flakes(dish):
        x, y, _ = pat.location
        for f in (35, 44, 58):
            melt = ease(f, 35, 58)
            key(pat, f, (x, y, TOP+.25-.32*melt))
            scale_at(pat, f, (1+.24*melt, 1+.29*melt, 1-melt))
    heat_curls(dish, TOP, start=71)
    bake(view, dish, size=37)


def _cut_surface():
    # Show the alternating potato and set cream at the exposed edges of
    # the serving. The wall is one unit high before scaling in sauce().
    filling = finish('Cut layers', SET, .38)
    nodes, links = filling.node_tree.nodes, filling.node_tree.links
    xyz = nodes.new('ShaderNodeSeparateXYZ')
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], xyz.inputs[0])
    phase = nodes.new('ShaderNodeMath')
    phase.operation = 'MULTIPLY'
    phase.inputs[1].default_value = tau*11.63
    links.new(xyz.outputs['Z'], phase.inputs[0])
    bands = nodes.new('ShaderNodeMath')
    bands.operation = 'COSINE'
    links.new(phase.outputs[0], bands.inputs[0])
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = linear('#ffe4a3')
    mix.inputs[2].default_value = linear('#d99e46')
    links.new(bands.outputs[0], mix.inputs[0])
    links.new(mix.outputs[0], nodes['Principled BSDF'].inputs['Base Color'])
    return filling


def _portion(dish):
    piece = group('Gratin serving', parent=dish)
    gold = crust(False)
    for _, i, disc in layers(dish, top_colors=[gold]*len(COLUMNS)):
        if i == CORNER:
            disc.parent = piece
            disc['body'] = piece.name
    # Separate the set cream on the same two cut planes as the potatoes.
    for owner, action in ((dish, 'DIFFERENCE'), (piece, 'INTERSECT')):
        fill = sauce(owner)
        fill.name = 'Set cream'
        fill.active_material = _cut_surface()
        cutter = box('Portion boundary', (8.15, -5.59, 2.4), (6, 6, 5), SET, parent=owner)
        cut_liquid(fill, cutter, action)
    return piece


def rest_and_serve(view):
    dish = gratin_dish()
    piece = _portion(dish)
    trivet()
    heat_curls(dish, TOP, end=84)
    x, y = COLUMNS[CORNER]
    vapour = steam(piece, x, y, TOP, 3.76, 2.1)
    scale_at(vapour, 1, (1,)*3)
    scale_at(vapour, 105, (.74,)*3)
    guest = plate(31)
    guest.location.z = -1.5
    tool = fork(piece)
    for tine in tool.children:
        if tine.name.startswith('Tine'):
            tine['insert_into'] = piece.name
            tine['insertion'] = (38, 95)
    cam = camera((0, 0, 5), 46)
    for f in FRAMES:
        rest = ease(f, 1, 16)
        key(dish, f, (0, 2.5*(1-rest), 5*(1-rest)))
        arrive = ease(f, 21, 37)
        dip = ease(f, 38, 50)-ease(f, 86, 95)
        withdraw = ease(f, 95, 105)
        tip = TOP+.23-3.04*dip+3*(1-ease(f, 33, 38))+1.8*withdraw
        key(tool, f, (x-.52+31*(1-arrive)+2*withdraw, y, tip),
            (0, -1.18+.45*withdraw, .16))
        up = ease(f, 51, 62)
        across = ease(f, 62, 76)
        down = ease(f, 76, 85)
        key(piece, f, ((31-x)*across, -y*across, 7.6*(up-down)+(PLATE_FLOOR-1.5-FLOOR)*down))
        width = 46 if view == 'main' else 50
        frame_camera(cam, f, (31*ease(f, 53, 83), -1, 4), width+14*up-18*down,
                     40 if view == 'main' else 56, 4)
