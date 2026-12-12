"""Join finished MP4 actions without recompression and tabulate the decoded results."""

import argparse
import csv
import json
import re
import subprocess
from functools import cache
from zipfile import ZipFile

from core.timing import DURATION_MS, FPS, LAST
from rendering.paths import OUT, ROOT

SHOTS = ['280-1', '280-2', '280-9', '280-17', '19-4', '19-6-high', '19-11', '19-13', '377-5', '113-3-high', '3-14']


@cache
def instructions(meal):
    directory = ROOT.parents[1] / 'data' / 'meals'
    path, = directory.glob(f'{meal}-*.json')
    return json.loads(path.read_text())['steps']


def caption(shot):
    meal, step = shot.removesuffix('-high').split('-')
    return instructions(meal)[int(step)-1]['en']


def ffmpeg(*args):
    return subprocess.run(['ffmpeg', '-hide_banner', '-y', *args], cwd=OUT, check=True,
                          stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr


def reel(name, shots):
    playlist = []
    chapters = [';FFMETADATA1', f'title=Obiad | {name}']
    for i, shot in enumerate(shots):
        playlist.append(f"file '{shot}/clip.mp4'")
        case = shot.removesuffix('-high')
        chapters.extend(['[CHAPTER]', 'TIMEBASE=1/1000', f'START={DURATION_MS*i}', f'END={DURATION_MS*(i+1)}',
                         f'title={case.replace("-", "/")}   {caption(case)}'])
    video = f'{name}.mp4'
    (OUT / f'{name}-playlist.txt').write_text('\n'.join(playlist)+'\n')
    (OUT / f'{name}-chapters.txt').write_text('\n'.join(chapters)+'\n')
    ffmpeg('-f', 'concat', '-i', f'{name}-playlist.txt', '-i', f'{name}-chapters.txt', '-map', '0:v', '-map_metadata', '1',
           '-map_chapters', '1', '-an', '-c', 'copy', '-movflags', '+faststart', video)
    info = subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_chapters',
                                    '-show_format', '-of', 'json', OUT / video])
    probe = json.loads(info)
    assert len(probe['chapters']) == len(shots)
    assert round(float(probe['format']['duration'])*1000) == len(shots)*DURATION_MS
    assert not any(stream['codec_type'] == 'audio' for stream in probe['streams'])
    assert int(probe['streams'][0]['nb_read_frames']) == len(shots)*LAST
    print(video, probe['format']['duration'], 'seconds,', len(shots), 'chapters')


def compare(shot):
    folder = OUT / shot
    data = json.loads((folder / 'render.json').read_text())
    geometry = json.loads((folder / 'geometry.json').read_text())
    masks = json.loads((folder / 'masks/visibility.json').read_text())
    row = [shot, data['build_s'], data['render_s'], geometry['samples'], len(geometry['flags']),
           sum(m['flag'] for m in masks), len(masks)]
    for codec in ('mp4', 'webm'):
        clip = f'{shot}/clip.{codec}'
        stderr = ffmpeg('-i', clip, '-framerate', str(FPS), '-start_number', '1', '-i', f'{shot}/%04d.png',
                        '-filter_complex', '[1:v]format=yuv420p[ref];[0:v][ref]ssim=shortest=1', '-f', 'null', '-')
        score = re.search(r'All:([.0-9]+)', stderr)
        if not score:
            raise ValueError(stderr)
        row += [(OUT / clip).stat().st_size, score.group(1)]
    return row


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--recipe', type=int, help='Assemble a complete meal instead of the pilot reel')
    recipe = parser.parse_args().recipe
    name = f'recipe-{recipe}' if recipe else 'pilot'
    shots = [f'{recipe}-{i}' for i in range(1, len(instructions(recipe))+1)] if recipe else SHOTS
    reel(name, shots)
    metrics = f'{name}.csv' if recipe else 'results.csv'
    with (OUT / metrics).open('w', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['shot', 'build_s', 'render_s', 'samples', 'geometry_flags', 'visibility_flags',
                         'masks', 'h264_bytes', 'h264_ssim', 'vp9_bytes', 'vp9_ssim'])
        for shot in (shots if recipe else [*shots, '19-6', '113-3']):
            writer.writerow(compare(shot))
    if recipe:
        subprocess.run(['blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P',
                        str(ROOT / 'rendering' / 'assemble.py'), '--', name, *shots], check=True)
        with ZipFile(OUT / f'{name}.zip', 'w') as bundle:
            for file in (f'{name}.blend', f'{name}.mp4', metrics):
                bundle.write(OUT / file, file)
            for shot in shots:
                for file in ('model.blend', 'clip.mp4', 'clip.webm', '0001.png', f'{LAST:04}.png'):
                    bundle.write(OUT / shot / file, f'{shot}/{file}')
