"""Positive and negative controls for collision, vessel and contact tests."""

import json

import bpy
import numpy as np

from core.camera import camera
from core.geometry import Surface
from core.primitives import box, lathe
from core.studio import gpu, studio
from core.timing import HEIGHT, WIDTH
from validation.collision import cavity, crossing, overlap


def controls(output):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    gpu(scene)
    studio(scene)
    camera((0, 0, 3.2), 22, 38, 21)
    profile = np.array([(6, 1), (6, 5)])
    wall = lathe('Wall', [(0, 0), (6.6, 0), (6.6, 5), (6, 5), (6, 1), (0, 1)], '#397887')
    piece = box('Cut', (0, 0, 0), (2, 2, 2), '#ffc644')
    output.mkdir(exist_ok=True, parents=True)
    scene.render.resolution_x, scene.render.resolution_y = WIDTH, HEIGHT
    scene.view_settings.view_transform = 'Standard'
    records = []

    def check(i, a, b, actual, expected):
        assert actual == expected, (actual, expected)
        records.append({'case': 'control', 'frame': i, 'pair': [a, b], 'reason': actual or 'valid'})
        scene.render.filepath = str(output / f'{i:02}.png')
        bpy.ops.render.render(write_still=True)

    graph = bpy.context.evaluated_depsgraph_get()
    shell = Surface.evaluated(wall, graph)
    last = None
    for i, (loc, at_rest, expected) in enumerate([((0, 0, 7), False, None), ((0, 0, 2), True, None),
            ((9, 0, 7), False, 'swept rim crossing'), ((0, 0, 1.1), True, 'below base'),
            ((9, 0, 2), True, 'outside opening at rest')], 1):
        piece.location = loc
        graph.update()
        s = Surface.evaluated(piece, graph)
        assert s is not None
        issue = cavity(s.points, profile, at_rest) or overlap(s, shell)
        if i in (2, 3) and crossing(last, s.points, profile):
            issue = 'swept rim crossing'
        check(i, piece.name, wall.name, issue, expected)
        last = s.points
    wall.hide_render = piece.hide_render = True
    dish = box('Dish', (0, 0, 2.4), (10, 7, 4.8), '#b54425', .5)
    lid = box('Cover', (0, 0, 5.3), (10.3, 7.3, 1), '#ec853c', .35)
    roof = box('Roof', (0, 0, 6), (14, 11, 1), '#627583')
    graph.update()
    check(6, lid.name, roof.name, overlap(Surface.evaluated(lid, graph), Surface.evaluated(roof, graph)), 'surface intersection')
    dish.hide_render = lid.hide_render = roof.hide_render = True
    wall.hide_render = False
    plug = box('Embedded cut', (6.27, 0, 3), (.16, .2, .2), '#ffff00')
    graph.update()
    check(7, plug.name, wall.name, overlap(Surface.evaluated(plug, graph), shell), 'enclosed by solid')
    (output / 'checks.json').write_text(json.dumps(records, indent=2))
