"""Brown the marinated chicken; reuse its oil and simmer julienne and broccoli uncovered."""

from math import cos, pi, sin, tau

import bpy

from assets.appliances.hob import Heat
from assets.cookware import plate, salad_bowl
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.aromatic_cuts import matchstick
from core.camera import camera
from core.geometry import Surface
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.liquids import liquid
from operations.broccoli_pot import crown
from operations.cover import jug_pour
from operations.gyros_bowl import BROWN, COATED, MEAT, TOTAL, colors, cut, site
from operations.preheat import skillet_hob
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, sweep
from operations.tip_fillings import pivot, slip

STOCK = '#e9a23c'
VEG = 102


def station(view, *, heating=False, wide=False):
    pan = skillet()
    skillet_hob(pan, Heat.TO_MEDIUM if heating else Heat.MEDIUM)
    if not heating:
        hot_oil(pan)
    pan_steam(pan, warming=heating)
    width = 75 if heating else 69 if wide else 65
    camera((4, 5, 6 if heating else 5.3), width, 43 if view == 'main' else 56, 17)
    return pan


def load(pan, veg, *, fry=False, cooking=False, done=False):
    layer = group('Loose vegetables' if veg else 'Marinated poultry', parent=pan)
    layer['role'] = 'soft'
    if not veg:
        shades = colors(COATED, BROWN, 57, 98) if fry else BROWN
        return [cut(layer, i, shades) for i in range(TOTAL)]
    pieces = [crown(i, layer, cooked=done, cooking=cooking) for i in range(6)]
    orange = '#f48823' if done else '#fe6919'
    if cooking:
        orange = tint(orange, [(21, orange), (93, '#f48823')])
    for i in range(VEG-6):
        part = group('Julienne', parent=layer)
        matchstick(part, 3.19+.23*sin(i*2.7), carrot=True, material=orange if i%4 else '#ff9c25')
        pieces.append(part)
    return pieces


