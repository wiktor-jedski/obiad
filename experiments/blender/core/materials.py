"""Cache matte finishes by color. Give each custom shader its own copy."""

import bpy


def linear(hex_color):
    rgb = (x / 255 for x in bytes.fromhex(hex_color.lstrip('#')))
    return (*(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb), 1.)


def mat(color):
    if not isinstance(color, str):
        return color
    cached = bpy.data.materials.get(color)
    if cached:
        return cached
    m = bpy.data.materials.new(color)
    m.use_nodes = True
    m.diffuse_color = linear(color)
    shader = m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = m.diffuse_color
    shader.inputs['Specular IOR Level'].default_value = .22
    shader.inputs['Roughness'].default_value = .56
    return m


def translucent(name, color, alpha):
    m = mat(color).copy()
    m.name = name
    shader = m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Alpha'].default_value = alpha
    return m


def finish(name, color, roughness, metallic=0):
    m = mat(color).copy()
    m.name = name
    shader = m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value = roughness
    shader.inputs['Metallic'].default_value = metallic
    return m


def tint(color, keys):
    """Animate a private material through (frame, sRGB color) pairs."""
    material = mat(color).copy()
    base = material.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    for frame, shade in keys:
        base.default_value = linear(shade)
        base.keyframe_insert(data_path='default_value', frame=frame)
    return material
