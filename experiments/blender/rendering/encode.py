"""Encode the silent action, verify the decoded timing and make a contact sheet."""

import json
import subprocess

from core.timing import DURATION_MS, FPS, HEIGHT, LAST, WIDTH


def encode(folder):
    def ffmpeg(*args):
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *args], cwd=folder, check=True)

    codecs = {
        'mp4': ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-movflags', '+faststart'],
        'webm': ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '23', '-row-mt', '1', '-threads', '4', '-speed', '3'],
    }
    for extension, options in codecs.items():
        clip = 'clip.'+extension
        ffmpeg('-framerate', str(FPS), '-start_number', '1', '-i', '%04d.png', '-an', '-frames:v', str(LAST),
               '-pix_fmt', 'yuv420p', *options, clip)
        info = subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_entries',
            'stream=codec_name,width,height,nb_read_frames,r_frame_rate:format=duration,size', '-of', 'json', clip],
            cwd=folder)
        (folder / (clip+'.json')).write_bytes(info)
        probe = json.loads(info)
        stream, = probe['streams']
        assert round(float(probe['format']['duration'])*1000) == DURATION_MS
        assert (stream['width'], stream['height']) == (WIDTH, HEIGHT)
        assert int(stream['nb_read_frames']) == LAST and stream['r_frame_rate'] == f'{FPS}/1'
        ffmpeg('-i', clip, '-vf', r'select=not(mod(n\,8)),scale=320:200,tile=5x3', '-frames:v', '1', clip+'.png')
