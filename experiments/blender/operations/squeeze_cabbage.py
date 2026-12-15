"""Wash and compress the tangle, chop across the ribbons, squeeze again after cooking."""

from math import cos, hypot, sin

from assets.cookware.board import board
from assets.cookware.strainer import strainer, wire_height
from assets.ingredients.sauerkraut import cut_band, heap
from assets.utensils.knife import knife
from assets.utensils.masher import masher
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.leaf_water import runoff
from operations.crosscuts import stroke
from operations.rinse import rinse

HEIGHT = 4.94


def _tangle(sieve):
    return heap(sieve, radius=5.21, height=HEIGHT, sieve=True, chopped=False)


def rinse_kraut(view):
    rinse(view, fill=_tangle, surface=HEIGHT)


def press_kraut(view):
    sieve = strainer(finish('Satin stainless', '#bdd4da', .31, .44))
    sieve.rotation_euler.z = .24
    mound = _tangle(sieve)
    mound.shape_key_add(name='Washed')
    shape = mound.shape_key_add(name='Pressed')
    for vert in shape.data:
        x, y, z = vert.co
        r = hypot(x, y)
        floor = wire_height(r)+.11
        weight = 1-ease(r, 2.92, 5.18)
        vert.co.z = z-.45*(z-floor)*weight
    tool = masher()
    for f in FRAMES:
        first = ease(f, 18, 33)-.42*ease(f, 35, 48)
        second = .42*ease(f, 61, 76)-.14*ease(f, 80, 93)
        rise = 1-ease(f, 1, 18)+.6*(ease(f, 34, 49)-ease(f, 49, 61))+ease(f, 79, 105)
        shape.value = first+second
        shape.keyframe_insert('value', frame=f)
        key(tool, f, (0, 0, HEIGHT-2.16*shape.value+2.86*rise), (0, 0, .89*ease(f, 40, 56)))
    for start in (18, 61):
        for i in range(7):
            x, y = 2.29*cos(2.4*i), 1.64*sin(2.4*i)
            edge = (x, y, wire_height(hypot(x, y))-.09)
            runoff(dict.fromkeys(FRAMES, edge), start+i, start+22+i)
    camera((2.41, 0, 8.86), 43, 29 if view == 'main' else 43, 6)


def chop_kraut(view):
    board()
    tool = knife()
    pitch = 1.09
    key(tool, 1, (-4, -2, 4.5))
    for row in range(10):
        hit = 11+9*row
        stroke(tool, hit, (-.91, -3.1+(row+1)*pitch), 0, 2.3, 4.53, 9)
    for col in range(3):
        for row in range(11):
            piece = cut_band(None, col, row, pitch)
            x, y = -1.32+(col-1)*3.81, -3.1+(row+.5)*pitch
            hit = 11+9*min(9, row)
            key(piece, hit, (x, y, 0), (0, 0, 0))
            left = 10-row
            key(piece, hit+8, (x+(col-1)*left*.39+.55*sin(row), y-.69*left, 0),
                (0, 0, .28*sin(row+col)))
            # Individual strips slump outward as the blade frees each bundle.
            piece.shape_key_add(name='Pressed together')
            loose = piece.shape_key_add(name='Loosened shreds')
            for i, vert in enumerate(loose.data):
                phase = (i//12)*2.399+row*1.52+col
                u, v, h = vert.co
                vert.co = (u*1.19+.41*sin(phase), 1.16*v+.92*cos(phase),
                           .045+max(0, h-.045)*(.44+.14*sin(phase)))
            loose.value = 0
            loose.keyframe_insert('value', frame=hit)
            loose.value = 1
            loose.keyframe_insert('value', frame=hit+8)
    key(tool, 105, (-1, 9.5, 4.8))
    camera((0, 0, 2.62), 45, 43 if view == 'main' else 59, 5)
