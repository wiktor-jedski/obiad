"""Feed successive roots through the punched panel, revealing the curls below."""

from math import cos, sin
from random import Random

from assets.cookware.board import board
from assets.ingredients.peels import CARROT, CELERIAC
from assets.ingredients.root_shreds import PARSLEY, feed, shreds
from assets.utensils.box_grater import box_grater
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.crostini import frame_camera
from operations.grate import stroke


def _feed(plane, root, start, end, cycles, *, bottom=4, approach=29):
    body = feed(root)
    frames = stroke(body, plane, start, end, cycles, bottom=max(bottom, root.radius+1), top=min(13.7, 16.8-root.radius))
    key(body, start-7, (approach,-11,11))
    key(body, start-4, (10,-9,12))
    body.shape_key_add(name='Whole')
    for f, fraction in frames:
        pose = body.shape_key_add(name=f'Feed {f}')
        for p in pose.data:
            p.co.y = min(0, p.co.y+fraction*root.length)
        for frame, value in ((f-1,0),(f,1),(f+1,0)):
            pose.value = value
            pose.keyframe_insert('value', frame=frame)
    hidden_at(body, end-1, False)
    hidden_at(body, end, True)
    return frames


def _grate(view, batches):
    board()
    root = box_grater((-4.4, 2.4, 0))
    pile = group('Grated roots', root.location)
    rng = Random(107)
    count = sum(batch[-1] for batch in batches)
    index = 0
    for vegetable, start, end, cycles, number in batches:
        frames = _feed(root, vegetable, start, end, cycles, approach=78 if start>1 else 29)
        for i in range(number):
            a = index*2.39996
            r = (1-index/count)**.35*rng.uniform(.56,1)
            x, y = 3.28*r*cos(a), 1.94*r*sin(a)
            z = 4.12*index/count
            piece = shreds(pile, vegetable.name, index)
            fall = next(f for f, amount in frames if amount >= (i+.5)/number)
            hidden_at(piece, fall-1, True)
            hidden_at(piece, fall, False)
            key(piece, fall, (x, -2.2, z+2.35), (.26, -.12, a*.8))
            key(piece, fall+4, (x, y, z), (0, 0, a))
            index += 1
    for f in range(84, 106):
        move = ease(f, 90, 105)
        lift = ease(f, 84, 93)-ease(f, 100, 105)
        key(root, f, (-4.4+13.7*move, 2.4, 6*lift))
    width, elevation = (54,24) if view=='main' else (62,38)
    cam = camera((0,-1.7,9.5),width,elevation,42)
    if len(batches)>1:
        for f in range(89,106):
            t = ease(f,89,105)
            frame_camera(cam,f,(-4.4*t,-1.7+4.1*t,9.5-6.1*t),width+(30-width)*t,elevation+10*t,42-21*t)


def grate_carrot(view):
    _grate(view, ((CARROT,1,83,5,72),))


def grate_roots(view):
    _grate(view, ((CARROT,1,27,3,44),(PARSLEY,33,54,2,24),(CELERIAC,60,83,2,36)))
