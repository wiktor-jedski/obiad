"""Trim the strip along each cut edge, pound both lobes, transfer with upright tongs."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.cookware.family_dish import FLOOR, family_dish
from assets.ingredients.cutlet import HEIGHT, SEAM, THIN, compressed, cutlet, edge_fat
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.knife import knife
from assets.utensils.meat_mallet import meat_mallet
from core.camera import camera
from core.motion import ease, key
from operations.crostini import frame_camera
from operations.tong_carry import carry

CENTRES = tuple((11.54*x, 5.57*y) for y in (1, -1) for x in (-1, 0, 1))


def trim(view):
    board()
    tool = knife()
    # Draw using the rounded part of the belly. Keep the handle high enough
    # that the knife never sweeps through the next portion in the same row.
    a = .365
    edge = next(o for o in tool.children if o.name == 'Edge')
    toe = min((v.co for v in edge.data.vertices), key=lambda v: v.x*sin(a)+v.z*cos(a))
    dx = toe.x*cos(a)-toe.z*sin(a)
    dz = toe.x*sin(a)+toe.z*cos(a)
    for i, (x, y) in enumerate(CENTRES):
        cutlet(i, flat=False).location = (x, y, 0)
        strip = edge_fat(i)
        start = 6+16*i
        for f in range(start-5, start+11):
            u = ease(f, start-1, start+7)
            up = 1-ease(f, start-4, start)+ease(f, start+6, start+10)
            key(tool, f, (x+8.54*(u-.5)-dx, y+SEAM, .018-dz+4.24*up), (0, -a, 0))
        key(strip, start+6, (x, y-.008, 0), (0, 0, 0))
        key(strip, start+13, (x+.52, y-1.42, -.026), (0, 0, .083))
    key(tool, 105, (42, 4, 12))
    cam = camera((0, 0, 0), 64)
    for f in range(1, 106):
        lane = sum(ease(f, t, t+10) for t in (12, 28, 60, 76))-2*ease(f, 43, 56)
        close = ease(f, 96, 105)
        frame_camera(cam, f, ((3+9*lane)*(1-close), 0, 7-5*close), 62-17*close,
                     43 if view == 'main' else 57, 4)


def flatten(view):
    board()
    tool = meat_mallet()
    for i, (x, y) in enumerate(CENTRES):
        meat = cutlet(i, flat=False)
        meat.location = (x, y, 0)
        form = compressed(meat, i)
        for j in range(2):
            hit = 7+16*i+7*j
            for half in range(-6, 7):
                f = hit+half/2
                press = ease(f, hit-2, hit)
                fraction = (j+press)/2
                form.value = fraction
                form.keyframe_insert('value', frame=f)
                z = HEIGHT+(THIN-HEIGHT)*fraction
                lift = 5.76*(1-ease(f, hit-3, hit-1.9)+ease(f, hit, hit+3))
                key(tool, f, (x-1.48+2.96*j, y, z+lift))
    key(tool, 105, (41, -4, 10))
    camera((6.3, 0, 5.54), 59, 39 if view == 'main' else 57, 6)


def tong_pose(tool, f, xyz, opening):
    handle, _, jaws = tool
    x, y, z = xyz
    key(handle, f, (x, y, z+1.57), (-pi/2, 0, 0))
    for jaw, s in zip(jaws, (-1, 1)):
        key(jaw, f, rot=(0, 0, s*.0278*(1-opening)))


def place(view):
    board().location.x = -43
    dish = family_dish()
    tools = [grill_tongs(lane) for lane in ('Back', 'Front')]
    for i, (x, y) in enumerate(CENTRES):
        start = 6+33*(2-i%3)
        tool = tools[i//3]
        root = cutlet(i, dish)
        source = (x-43, 0)
        target = (x, FLOOR)
        for f in range(start-5, start+28):
            t = f-start
            dx, z = carry(t, 18, source, target, 8.6)
            key(root, f, (dx, y, z))
            opened = 1-ease(t, -1, 0)+ease(t, 18, 19)
            lift = 1-ease(t, -5, -1)+ease(t, 19, 23)
            if t > 23:
                dx -= 54.54*ease(t, 23, 28)
            tong_pose(tool, f, (dx, y, z+(9.42-z)*lift), opened)
    cam = camera((0, 0, 0), 93)
    for f in range(1, 106):
        close = ease(f, 88, 105)
        frame_camera(cam, f, (-20+20*close, 0, 7-4*close), 92-41*close,
                     49 if view == 'main' else 64, 4)
