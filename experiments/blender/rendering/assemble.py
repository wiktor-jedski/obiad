"""Append the individual cooking scenes into a self-contained Blender edit."""

import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core.timing import FPS, HEIGHT, LAST, WIDTH
from rendering.finish import caption
from rendering.paths import OUT


def assemble(name, shots):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    edit = bpy.context.scene
    edit.name = name
    edit.render.resolution_x = WIDTH
    edit.render.resolution_y = HEIGHT
    edit.render.resolution_percentage = 100
    edit.render.fps = FPS
    edit.render.use_sequencer = True
    edit.render.sequencer_gl_preview = 'SOLID'
    edit.render.filepath = '//frames/'
    edit.view_settings.view_transform = 'Standard'
    editor = edit.sequence_editor_create()
    start = edit.frame_start
    for number, shot in enumerate(shots, 1):
        with bpy.data.libraries.load(str(OUT / shot / 'model.blend'), link=False) as (_, target):
            target.scenes = [shot]
        scene = target.scenes[0]
        scene.frame_set(1)
        scene.display.shading.color_type = 'MATERIAL'
        label = f'{number:02}  {caption(shot)}'
        strip = editor.strips.new_scene(label, scene, 1, start)
        strip.scene_input = 'CAMERA'
        edit.timeline_markers.new(label, frame=start)
        assert strip.duration == LAST and scene.render.fps == edit.render.fps
        start += strip.duration
    edit.frame_end = start-1
    edit.frame_set(1)
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            area.type = 'SEQUENCE_EDITOR'
            area.spaces.active.view_type = 'SEQUENCER_PREVIEW'
    # Appending leaves a source entry even when all of its objects are local.
    for source in list(bpy.data.libraries):
        assert not source.users_id, source.filepath
        bpy.data.libraries.remove(source)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / f'{name}.blend'), compress=True)


if __name__ == '__main__':
    title, *cases = sys.argv[sys.argv.index('--')+1:]
    assemble(title, cases)
