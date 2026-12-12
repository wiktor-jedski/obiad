"""Dress a pile of prepared cuts without disturbing its previous layers."""

from math import cos, sin, tau
from random import Random

import bpy
from mathutils import Euler, Vector

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.feta import feta
from assets.ingredients.herbs import parsley
from assets.ingredients.seasoning import salt_crystal
from assets.utensils.herb_board import herb_board
from assets.utensils.shaker import cap_holes, shaker
from core.camera import camera
from core.geometry import Surface
from core.materials import finish
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball
from core.timing import FRAMES, LAST
from effects.liquids import liquid
from operations.combine import combine_cuts
from operations.oil import GOLD, drizzle


def _depart(tool):
    """Retire the tool once it has cleared the frame."""
    for child in tool.children_recursive:
        hidden_at(child, LAST-1, False)
        hidden_at(child, LAST, True)


def _settle(shell, surfaces, pieces):
    graph = bpy.context.evaluated_depsgraph_get()
    for piece in pieces:
        piece['inside'] = shell.name
        piece.location.z = Surface.evaluated(piece, graph).drop(FLOOR, surfaces)


def drop_piece(piece, release, duration, start, rotation, *, delay=0, push=.18):
    """Constant horizontal velocity, accelerating descent; finish tumbling before contact."""
    piece['land'] = release+duration
    end = piece.location.copy()
    spin = Vector(piece.rotation_euler)
    for dt in range(duration+1):
        t = dt/duration
        point = start.lerp(end, t)
        point.z = start.z+(end.z-start.z)*t*(push+(1-push)*t)
        key(piece, release+dt, point, Vector(rotation).lerp(spin, ease(dt, delay, duration-1)))


