"""Tear along the ribs, rinse the pieces in place and spin the basket dry."""

from math import cos, pi, sin, tau

import bpy
from mathutils import Vector

from assets.appliances.salad_spinner import HEIGHT, RADIUS, salad_basket, spinner_shell
from assets.fixtures.faucet import faucet
from assets.ingredients.cabbage import tissue_material
from assets.ingredients.lettuce import COUNT, lettuce
from core.camera import camera
from core.geometry import Surface
from core.materials import finish, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import ball, cyl
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from effects.liquids import liquid
from operations.rinse import basket_position


def _land(piece, i, j, center):
    a = -.28*i
    side = 2*(j%2)-1
    x, y = center.x, center.y+side*(.95+.49*cos(i+1.94*j))
    piece.location = (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), center.z+.68*i+.38)
    piece.rotation_euler = (side*.082, .068*cos(i+2*j), a+.71*sin(j*3+i))
    points = [piece.matrix_basis @ v.co for v in piece.data.vertices]
    if not i:
        piece.location.z -= min(p.z for p in points)
    radius = max(p.xy.length for p in points)
    if radius > RADIUS-.28:
        piece.location.xy *= 1-(radius-RADIUS+.54)/piece.location.xy.length


def _tear(piece, i, j, center):
    begin = 2+(i-COUNT+4)*24
    release = begin+10+2*(j//2)+j%2
    end = piece.location.copy()
    turn = Vector(piece.rotation_euler)
    side = j%2*2-1
    for f in range(1, release+12):
        arrive = 1-ease(f, begin-8, begin)
        pull = ease(f, begin, begin+6)
        rip = ease(f, begin+5, release)
        t = min(1, max(0, (f-release)/10))
        start = center+Vector((1.58*(j//2-1)*rip, side*1.14*pull, 15.92+32*arrive+.71*pull))
        p = start.lerp(end, t)
        p.z = start.z+(end.z-start.z)*t*t
        rot = Vector((.44-side*.21*pull, (1-j//2)*.35*rip, 0))
        p.y += center.y*(cos(rot.x)-1)*(1-t)
        p.z += center.y*sin(rot.x)*(1-t)
        key(piece, f, p, rot.lerp(turn, t))


def _load(*, tearing=False):
    basket = salad_basket()
    material = tissue_material()
    pieces = []
    for i in range(COUNT):
        for j in range(6):
            piece = lettuce(basket, material, i, j)
            center = piece.location.copy()
            _land(piece, i, j, center)
            pieces.append((piece, i, j, center))
    graph = bpy.context.evaluated_depsgraph_get()
    surfaces = [Surface.evaluated(p, graph) for p, *_ in pieces]
    for s in surfaces:
        assert s.lo[2] >= -.05 and s.hi[2] < HEIGHT and (s.points[:, :2]**2).sum(axis=1).max() < RADIUS**2, (
            s.lo, s.hi, (s.points[:, :2]**2).sum(axis=1).max()**.5)
    if tearing:
        for p, i, j, c in pieces[-24:]:
            _tear(p, i, j, c)
    return basket, surfaces


def tear_lettuce(view):
    _load(tearing=True)
    camera((0, 0, 9.1), 46 if view == 'main' else 49, 28 if view == 'main' else 46, 9)


def rinse_lettuce(view):
    basket, surfaces = _load()
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    heights, edge = {}, {}
    for f in FRAMES:
        x, y, z = basket_position(f)
        z -= 11.63
        a = 1.56*ease(f, 9, 85)
        key(basket, f, (x, y, z), (0, 0, a))
        u, v = -x*cos(a)+(.36-y)*sin(a), x*sin(a)+(.36-y)*cos(a)
        hits = [s.tree.ray_cast((u, v, HEIGHT), (0, 0, -1))[0] for s in surfaces]
        heights[f] = z+max((p.z for p in hits if p), default=0)
        edge[f] = x, y, z
    leaf_spray(heights)
    for i in range(9):
        drip = {f: (x+2.4*sin(3*i), y-5.7+1.38*cos(i), z) for f, (x, y, z) in edge.items()}
        runoff(drip, 16+8*i, 35+8*i)
    camera((0, 0, -2.05), 51 if view == 'main' else 55, 28 if view == 'main' else 39, 9)


def spin_lettuce(view):
    basket, surfaces = _load()
    wall, lid, crank = spinner_shell()
    basket['inside'] = wall.name
    catch = liquid(cyl('Collected water', (0, 0, -1.14), 10.36, .12, translucent('Water', WATER, .62), .041))
    for f in FRAMES:
        close = ease(f, 1, 16)
        key(lid, f, (0, 0, 6.46*(1-close)))
        a = tau*3.65*ease(f, 18, 99)
        key(crank, f, rot=(0, 0, a))
        key(basket, f, rot=(0, 0, a))
        fill = ease(f, 26, 91)
        scale_at(catch, f, (fill**.5, fill**.5, 1+2*fill))
        key(catch, f, (0, 0, -1.15+.12*fill))
    for i, surface in enumerate(surfaces[::2]):
        start = 25+i*2
        a = 2.4*i
        drop = liquid(ball('Spun water', (0, 0, 0), (.22, .22, .38), '#74d5f2'))
        z = surface.hi[2]
        for f in range(start, start+12):
            t = (f-start)/11
            r = 9.4+1.45*ease(t, 0, .35)
            key(drop, f, (r*cos(a+t*.35), r*sin(a+t*.35), z-(z+.8)*t*t))
            scale_at(drop, f, (sin(pi*t)**.33,)*3)
    camera((0, 0, 7.52), 48 if view == 'main' else 53, 29 if view == 'main' else 51, 10)
