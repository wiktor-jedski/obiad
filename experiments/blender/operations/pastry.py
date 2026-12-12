"""Shaping dough on a lightly floured board."""

from assets.cookware.board import board
from core.materials import linear


def flour_board():
    """Dust the work face, retaining the grain and leaving the groove clean."""
    base = board()
    maple = next(o for o in base.children if o.name == 'Maple')
    nodes, links = maple.active_material.node_tree.nodes, maple.active_material.node_tree.links
    grain = nodes['Principled BSDF'].inputs['Base Color']
    coords = nodes.new('ShaderNodeTexCoord')
    # The pastry worktop is locally centred .94 cm below the upper face.
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 2.4
    noise.inputs['Detail'].default_value = 6
    links.new(coords.outputs['Object'], noise.inputs['Vector'])
    scaled = nodes.new('ShaderNodeVectorMath')
    scaled.operation = 'MULTIPLY'
    scaled.inputs[1].default_value = (.071, .108, .1)
    links.new(coords.outputs['Object'], scaled.inputs[0])
    radius = nodes.new('ShaderNodeVectorMath')
    radius.operation = 'LENGTH'
    links.new(scaled.outputs[0], radius.inputs[0])
    falloff = nodes.new('ShaderNodeMapRange')
    falloff.inputs['From Min'].default_value = .83
    falloff.inputs['From Max'].default_value = 1.24
    falloff.inputs['To Max'].default_value = .72
    links.new(radius.outputs['Value'], falloff.inputs[0])
    cloud = nodes.new('ShaderNodeMath')
    cloud.operation = 'SUBTRACT'
    links.new(noise.outputs['Fac'], cloud.inputs[0])
    links.new(falloff.outputs[0], cloud.inputs[1])
    dust = nodes.new('ShaderNodeMapRange')
    dust.inputs['From Min'].default_value = .47
    dust.inputs['From Max'].default_value = .68
    dust.inputs['To Max'].default_value = .58
    links.new(cloud.outputs[0], dust.inputs[0])
    mix = nodes.new('ShaderNodeMixRGB')
    links.new(dust.outputs[0], mix.inputs[0])
    links.new(grain.links[0].from_socket, mix.inputs[1])
    mix.inputs[2].default_value = linear('#fff8e4')
    links.new(mix.outputs[0], grain)
    return base


def shape_poses(obj, frames, points_at, action):
    """Bake absolute mesh poses, keeping the interpolation local to each pair."""
    basis = obj.shape_key_add(name='Start')
    basis.interpolation = 'KEY_LINEAR'
    keys = obj.data.shape_keys
    keys.use_relative = False
    for i, frame in enumerate(frames):
        if i:
            pose = obj.shape_key_add(name=f'{action} {frame}', from_mix=False)
            pose.data.foreach_set('co', points_at(frame).astype('f').ravel())
            pose.interpolation = 'KEY_LINEAR'
        keys.eval_time = i*10
        keys.keyframe_insert('eval_time', frame=frame)
