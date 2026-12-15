"""Feed the trimmed courgette into the front face and lift the grater off the curls."""

from math import cos, sin
from random import Random

from assets.cookware.board import board
from assets.ingredients.courgette import LENGTH, shred, trimmed
from assets.utensils.box_grater import box_grater
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.grate import stroke


def grate(view):
    board()
    root = box_grater((-4.4, 2.4, 0))
    squash = trimmed(None, feeding=True)
    frames = stroke(squash, root, 1, 84, cycles=5, top=13.7, bottom=4)
    # Advance the stem end intact. Only vertices already eaten away by the
    # panel are flattened at the cutting plane; the cut face follows its taper.
    squash.shape_key_add(name='Whole')
    for f, amount in frames:
        pose = squash.shape_key_add(name=f'Feed {f}')
        for p in pose.data:
            p.co.y = min(0, p.co.y+LENGTH*amount)
        pose.value = 0
        pose.keyframe_insert('value', frame=f-1)
        pose.value = 1
        pose.keyframe_insert('value', frame=f)
        pose.value = 0
        pose.keyframe_insert('value', frame=f+1)
    hidden_at(squash, 83, False)
    hidden_at(squash, 84, True)
    rng = Random(107)
    pile = group('Grated squash', root.location)
    for i in range(145):
        a = i*2.39996
        r = (1-i/145)**.36*rng.uniform(.48, 1)
        x, y = 3.12*r*cos(a), 1.94*r*sin(a)
        z = .15+3.46*i/145
        piece = shred(pile, i)
        fall = next(f for f, amount in frames if amount >= (i+.5)/145)
        hidden_at(piece, fall-1, True)
        hidden_at(piece, fall, False)
        key(piece, fall, (x, -2.54, z+2.35), (.26, -.12, a*.8))
        key(piece, fall+4, (x, y, z), (0, 0, a))
    for f in range(85, 106):
        move = ease(f, 90, 105)
        lift = ease(f, 85, 93)-ease(f, 100, 105)
        key(root, f, (-4.4+13.7*move, 2.4, 5.2*lift))
    camera((0, -1.7, 9.5), 54 if view == 'main' else 62, 24 if view == 'main' else 38, 42)
