"""Clean peeled roots, grate into the mixing bowl, and prepare whole zucchini."""

from itertools import pairwise
from math import cos, pi, sin, sqrt
from random import Random

from assets.cookware.board import board
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.courgette import HALF, R, whole
from assets.ingredients.peels import CARROT, POTATO
from assets.ingredients.root_shreds import shreds
from assets.utensils.box_grater import box_grater
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import liquid
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.grate_roots import _feed
from operations.pat_dry import pat_dry
from operations.rinse_produce import _wash
from operations.wash_produce import rinse_row

ROOTS = ((CARROT, -12.9), (CARROT, -7.5), (POTATO, .04), (POTATO, 9.3))


def wash_roots(view):
    heights = {f: -8 for f in FRAMES}
    for i, (root, x0) in enumerate(ROOTS):
        item = root.peeled(0, 0)
        center = 14+i*23
        edge = {}
        for f in FRAMES:
            # Work along the long axis, then move the row just one lane over.
            offset = ROOTS[0][1]+sum((b-a)*ease(f, 20+23*j, 30+23*j)
                                      for j, ((_, a), (_, b)) in enumerate(pairwise(ROOTS)))
            x = x0-offset
            lift = ease(f, center-11, center-5)-ease(f, center+5, center+11)
            z = -7.45+5.1*lift
            t = .16+.68*ease(f, center-8, center+8)
            r, mid, local_y = root.cross_section(t)
            y = .36-local_y*lift
            key(item, f, (x, y, z))
            if abs(x) < r:
                heights[f] = max(heights[f], z+mid+sqrt(r*r-x*x)-.05)
            edge[f] = (x, y, z)
        runoff(edge, center-4, center+10)
    rinse_row(3, 88, heights.__getitem__)
    cam = camera((0, 0, 0), 45)
    for f in FRAMES:
        frame_camera(cam, f, (6.6-13.2*ease(f, 17, 84), .36, 1.91), 45,
                     23 if view == 'main' else 39, 5)


def _wet_root(root, x, touch):
    item = root.peeled(x, 0)
    for i in range(9):
        pos = root.surface(.06+.101*i, .83*sin(i*3.47), .03)
        bead = liquid(ball('Rinse droplet', pos, (.147, .191, .128), '#99def0', item))
        scale_at(bead, touch-2, (1,)*3)
        scale_at(bead, touch+4, (0,)*3)


def dry_roots(view):
    # Separate passes keep the paper clear of the taller tubers at the right.
    for (root, x), t in zip(ROOTS, (13, 30, 60, 85)):
        _wet_root(root, x, t)
    first = pat_dry((-10.2, 0, 3.8), 11.4, 8, 3, 43, water=True)
    key(first, 43, (-7.5, 2.75, 7.8))
    key(first, 51, (-30, 2.75, 12))
    second = pat_dry((4.67, 0, 7.2), 15.26, 8, 53, 102, water=True)
    key(second, 45, (0, 19, 16))
    key(second, 102, (9.3, 3.78, 10.2))
    camera((-.86, 1.52, 4.9), 39.5, 42 if view == 'main' else 59, 5)


def grated_roots(parent, passes=None):
    rng = Random(408)
    for lane, (kind, count) in enumerate((('potato', 94), ('carrot', 56))):
        pos = -3.1 if lane == 0 else 3.1
        for i in range(count):
            a = i*2.39996
            r = (1-i/count)**.35*rng.uniform(.52, 1)
            x, y = 3.25*r*cos(a), 2.43*r*sin(a)
            z = FLOOR+(.055 if lane == 0 else .071)*i
            tuft = shreds(parent, kind, i)
            tuft.name = 'Grated '+kind
            if passes:
                feed = passes[lane]
                fall = next(f for f, fraction in feed if fraction >= (i+.5)/count)
                hidden_at(tuft, fall-1, True)
                hidden_at(tuft, fall, False)
                key(tuft, fall, (pos+x, -2.31, z+2.55), (.23, -.09, a*.8))
                key(tuft, fall+4, (pos+x, y, z), (0, 0, a))
            else:
                tuft.location = (pos+x, y, z)
                tuft.rotation_euler.z = a
            yield tuft


def grate_into_bowl(view):
    shell = bowl()
    grater = box_grater()
    passes = []
    for root, first in ((POTATO, 1), (CARROT, 51)):
        frames = []
        for j in range(2):
            t = first+j*20
            # The protruding tail must clear the near lip on the first downstroke.
            mounted = set(grater.children)
            strokes = _feed(grater, root, t, t+14, 2, bottom=9 if root == POTATO else 8)
            # Keep each unworked root in its own lane beyond the edge of
            # this oblique view, not bunched at the common approach key.
            if t > 1:
                body = next(part for part in grater.children if part not in mounted)
                key(body, t-10, (57+11*(j+2*len(passes)), -11, 11))
                key(body, t-7, (46, -11, 11))
            frames.extend((f, (j+amount)/2) for f, amount in strokes)
        passes.append(frames)
    list(grated_roots(shell.parent, passes))
    cam = camera((0, 0, 0), 55)
    for f in FRAMES:
        lift = 6.7*(ease(f, 36, 41)-ease(f, 45, 50))+7.5*ease(f, 86, 93)
        move = ease(f, 40, 46)
        withdraw = ease(f, 93, 105)
        key(grater, f, (-3.1+6.2*move+32*withdraw, 0, FLOOR+lift))
        zoom = ease(f, 93, 105)
        frame_camera(cam, f, (0, -1.3, 10.1-5*zoom), (54 if view == 'main' else 60)-13*zoom,
                     (26 if view == 'main' else 41)+18*zoom, 38-25*zoom)


def wash_zucchini(view):
    squash, _, _ = whole()
    cam = camera((0, 0, 0), 40)

    def travel(frame):
        return -6.4+12.8*ease(frame, 7, 37)

    _wash(0, 37, .94, -3.86, travel)
    holder = group('Blot lengthwise', (24, 0, 0))
    holder.rotation_euler.z = pi/2
    towel = pat_dry((0, 0, 2*R), 17, 5, 57, 97, water=True)
    towel.parent = holder
    key(towel, 45, (0, -19, 16))
    key(towel, 104, (6, 21, 17))
    for f in FRAMES:
        blot = ease(f, 44, 56)
        key(squash, f, (24*blot, (1-blot)*travel(f), -1.38+3.86*blot),
            (0, 2*pi*ease(f, 3, 42), 0))
        frame_camera(cam, f, (24*blot-2.4*(1-blot), (1-blot)*travel(f)*.51, 2), 43-7*blot,
                     (26 if view == 'main' else 37)+17*blot, 39*blot)


def trim_zucchini(view):
    board()
    root, stem, tip = whole()
    root.location.z = R
    tool = knife()
    key(tool, 1, (-4, -4, 6.1))
    for sign, part, hit, dz in ((-1, stem, 26, .24), (1, tip, 77, .11)):
        stroke(tool, hit, (0, sign*HALF), 0, 4.8, 5.84, 36)
        for f in range(hit, hit+17):
            t = ease(f, hit, hit+16)
            key(part, f, (-4.2*t, sign*1.42*t, -dz*t))
    key(tool, 105, (1, 7, 6))
    camera((1.1, 0, 3.5), 46, 38 if view == 'main' else 55, 11)
