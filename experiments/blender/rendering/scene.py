"""Build a fresh editable scene and save a complete action or selected frames."""

import json
import random
import time

import bpy

from core.studio import gpu, studio
from core.timing import FPS, HEIGHT, LAST, WIDTH
from rendering.paths import OUT


def build(case, step, view):
    if not bpy.app.background:
        raise RuntimeError('Use a new background process, not an open project')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = case + ('-high' if view == 'high' else '')
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = .01
    scene.unit_settings.length_unit = 'CENTIMETERS'
    scene.frame_start, scene.frame_end = 1, LAST
    r = scene.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = WIDTH, HEIGHT, 100
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGB'
    r.image_settings.compression = 12
    r.fps = FPS
    r.use_motion_blur = False
    r.filepath = '//'
    scene.view_settings.view_transform = 'Standard'
    random.seed(280)
    studio(scene)
    gpu(scene)
    step.action(view)
    scene.frame_set(1)
    return scene


def run(case, step, view, frames):
    t0 = time.monotonic()
    scene = build(case, step, view)
    folder = OUT / scene.name
    folder.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(folder / 'model.blend'), compress=True)
    start = time.monotonic()
    if frames is None:
        scene.render.filepath = str(folder / '####')
        bpy.ops.render.render(animation=True)
        metrics = {'case': scene.name, 'renderer': scene['renderer'], 'blender': bpy.app.version_string,
                   'build_s': round(start - t0, 2), 'render_s': round(time.monotonic() - start, 2)}
        (folder / 'render.json').write_text(json.dumps(metrics, indent=2))
    else:
        for frame in frames:
            scene.frame_set(frame)
            scene.render.filepath = str(folder / f'{frame:04}.png')
            bpy.ops.render.render(write_still=True)
    return scene
