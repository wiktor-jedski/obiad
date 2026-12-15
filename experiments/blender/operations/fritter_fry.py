"""Cook a batch of three. Support each cake with the spatula or its rolling edge."""

from math import cos, pi, sin, sqrt

import numpy as np

from assets.appliances.hob import Heat
from assets.cookware import board, plate, platter, skillet
from assets.cookware.trivet import trivet
from assets.ingredients.fritter import CHEESE, GOLDEN, fritter
from assets.utensils.draining_paper import SURFACE, draining_paper, oil_patch
from assets.utensils.griddle_spatula import spatula
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from effects.frying import sizzle
from effects.steam import steam
from operations.french_toast import COUNTER
from operations.preheat import skillet_hob
from operations.tong_carry import carry

PAN = ((-2.35, 6.8), (1.66, 0), (-2.35, -6.8))
BOARD_X = -46.
BOARD_TOP = COUNTER+2.16
ROWS = (7.94, 0, -7.94)
DRAIN_X = -36.8
DINNER = ((-4.1, 6.65), (-.92, 0), (-4.1, -6.65))
# Sliding edge below the fritter's centre, and the lift at full insertion.
UNDER = 2.45
LIFT = .164


def oiled_pan(heat=Heat.MEDIUM):
    pan = skillet.skillet()
    skillet_hob(pan, heat)
    film, glints = skillet.hot_oil(pan)
    for obj in (film, *glints):
        obj.scale.xy = (sqrt(.5),)*2
    return pan


def shaping_board(x, z):
    board.board().location = x, 0, z
    for j in range(3):
        for i, y in enumerate(ROWS):
            cake = fritter(CHEESE, (j+1)*3+i)
            cake.location = x+8.45*(j-1.5), y, z+CHEESE.thickness/2
    return x+8.45*1.5


def contact_heat(pan, mix, i, start, end=114):
    x, y = PAN[i]
    patch = group('Edge bubbles', (x, y, skillet.FLOOR+.074), pan)
    sizzle(patch, start, end, 0)
    for bubble in patch.children:
        bubble.location.xy = bubble.location.xy.normalized()*(mix.radius+.14)


def _rim(cake, mix, flipped=False):
    """Projected lower bevel of this cake, on the side the blade approaches."""
    side = -1 if flipped else 1
    points = np.array([(side*v.co.x, mix.thickness/2+side*v.co.z) for v in cake.data.vertices])
    a, b = points[np.array([e.vertices[:] for e in cake.data.edges])].transpose(1, 0, 2)
    front = (np.maximum(a[:, 0], b[:, 0]) > mix.radius*.55) & (np.minimum(a[:, 1], b[:, 1]) < LIFT)
    return a[front], b[front]


def _engage(mix, depth, rim):
    d = (mix.radius+.45)*(1-depth)-UNDER*depth
    if d < mix.radius*.6:
        return d, LIFT
    a, b = rim
    # Intersect the actual bevel edges with the sliding lip. Lift only once
    # the lip touches, including for a turned cake whose crust is now below.
    crossed = (a[:, 0] > d) != (b[:, 0] > d)
    if not crossed.any():
        return d, 0.
    x, z = a[crossed].T
    dx, dz = (b[crossed]-a[crossed]).T
    gap = np.min(z+(d-x)*dz/dx)
    return d, max(0., LIFT-gap)


def _transfer(tool, cake, mix, start, length, source, target, flipped=False):
    x, y, z = source
    tx, ty, tz = target
    slide = 4 if length > 16 else 2.5
    travel = length-2*slide
    rim = _rim(cake, mix, flipped)
    for n in range(2*length+1):
        t = n/2
        d, lift = _engage(mix, ease(min(t, length-t), 0, slide), rim)
        cx, level = carry(t-slide, travel, (x, z), (tx, tz), 7.7)
        cy = y+(ty-y)*ease(t-slide, .21*travel, .79*travel)
        key(tool, start+t, (cx+d, cy, level+.009), (0, 0, 0))
        key(cake, start+t, (cx, cy, level+lift+mix.thickness/2), (0, -pi if flipped else 0, 0))


def _return(tool, mix, start, end, source, target):
    x, y, z = source
    tx, ty, tz = target
    reach = mix.radius+.45
    duration = end-start
    for n in range(1, duration*2):
        t = n/2
        u = ease(t, duration*.21, duration*.79)
        cx, level = carry(t, duration, (x, z), (tx, tz), 7.8)
        key(tool, start+t, (cx+reach, y+(ty-y)*u, level+.009), (0, 0, 0))


