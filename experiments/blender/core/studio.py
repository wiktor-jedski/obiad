"""Charcoal background, soft area lighting and deterministic Cycles settings."""

import bpy
from mathutils import Vector

from core.materials import linear
from core.palette import CHARCOAL
from core.primitives import link


def studio(scene):
    world = bpy.data.worlds.new('Charcoal')
    world.use_nodes = True
    scene.world = world
    nodes, links = world.node_tree.nodes, world.node_tree.links
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = (.31, .33, .38, 1)
    mix.inputs[2].default_value = linear(CHARCOAL)
    links.new(nodes.new('ShaderNodeLightPath').outputs['Is Camera Ray'], mix.inputs[0])
    links.new(mix.outputs[0], nodes.get('Background').inputs['Color'])
    for name, pos, size, power, color in (
        ('Softbox', (-36, -44, 67), 48, 35000, (1, .92, .82)),
        ('Fill', (40, -26, 32), 52, 8700, (.80, .90, 1)),
        ('Rim', (10, 40, 50), 35, 20500, (1, .94, .84)),
    ):
        data = bpy.data.lights.new(name, 'AREA')
        data.shape = 'DISK'
        data.size, data.energy, data.color = size, power, color
        lamp = link(name, data, pos)
        lamp.rotation_euler = (-Vector(pos)).to_track_quat('-Z', 'Y').to_euler()


def gpu(scene):
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'
    prefs.refresh_devices()
    for device in prefs.devices:
        device.use = device.type == 'OPTIX'
    names = [d.name for d in prefs.devices if d.use]
    if not names:
        raise RuntimeError('No OptiX device. Select a supported GPU for this pilot.')
    scene.render.engine = 'CYCLES'
    c = scene.cycles
    c.device = 'GPU'
    c.samples = 12
    c.seed = 280
    c.max_bounces = 3
    c.diffuse_bounces = 2
    c.glossy_bounces = 1
    c.use_denoising = True
    c.denoiser = 'OPTIX'
    scene.render.use_persistent_data = True
    scene['renderer'] = 'Cycles OptiX: ' + ', '.join(names)
    print(scene['renderer'], flush=True)