def position(i, veg, *, plated=False):
    """Interleaved batches on the pan base; a tighter arrangement in the plate well."""
    z = plate.FLOOR if plated else FLOOR
    if veg:
        bank = i%3
        x = (bank-1)*(5.74 if plated else 7.12)
        if i < 6:
            y = (i//3-.5)*(5 if plated else 6.7)
            return (x, y, z), pi/2+.24*sin(i)
        row, side = divmod((i-6)//3, 2)
        y = (row-7.5)*(.79 if plated else 1.01)
        dx = (side-.5)*(5.2 if plated else 7.4)
        return (x+dx, y, z), .56*sin(i*1.27)+.4
    bank = i%4
    x, y = (bank%2-.5)*8.42, (bank//2-.5)*8.75
    if i < MEAT:
        y += (i//4-1.5)*1.46
        x += .39*sin(i)
    else:
        j = (i-MEAT)//4
        y += (j-2.5)*1.38
        x += 2.64*cos(i*1.27)
        z += 1.33 if 0 < j < 5 else .24
    spread = .91 if plated else 1.16
    return (x*spread, y*spread, z), .13*sin(i*1.47)


def place(pieces, veg, *, plated=False):
    for i, piece in enumerate(pieces):
        piece.location, piece.rotation_euler.z = position(i, veg, plated=plated)


def stir(pan, pieces, start, end, *, arc=tau, depth=.7):
    sweep(pan, start, end, arc, depth=depth)
    paddle = next(child for child in pan.children if child.name.startswith('Wooden turner'))
    approach = group('Turner clearance', parent=pan)
    paddle.parent = approach
    for frame, z in ((start-16, 29), (start-5, 0), (end, 0), (min(105, end+13), 29)):
        key(approach, frame, (0, 0, z))
    for i, piece in enumerate(pieces):
        x, y, z = piece.location
        angle = piece.rotation_euler.z
        for f in range(start, end+1, 2):
            t = ease(f, start, end)
            a = arc*t+sin(pi*t)*(.32*sin(i*1.72)-.0024*(x*x+y*y))
            r = 1+.08*sin(tau*t+i)*sin(pi*t)
            key(piece, f, (r*(x*cos(a)-y*sin(a)), r*(y*cos(a)+x*sin(a)), z),
                (0, 0, angle+a+.29*sin(i)*sin(pi*t)))


def tip_load(dish, pieces, targets, start, end, *, radius, height, lip_z=10.4, margin=2, exit_y=0):
    """Keep the pieces nearest the downhill lip in front, sweeping across the pan."""
    def lip(f):
        reach = ease(f, max(1, start-17), start)
        leave = ease(f, end+2, end+15)
        x = -2.3+10*ease(f, start, end)+(12 if start < 25 else 48)*(1-reach)+47*leave
        return x, exit_y*leave, lip_z+2*(1-reach+leave)

    def angle(f):
        return 1.72*(ease(f, start-10, end)-ease(f, end+4, end+18))

    poses = pivot(dish, radius, height, lip, angle)
    order = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
    for j, i in enumerate(order):
        release = round(start+(end-start)*(.38+.62*j/(len(order)-1)))
        target, yaw = targets[i]
        slip(pieces[i], poses, start, release, target, yaw, radius=radius, height=height, margin=margin)


def fry_meat(view):
    pan = station(view, heating=True, wide=True)
    bowl = salad_bowl.bowl().parent
    pieces = load(pan, False, fry=True)
    for i, piece in enumerate(pieces):
        pos, a = site(i)
        x, y, z = pos
        turn = 6.2-.023*(x*x+y*y)
        piece.location = (x*cos(turn)-y*sin(turn), x*sin(turn)+y*cos(turn), z)
        piece.rotation_euler.z = a+turn
    tip_load(bowl, pieces, [position(i, False) for i in range(TOTAL)], 21, 49,
             radius=12.23, height=salad_bowl.RIM)
    pool, glints = hot_oil(pan)
    for obj in [pool, *glints]:
        for f in range(37, 61):
            size = ease(f, 37, 60)**.5
            scale_at(obj, f, (size, size, size))
    stir(pan, pieces, 59, 99)
    sizzle(pan, 43, 105, FLOOR+.13)


def season_meat(view):
    pan = station(view)
    pieces = load(pan, False)
    place(pieces, False)
    occupied = []
    graph = bpy.context.evaluated_depsgraph_get()
    supports = [Surface.evaluated(piece, graph) for piece in pieces]

    def landing(x, y):
        hits = (s.tree.ray_cast((x, y, 5), (0, 0, -1))[0] for s in supports)
        return max((p.z for p in hits if p), default=FLOOR)+.3

    for pepper, first in ((False, 13), (True, 62)):
        shake(pan, occupied, pepper=pepper, level=1.86, first=first, duration=20, surface=landing)
    sizzle(pan, 1, 105, FLOOR+.13)


def fry_vegetables(view):
    pan = station(view, wide=True)
    pieces = load(pan, True)
    poses = feed_board(pan, 13, 43, height=10.8, travel=10)
    for i, piece in enumerate(pieces):
        pos, angle = position(i, True)
        if i < 6:
            row, col = i%3, i//3
            x, y = 2.42+4.62*row, (col-.5)*5.51
            release, z, margin = 15+11*row+col, .99, 1.5
        else:
            lane, tier = divmod(i-6, 3)
            row, lane = divmod(lane, 11)
            x, y = 2.42+4.62*row, (lane-5)*.98
            release, z, margin = 13+11*row+tier+lane%2, .31*tier, 1.72
        slide(piece, poses, release, x, y, z, 0, pos, angle, clearance=margin)
    stir(pan, pieces, 55, 97)
    sizzle(pan, 20, 105, FLOOR+.16)


def stock(pan, *, pouring=False, cooking=False):
    def level(f):
        fill = ease(f, 26, 87) if pouring else 1
        loss = ease(f, 1, 105) if cooking else 0 if pouring else 1
        return FLOOR+.071+.41*fill-.23*loss

    broth = liquid(cyl('Shallow broth', (0, 0, 0), 15.08, 1, translucent('Clear stock', STOCK, .76),
                       .07, pan, n=96))
    for f in FRAMES:
        depth = level(f)-FLOOR
        key(broth, f, (0, 0, FLOOR+depth/2))
        scale_at(broth, f, (1, 1, depth))
    return level


def pour_stock(view):
    pan = station(view)
    place(load(pan, True), True)
    level = stock(pan, pouring=True)
    jug_pour((3.1, 0, 17.5), level, contact=49.15, color=STOCK, offset=13, width=.86)
    sizzle(pan, 55, 105, FLOOR+.51)


def braise(view):
    pan = station(view)
    pieces = load(pan, True, cooking=True)
    place(pieces, True)
    stock(pan, cooking=True)
    stir(pan, pieces, 24, 88, arc=pi)
    sizzle(pan, 1, 105, FLOOR+.4)
