"""Compare phone-size masks of each subject in the scene and in isolation."""

import json

import bpy
import numpy as np
from PIL import Image

from core.studio import gpu


def measure(scene, folder, probes):
    folder.mkdir(exist_ok=True)
    gpu(scene)
    scene.cycles.samples = 1
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 0
    scene.render.resolution_percentage = 50
    scene.render.film_transparent = True
    scene.render.image_settings.color_mode = 'RGBA'
    shader = bpy.data.materials.new('Silhouette')
    shader.use_nodes = True
    nodes, links = shader.node_tree.nodes, shader.node_tree.links
    emit = nodes.new('ShaderNodeEmission')
    links.new(nodes.new('ShaderNodeObjectInfo').outputs['Color'], emit.inputs['Color'])
    links.new(emit.outputs[0], nodes['Material Output'].inputs['Surface'])
    bpy.context.view_layer.material_override = shader
    objects = [o for o in scene.objects if o.type in ('MESH', 'CURVE')]
    for o in objects:
        o.color = (0, 0, 0, 1)
    # The smoked door pane transmits the view. Other geometry is conservatively opaque.
    pane = scene.objects.get('Window')
    if pane:
        pane.visible_camera = False
    rows = []
    for f, name in probes:
        scene.frame_set(f)
        if name.endswith('*'):
            subjects = {o for o in objects if o.name.startswith(name[:-1])}
            assert subjects, name
        else:
            subjects = {scene.objects[name]}
        for obj in subjects:
            obj.color = (1, 1, 1, 1)
        masks = []
        for mode in ('scene', 'alone'):
            if mode == 'alone':
                for o in objects:
                    o.visible_camera = o in subjects
            file = folder / f'{f:03}-{name.rstrip("*")}-{mode}.png'
            scene.render.filepath = str(file)
            bpy.ops.render.render(write_still=True)
            with Image.open(file) as im:
                masks.append(np.asarray(im.convert('RGBA'))[:, :, 0] > 127)
        for o in objects:
            o.visible_camera = o != pane
        for obj in subjects:
            obj.color = (0, 0, 0, 1)
        visible, alone = masks
        ys, xs = np.nonzero(alone)
        region = alone.copy()
        if len(ys):
            region[:int(np.percentile(ys, 75))] = False
        def fraction(mask, seen=visible):
            return round(int(np.count_nonzero(mask & seen))/max(1, int(mask.sum())), 3)
        visible_fraction = fraction(alone)
        contact = fraction(region)
        edge = bool(len(ys) and (xs.min() == 0 or ys.min() == 0 or xs.max() == alone.shape[1]-1 or ys.max() == alone.shape[0]-1))
        rows.append({'frame': f, 'object': name, 'projected_px': len(xs), 'visible_px': int(visible.sum()),
                     'visible_fraction': visible_fraction, 'lower_quarter_fraction': contact,
                     'edge': edge, 'flag': bool(edge or visible.sum() < 30 or visible_fraction < .4 or contact < .15)})
    (folder / 'visibility.json').write_text(json.dumps(rows, indent=2))
    return rows