def _turn(tool, cake, mix, i, start, length):
    """Roll over the pan contact line, then let the second side settle under gravity."""
    x, y = PAN[i]
    half = mix.thickness/2
    verts = np.array([v.co[:] for v in cake.data.vertices])
    rim = _rim(cake, mix)
    length_ratio = length/20
    for n in range(length*2+1):
        t = n*.5/length_ratio
        frame = start+n*.5
        if t <= 5:
            d, lift = _engage(mix, ease(t, 0, 5), rim)
            key(tool, frame, (x+d, y, skillet.FLOOR+.009), (0, 0, 0))
            key(cake, frame, (x, y, skillet.FLOOR+half+lift), (0, 0, 0))
            continue
        # Tip until the centre passes over the fulcrum. Use the actual craggy
        # silhouette, not the nominal diameter, to keep contact as it rolls.
        angle = pi*ease(t, 5, 19)
        c, s = cos(angle), sin(angle)
        roll = -min(verts[:, 0]*s+verts[:, 2]*c)
        push = UNDER*s+(half+LIFT)*c
        h = max(roll, push)
        shift = .69*sin(2*angle)
        key(cake, frame, (x+shift, y, skillet.FLOOR+h), (0, -angle, 0))
        if angle <= 1.78:
            tip = x+shift-UNDER*c+(half+LIFT)*s
            key(tool, frame, (tip, y, skillet.FLOOR+h-push+.009), (0, -angle, 0))
        else:
            away = ease(t, 12.5, 17.5)
            level = ease(t, 14, 20)
            key(tool, frame, (x+half+.6+4.1*away, y, skillet.FLOOR+1.3+4.4*away),
                (0, -1.78*(1-level), 0))


def fry(view, *, mix):
    load = mix is CHEESE
    pan = oiled_pan(Heat.TO_LOW if load else Heat.MEDIUM)
    tool = spatula()
    if load:
        last_column = shaping_board(BOARD_X, BOARD_TOP)
    for i, (x, y) in enumerate(PAN):
        hit = 12+i*18 if load else 1
        flip = 56+i*16 if load else 14+i*28
        length = 13 if load else 21
        second = flip+length
        lower = ((hit, 0), (flip+4, 1))
        upper = ((hit, 0), (flip+3, .32), (second, .32), (min(105, second+13), 1))
        cake = fritter(mix, i, lower=lower, upper=upper, wall=None if load else pan['wall'])
        if load:
            source = (last_column, ROWS[i], BOARD_TOP)
            if i:
                _return(tool, mix, hit-16, hit-11, (*PAN[i-1], skillet.FLOOR), source)
            _transfer(tool, cake, mix, hit-11, 13, source, (x, y, skillet.FLOOR))
        if load and not i:
            _return(tool, mix, 50, flip, (*PAN[2], skillet.FLOOR), (x, y, skillet.FLOOR))
        elif load:
            # Keep the empty blade above the thicker cutlets until the next
            # lane is reached. Only the last stroke descends vertically.
            key(tool, flip-1, (x+mix.radius+.45, y, skillet.FLOOR+3.4), (0, 0, 0))
        _turn(tool, cake, mix, i, flip, length)
        contact_heat(pan, mix, i, hit)
        vapour = steam(pan, x-1, y+1.68, skillet.FLOOR+mix.thickness, 4.65, i)
        for f, amount in ((hit, 0), (hit+8, 1), (flip+4, 1), (flip+8, 0), (second, 0), (second+5, 1)):
            scale_at(vapour, f, (amount,)*3)
    if load:
        cam = camera((-19, 4.5, 3.8), 96, 42 if view == 'main' else 54)
        pos = cam.location.copy()
        for f, dx, width in ((46, 0, 96), (61, 22, 68)):
            key(cam, f, (pos.x+dx, pos.y, pos.z))
            cam.data.ortho_scale = width
            cam.data.keyframe_insert('ortho_scale', frame=f)
    else:
        camera((3.5, 5, 3.35), 63 if view == 'main' else 70, 41 if view == 'main' else 54, 9)


def plate_batch(view, *, mix, serve=False):
    trivet(DRAIN_X)
    tray = platter.platter('Draining platter', (DRAIN_X, 0, 0))
    paper = draining_paper(tray, platter.FLOOR)
    if serve:
        trivet()
        plate.plate()
    else:
        pan = oiled_pan(Heat.LOW if mix is CHEESE else Heat.MEDIUM)
    tool = spatula()
    previous = None
    for i, (x, y) in enumerate(PAN):
        start = 3+32*i
        u, v = DINNER[i]
        lined = DRAIN_X+u, v, platter.FLOOR+SURFACE+.02
        oil_patch(paper, u, v, mix.radius, None if serve else start+17)
        cake = fritter(mix, i, lower=GOLDEN, upper=GOLDEN)
        if serve:
            source, target = lined, (*DINNER[i], plate.FLOOR)
        else:
            source, target = (x, y, skillet.FLOOR), lined
            contact_heat(pan, mix, i, 1, start+6)
        if previous is not None:
            _return(tool, mix, start-11, start, previous, source)
        _transfer(tool, cake, mix, start, 21, source, target, flipped=True)
        previous = target
        steam(cake, .7, 1.65, -mix.thickness/2, -4.7, i)
    key(tool, 96, (target[0]+5.1, target[1], 6.4))
    key(tool, 105, (target[0]+37, 5, 10.1), (0, -.54, 0))
    cam = camera((-12.7, 4, 2.85), 85, 43 if view == 'main' else 55)
    initial = cam.location.copy()
    for f, dx, dy, width in ((88, 0, 0, 85), (105, 12.7 if serve else -24.1, -4., 49 if serve else 55)):
        key(cam, f, (initial.x+dx, initial.y+dy, initial.z-2.3*(f == 105)))
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale', frame=f)