def salt(shell, surfaces, animate):
    if animate:
        body, holes = shaker(pepper=False)
    else:
        holes = cap_holes()
    grains = []
    first, last = 16, 76
    for f in FRAMES:
        sweep = ease(f, first-5, last+5)
        shake = sin((f-first)*tau/10)
        enter, leave = 1-ease(f, 1, first), ease(f, last, 102)
        pos = Vector((-5.7+13*sweep+.15*shake-25*enter+20*leave,
                      -1+3*sin(sweep*tau), 14.2+.34*shake))
        rot = Euler((.51, -2.29+.12*shake+.93*(enter+leave), 0))
        if animate:
            key(body, f, pos, rot)
        if first <= f <= last and f%2 == 0:
            hole = holes[2+(f//2)%2]
            point = pos+rot.to_matrix() @ (hole+Vector((0, 0, .39)))
            crystal = salt_crystal(None, (point.x, point.y, 0), f*.71)
            grains.append((crystal, f, point))
    _settle(shell, surfaces, [piece for piece, _, _ in grains])
    if animate:
        _depart(body)
        for piece, f, start in grains:
            hidden_at(piece, f-1, True)
            hidden_at(piece, f, False)
            drop_piece(piece, f, 8, start, (.4, .2, f*.71-1.6), push=.56)


def pile_top(surfaces, x, y):
    hits = [(Vector((x, y, FLOOR)), Vector((0, 0, 1)))]
    for s in surfaces:
        if s.lo[0] <= x <= s.hi[0] and s.lo[1] <= y <= s.hi[1]:
            pt, normal, _, _ = s.tree.ray_cast((x, y, 24), (0, 0, -1))
            if pt is not None:
                hits.append((pt, normal))
    return max(hits, key=lambda hit: hit[0].z)


def olive_oil(shell, surfaces, animate):
    start, end, flight = 16, 66, 5
    origin = (3.1, -1.32, 16.3)
    dx, dy = 11.6, 3.8
    gloss = finish('Olive oil', GOLD, .18)
    contacts = {}
    for f in range(start, end+1):
        t = ease(f, start, end)-.5
        pt, normal = pile_top(surfaces, origin[0]-3+dx*t, origin[1]+dy*t)
        contacts[f+flight] = pt.z
        if f%2 or abs(normal.z) < .33:
            continue
        rotation = normal.to_track_quat('Z', 'Y').to_euler()
        size = .51+.13*cos(f*.6)
        drop = liquid(ball('Oil dressing', pt, (size, size, .107), gloss, rot=rotation))
        if animate:
            scale_at(drop, f+flight-1, (0,)*3)
            scale_at(drop, f+flight+6, (1,)*3)
    if animate:
        def height(f):
            return contacts[max(start+flight, f)]

        bottle = drizzle(origin, height, start=start, end=end, flight=flight, width=.43,
                         travel_x=dx, travel=dy)
        _depart(bottle)


def crumble(shell, surfaces, animate):
    rng = Random(305)
    curds = []
    for i, (piece, center) in enumerate(feta()):
        f = 13+2*i
        x = center.x-3.1+.08*(f-13)
        y = 1.28*center.y-1.68
        piece.location = (x+.72, y, 0)
        piece.rotation_euler = tuple(rng.uniform(-.17, .17) for _ in range(3))
        curds.append((piece, f, Vector((x, y, 15.6)), center.y))
    _settle(shell, surfaces, [piece for piece, *_ in curds])
    if animate:
        for piece, f, start, row in curds:
            drop_piece(piece, f, 9, start, (0, 0, 0), delay=4, push=.3)
            for k in range(1, f):
                # The slab opens along its fault lines just before each edge breaks away.
                closed = 1-ease(k, max(1, f-24), f)
                key(piece, k, start+Vector((.85*closed-.08*(f-k), -.28*row*closed, 0)), (0, 0, 0))


def scatter(shell, surfaces, animate):
    tray = herb_board() if animate else None
    travel, slide = .166, .28
    poses = {}
    for f in FRAMES:
        tilt = .45*(ease(f, 1, 16)-ease(f, 77, 95))
        # Slow over the last cluster of cheese before bringing the board back.
        edge = -8.13+travel*max(0, f-18)-.93*ease(f, 57, 69)-31*ease(f, 78, 102)
        pos = Vector((edge, -1.73, 16.4))
        if animate:
            key(tray, f, pos, (0, tilt, 0))
        poses[f] = pos, tilt

    def board_point(k, release, column, y):
        pos, tilt = poses[k]
        d = min(1.09+column*2.08, slide*(release-k)-.98)
        return pos+Vector((-d*cos(tilt)+.083*sin(tilt), y, d*sin(tilt)+.083*cos(tilt)))

    leaves = []
    for i in range(12):
        column, lane = divmod(i, 3)
        f = 18+column*17+2*lane
        y = (lane-1)*1.98
        angle = i*1.52
        leaf = parsley(None, (0, 0, 0), angle)
        leaf.rotation_mode = 'ZYX'
        p = board_point(f, f, column, y)
        tilt = poses[f][1]
        leaf.location = (p.x+8*(travel+slide*cos(tilt)), p.y, 0)
        leaf.rotation_euler = (.17*cos(i), .28*sin(i), angle+1.79)
        leaves.append((leaf, f, p, column, y, angle))
    _settle(shell, surfaces, [leaf for leaf, *_ in leaves])
    if animate:
        _depart(tray)
        for leaf, f, p, column, y, angle in leaves:
            drop_piece(leaf, f, 8, p, (0, poses[f][1], angle))
            for k in range(1, f):
                key(leaf, k, board_point(k, f, column, y), (0, poses[k][1], angle))


def dress(view, *, layers, toppings, serve=False):
    shell = bowl()
    surfaces = combine_cuts(shell, layers, dropping=False)
    for topping in toppings:
        topping(shell, surfaces, topping is toppings[-1])
    cam = camera((0, 0, 7.7), 45, 41, 5)
    if serve:
        key(cam, 85, cam.location)
        cam.data.keyframe_insert('ortho_scale', frame=85)
        key(cam, 103, cam.location-Vector((0, 0, 3)))
        cam.data.ortho_scale = 37
        cam.data.keyframe_insert('ortho_scale', frame=103)
