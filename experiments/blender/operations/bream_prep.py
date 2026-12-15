"""Rinse both flanks and the ventral pockets, then blot with a folded edge."""

from math import cos, pi, sin
from random import Random

from assets.cookware.board import board
from assets.ingredients.gilthead import bream, surface
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball
from core.timing import FRAMES
from effects.liquids import liquid
from operations.pat_dry import pat_dry
from operations.wash_produce import rinse_row

LANES = (5.7, -5.7)


def _beads(fish, index, *, drying):
    rng = Random(index)
    for i in range(24):
        inside = i >= 17
        x = rng.uniform(-5.3, .6) if inside else rng.uniform(-8.3, 5)
        y = rng.uniform(-3.41, -2.13) if inside else rng.uniform(-1.25, 1.99)
        r = rng.uniform(.14, .26)
        bead = liquid(ball('Rinse beads', (x, y, surface(x, y)), (r, 1.28*r, .73*r), '#6dc9df', fish))
        if drying:
            frame = 49*index+(36 if inside else 6+8*round((x+7)/7))
        else:
            frame = 48*index+(33 if inside else 9+x+8)
        for f, size in ((frame-2, int(drying)), (frame+2, int(not drying))):
            scale_at(bead, f, (size,)*3)


def rinse(view):
    # Bring each fish through the stream head first, then reverse to flush the
    # cavity. The tap faces across the row so the fish pass clear of its stem.
    def pose(f, i):
        t = f-48*i
        x = 9-16*ease(t, 6, 25)+12*ease(t, 25, 34)
        if i:
            x += 38*(1-ease(t, -6, 6))-5*ease(t, 34, 44)
        else:
            x -= 48*ease(t, 34, 55)
        y = .36+2.75*(ease(t, 27, 31)-ease(t, 40, 45))
        return x, y, 0

    def level(f):
        x, y, _ = pose(f, int(f >= 51))
        return surface(-x, .36-y) if -8.85 <= x <= 12.5 else .05

    tap = rinse_row(1, 94, level)
    tap.rotation_euler.z = -pi/2
    tap.location = (-.36, .36, 0)
    for i in range(2):
        fish = bream(state='wet')
        _beads(fish, i, drying=False)
        for f in FRAMES:
            key(fish, f, pose(f, i))
    camera((0, 3.2, 4), 41, 43 if view == 'main' else 60, 12)


def dry(view):
    board()
    for i, y in enumerate(LANES):
        fish = bream()
        fish.location.y = y
        _beads(fish, i, drying=True)
        start = 2+49*i
        paper = pat_dry((-2, y, 4.4), length=18, start=start, end=start+27, water=True)
        key(paper, start+27, (1, y, 6), (.1, 0, 0))
        # Fold the damp sheet into a U, bringing the two edges upward instead
        # of driving a flat towel through the walls of the incision.
        for ply in paper.children:
            ply.shape_key_add(name='Open')
            drape = ply.shape_key_add(name='Follow taper of flank')
            for v in drape.data:
                v.co.z -= .082*max(0, v.co.x+2.18)**1.6
            for t, weight in ((15, 0), (18, 1), (20, 1), (23, 0)):
                drape.value = weight
                drape.keyframe_insert(data_path='value', frame=start+t)
            fold = ply.shape_key_add(name='Fold around crease')
            for v in fold.data:
                x, u, z = v.co
                a = min(abs(u)/.58, pi/2)
                side = -1 if u < 0 else 1
                tip = max(0, abs(x)-2.36)
                v.co = (max(-2.36, min(2.36, x))+.42*sin(tip)*(1 if x > 0 else -1),
                        side*(.63-min(.46, z))*sin(a), .63*(1-cos(a))+max(0, abs(u)-.91)+z*cos(a)+tip)
            for f, v in ((start+24, 0), (start+30, 1)):
                fold.value = v
                fold.keyframe_insert(data_path='value', frame=f)
        for t, x, h in ((29, -2.42, 5.1), (34, -2.42, 1.77), (37, -2.42, 1.77),
                        (39, -2.1, 2.46), (42, -1.93, 1.77), (45, -1.93, 1.77), (50, -1.93, 6.2)):
            key(paper, start+t, (x, y-2.76, h), (0, 0, 0))
        key(paper, start-7, (29, y, 8))
        key(paper, start+54, (-30, y-2, 8))
    camera((0, .8, 2.3), 44, 49 if view == 'main' else 68, 3)
