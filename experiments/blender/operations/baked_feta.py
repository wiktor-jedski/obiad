"""Set a full slab on the coated vegetables and bake the uncovered dish until golden."""

from math import cos, pi, radians, sin

from mathutils import Vector

from assets.appliances.oven import RACK, oven
from assets.ingredients.feta import feta
from assets.ingredients.hokkaido import DIE
from core.camera import camera
from core.materials import finish, linear, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import box, group
from core.timing import FRAMES
from effects.steam import steam
from operations.roast_vegetables import PITCH, TOP, oil_pass, sprinkle, vegetable_bed

CURD = 2.28


def _crust(baking):
    """Browning starts at the dry high spots and leaves a creamy centre."""
    material = finish('Golden crust', '#fffbed', .34)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 5.3
    noise.inputs['Detail'].default_value = 3.9
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .32
    ramp.color_ramp.elements[0].color = linear('#fff2c3')
    ramp.color_ramp.elements[1].position = .69
    ramp.color_ramp.elements[1].color = linear('#a8450c')
    ramp.color_ramp.elements.new(.55).color = linear('#ffbf56')
    links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = linear('#fffbed')
    links.new(ramp.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes['Principled BSDF'].inputs['Base Color'])
    mix.inputs[0].default_value = 1
    if baking:
        for f, value in ((40, 0), (70, 1)):
            mix.inputs[0].default_value = value
            mix.inputs[0].keyframe_insert('default_value', frame=f)
    return material


def _coated(*, baked, baking, placing):
    dish, upper, aromatics = vegetable_bed(roasted=baked, bake=baking)
    sprinkle(upper, PITCH, cheese=False, animate=False)
    oil_pass(upper, PITCH, cheese=False, animate=False)
    for item in upper.values():
        item.rotation_euler.z += pi
        # Press the spice grains flat into the oil as the block seats.
        for detail in item.children:
            if detail.get('role') != 'particle':
                continue
            if placing:
                key(detail, 65, detail.location, detail.rotation_euler)
                scale_at(detail, 65, (1, 1, 1))
            detail.location.z = DIE+.008
            detail.rotation_euler.x = detail.rotation_euler.y = 0
            detail.scale.z = .064
            if placing:
                key(detail, 79, detail.location, detail.rotation_euler)
                scale_at(detail, 79, detail.scale)
    return dish, upper, aromatics


def filled_dish(*, placing=False, season=False, oil=False, baking=False, baked=False, crack=None):
    dish, upper, aromatics = _coated(baked=baked, baking=baking, placing=placing)
    slab = group('Feta slab', parent=dish)
    top = tint('#fffbed', [(40, '#fffbed'), (70, '#ffdfa3')]) if baking else '#fffbed'
    crust = _crust(baking) if baking or baked else None
    if not baked or crack:
        solid = box('Feta block', (0, 0, TOP+1.3), (11.4, 6.84, 2.6),
                    '#ffdfa3' if baked else top, .19, slab)
        solid['body'] = slab.name
        if crust:
            solid.data.materials.append(crust)
            for face in solid.data.polygons:
                if face.normal.z > .9:
                    face.material_index = 1
        if crack:
            hidden_at(solid, 1, False)
            hidden_at(solid, crack, True)
    items = {}
    if baked:
        for piece, center in feta(block=True):
            piece.parent = slab
            piece['body'] = piece.name
            piece.location = (*center, TOP)
            piece.data.materials.append(crust)
            piece.data.polygons[1].material_index = 1
            items[round(center.x/CURD), round(center.y/CURD)] = piece
            if crack:
                hidden_at(piece, 1, True)
                hidden_at(piece, crack, False)
    elif not placing:
        for i in range(-2, 3):
            for j in range(-1, 2):
                patch = group('Seasoning patch', (i*CURD, j*CURD, TOP), slab)
                patch['body'] = slab.name
                items[i, j] = patch
    if not placing:
        sprinkle(items, CURD, cheese=True, animate=season)
        if not season:
            oil_pass(items, CURD, cheese=True, animate=oil)
    if baked or baking:
        for i in (-1, 0, 1):
            curl = steam(dish, 6*i, 1.94, 8.16, 5.86, 2*i)
            if baking:
                scale_at(curl, 70, (0,)*3)
                scale_at(curl, 86, (1,)*3)
    return dish, slab, items, upper, aromatics


def place_feta(view):
    _, slab, *_ = filled_dish(placing=True)
    key(slab, 1, (10, 2.82, 10.83), (.15, .16, -.44))
    key(slab, 42, (.71, .42, 8.52), (.08, .08, -.11))
    key(slab, 68, (0, 0, 1.06), (0, 0, 0))
    key(slab, 87, (0, 0, 0))
    camera((.93, 0, 9.16), 44, 47 if view == 'main' else 62, 6)


def season_feta(view):
    filled_dish(season=True)
    camera((2.3, 0, 9.2), 44, 44 if view == 'main' else 61, 8)


def drizzle_feta(view):
    filled_dish(oil=True)
    camera((4.58, 0, 9.12), 51, 45 if view == 'main' else 59, 6)


def bake_feta(view):
    _, door = oven()
    dish, *_ = filled_dish(baking=True)
    cam = camera((0, -24, 20), 50, 49, 10)
    for f in FRAMES:
        travel = ease(f, 15, 33)-ease(f, 71, 88)
        closed = ease(f, 34, 45)-ease(f, 58, 70)
        key(door, f, rot=(pi/2*(1-closed), 0, 0))
        key(dish, f, (0, -24+43*travel, RACK+1.5*(1-travel)))
        wide = ease(f, 1, 15)-ease(f, 88, 104)
        target = Vector((0, -24*(1-wide), 19.22+2.78*wide))
        width = 46+60*wide
        el = radians((48 if view == 'main' else 61)*(1-wide)+7*wide)
        az = radians(10+2*wide)
        direction = Vector((cos(el)*sin(az), -cos(el)*cos(az), sin(el)))
        key(cam, f, target+direction*width*3, (-direction).to_track_quat('-Z', 'Y').to_euler())
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale', frame=f)
