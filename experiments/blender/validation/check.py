"""Check saved scenes. Geometry errors fail the run; visibility flags require visual review."""

import argparse
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from recipes import STEPS, shots
from rendering.paths import OUT
from validation.controls import controls
from validation.geometry import validate
from validation.visibility import measure


def main(argv):
    if not bpy.app.background:
        raise RuntimeError('Run validation in background Blender')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cases', nargs='*', help='Meal-step IDs. Default: all shots and selected alternate views.')
    parser.add_argument('--controls', action='store_true')
    parser.add_argument('--only', choices=['geometry', 'visibility'])
    args = parser.parse_args(argv)
    if args.controls:
        controls(OUT / 'controls')
    failures = []
    for name in args.cases or shots():
        step = STEPS[name.removesuffix('-high')]
        folder = OUT / name
        bpy.ops.wm.open_mainfile(filepath=str(folder / 'model.blend'), load_ui=False, use_scripts=False)
        scene = bpy.context.scene
        if args.only != 'visibility':
            failures.extend(validate(scene, folder, half_frames=step.half_frames))
        if args.only != 'geometry':
            rows = measure(scene, folder / 'masks', step.probes)
            print(name, len(rows), 'visibility probes;', sum(r['flag'] for r in rows), 'to review', flush=True)
    if failures:
        raise ValueError(f'{len(failures)} geometry findings. See each shot’s geometry.json.')


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--')+1:])
