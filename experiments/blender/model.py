"""Build one or more named recipe actions in background Blender."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from core.timing import LAST
from recipes import STEPS, shots
from rendering.encode import encode
from rendering.paths import OUT
from rendering.scene import run
from validation.regression import compare


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cases', nargs='*', help='Meal-step IDs, optionally suffixed with -high. Default: all.')
    parser.add_argument('--view', choices=['main', 'high'], default='main')
    parser.add_argument('--frames', type=lambda v: [int(f) for f in v.split(',')])
    parser.add_argument('--encode', action='store_true', help='Encode both video formats after rendering')
    parser.add_argument('--reference', type=Path, help='Compare frames against the approved shot folders')
    args = parser.parse_args(argv)
    if args.frames and (args.encode or not 1 <= min(args.frames) <= max(args.frames) <= LAST):
        parser.error(f'Select frames 1–{LAST} without --encode')
    if args.reference and args.reference.resolve() == OUT:
        parser.error('Choose an output directory separate from the reference frames')
    changed = []
    for shot in args.cases or (STEPS if args.view == 'high' else shots()):
        case = shot.removesuffix('-high')
        if case not in STEPS:
            parser.error(f'No operation for {case}')
        view = 'high' if shot != case else args.view
        scene = run(case, STEPS[case], view, args.frames)
        folder = OUT / scene.name
        if args.encode:
            encode(folder)
        if args.reference:
            changed.extend(compare(folder, args.reference, args.frames or range(1, scene.frame_end+1)))
    if changed:
        raise ValueError('Review changed frames: '+', '.join(changed))


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--')+1:])
