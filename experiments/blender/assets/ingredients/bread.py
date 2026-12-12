"""Sandwich loaf and baking finishes. Slice origin is the centre of its bottom face."""

from math import cos, sin

import bpy

from core.materials import finish, linear
from core.primitives import mesh

THICKNESS = 1.6


def _bread_material(name, seed, shades, golden, toast, soak, offset):
    # Object coordinates keep the pores anchored while a slice travels or turns.
    label = f'{name} {seed} {offset}'
    if not (toast or soak) and label in bpy.data.materials:
        return bpy.data.materials[label]
    material = finish((name+' baking') if toast or soak else label, shades[1], .64)
    nodes, links = material.node_tree.nodes, material.node_tree.links
    shader = nodes['Principled BSDF']
    uv = nodes.new('ShaderNodeVectorMath')
    uv.operation = 'ADD'
    uv.inputs[1].default_value = (*offset, 7.33*seed)
    links.new(nodes.new('ShaderNodeTexCoord').outputs['Object'], uv.inputs[0])

    def grain(scale, detail):
        noise = nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = scale
        noise.inputs['Detail'].default_value = detail
        links.new(uv.outputs[0], noise.inputs['Vector'])
        return noise.outputs['Fac']

    def palette(fac, stops):
        ramp = nodes.new('ShaderNodeValToRGB')
        colors = ramp.color_ramp.elements
        colors.remove(colors[1])
        for i, (pos, color) in enumerate(stops):
            shade = colors.new(pos) if i else colors[0]
            shade.position, shade.color = pos, linear(color)
        links.new(fac, ramp.inputs['Fac'])
        return ramp.outputs['Color']

    def blend(a, b, keys):
        mix = nodes.new('ShaderNodeMixRGB')
        links.new(a, mix.inputs[1])
        links.new(b, mix.inputs[2])
        weight = mix.inputs[0]
        if keys is not None:
            for f, amount in keys:
                weight.default_value = amount
                weight.keyframe_insert('default_value', frame=f)
        else:
            weight.default_value = .86
            mix.blend_type = 'MULTIPLY'
        return mix.outputs[0]

    mottling = grain(.74, 3.1)
    base = palette(mottling, zip((.25, .48, .74), shades))
    if soak:
        wet = palette(mottling, ((.28, '#d77f28'), (.47, '#f9c141'), (.7, '#fff19b')))
        base = blend(base, wet, soak)
        roughness = shader.inputs['Roughness']
        for f, amount in soak:
            roughness.default_value = .64-.38*amount
            roughness.keyframe_insert('default_value', frame=f)
    if toast:
        browned = palette(mottling, zip((.26, .439, .58, .69), golden))
        base = blend(base, browned, toast)
    pores = grain(2.84, 1.33)
    pits = palette(pores, ((.21, '#835336'), (.345, '#c78f55'), (.407, '#ffffff')))
    links.new(blend(base, pits, None), shader.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .32
    bump.inputs['Distance'].default_value = .075
    links.new(pores, bump.inputs['Height'])
    links.new(bump.outputs[0], shader.inputs['Normal'])
    return material


def crumb(seed=0, toast=(), *, soak=(), offset=(0, 0)):
    """Animate toast and soak with tuples of (frame, fraction) pairs."""
    return _bread_material('Open crumb', seed, ('#e5bf84', '#ffe8bd', '#fffae1'),
                           ('#7f3614', '#b95a1a', '#f4a331', '#ffe488'), toast, soak, offset)


def crust(seed=0, toast=(), *, offset=(0, 0)):
    return _bread_material('Baked crust', seed, ('#8c411b', '#c87932', '#e8a651'),
                           ('#602309', '#813312', '#b66521', '#ce8228'), toast, (), offset)


def _edge(quarter):
    if quarter < 2:
        points = [(4.1, 0), (4.12, -1.65), (4.18, -3.76), (4.16, -4.31), (4.09, -4.56),
                  (3.93, -4.75), (3.67, -4.88), (3.21, -4.95), (1.59, -4.96), (0, -5)]
    else:
        points = [(4.1, 0), (4.04, 1.53), (4.08, 1.86), (4.36, 2.19), (4.5, 2.6),
                  (4.46, 3.11), (4.25, 3.53), (3.86, 3.95), (3.35, 4.31), (2.73, 4.6),
                  (2.02, 4.81), (1.18, 4.94), (.47, 4.97), (0, 5)]
    return [(x if quarter % 2 else -x, y) for x, y in points]


def slice_bread(parent=None, loc=(0, 0, 0), *, seed=0, quarter=None, top=None, bottom=None, side=None):
    """One 9 × 10 cm slice, or a centred quarter (LL, LR, UL, UR)."""
    if quarter is None:
        offset = (0, 0)
        outline = _edge(0)[:-1] + _edge(1)[:0:-1] + _edge(3)[:-1] + _edge(2)[:0:-1]
        closed = True
    else:
        offset = (2.25 if quarter % 2 else -2.25, 2.5 if quarter >= 2 else -2.5)
        outline = _edge(quarter)
        closed = False
    top = top or crumb(seed, offset=offset)
    bottom = bottom or top
    side = side or crust(seed, offset=offset)
    dx, dy = offset
    # Rounded outer crust and an irregular narrow band visible around both cut faces.
    rings = []
    for inset, z in ((.35, 0), (.14, 0), (.039, .047), (0, .145), (0, THICKNESS-.145),
                     (.039, THICKNESS-.047), (.14, THICKNESS), (.35, THICKNESS)):
        ring = []
        for x, y in outline:
            depth = inset*(1+.168*sin(3.2*x+y+seed)+.106*cos(x-2.9*y))
            ring.append((x*(1-depth/4.5)-dx, y*(1-depth/5)-dy, z))
        rings.append(ring)
    n = len(outline)
    m = n*(len(rings)-1)
    verts = [pt for ring in rings for pt in ring]
    faces = [(j+i, j+(i+1)%n, j+n+(i+1)%n, j+n+i)
             for j in range(0, m, n) for i in range(n if closed else n-1)]
    if closed:
        faces.extend((tuple(range(n)), tuple(range(m, m+n))))
    else:
        # Inner walls meet at the torn centre. The cut faces expose pale crumb, not crust.
        mid = len(verts)
        verts.extend([(-dx, -dy, 0), (-dx, -dy, THICKNESS)])
        faces.extend([(*range(0, m+1, n), mid+1, mid), (*range(n-1, m+n, n), mid+1, mid),
                      (*range(n), mid), (*range(m, m+n), mid+1)])
    bread = mesh('Bread slice' if closed else 'Bread quarter', verts, faces, side, loc, parent, smooth=True)
    bread.data.materials.append(bottom)
    bread.data.materials.append(top)
    for face in bread.data.polygons[-(2 if closed else 4):]:
        face.use_smooth = False
        face.material_index = 2 if face.index == len(faces)-1 else 1
    return bread
