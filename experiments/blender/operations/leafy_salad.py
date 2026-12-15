"""Settle one mixed pass of toppings across a bed of spun lettuce."""

from math import cos, pi, sin, sqrt
from random import Random

import bpy
import numpy as np

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.blue_cheese import blue_cheese_material, cheese_cube
from assets.ingredients.cabbage import tissue_material
from assets.ingredients.citrus import orange_bite
from assets.ingredients.lettuce import COUNT, lettuce
from assets.ingredients.onion_strip import onion_strip
from assets.ingredients.walnut import walnut_piece
from core.camera import camera
from core.geometry import Surface
from core.motion import key
from operations.salad_spinner import _land


def _surface(piece, graph):
    if piece.type == 'MESH':
        return Surface.evaluated(piece, graph)
    parts = [Surface.evaluated(o, graph) for o in piece.children]
    offsets = np.cumsum([0]+[len(p.points) for p in parts])
    return Surface(np.vstack([p.points for p in parts]),
                   np.vstack([p.faces+offset for p, offset in zip(parts, offsets)]))


def _drop(piece, land):
    x, y, z = piece.location
    if land > 19:
        key(piece, 1, (x, y, z+56.052+1.82*(land-19)))
    for f in range(land-18, land+1):
        # Equal approach speeds keep each queue behind the preceding release.
        t = land-f
        key(piece, f, (x, y, z+t*(4.41-.072*t)))


def _toppings():
    # Blender renames repeated objects when appending scenes, changing Object Info Random.
    vein = 'vein_offset'
    material = blue_cheese_material(vein_attribute=vein)
    for i in range(20):
        yield onion_strip(2*i, strips=False)
        yield orange_bite(i%5)
        yield walnut_piece(i, 2*(i%2)-1, 2*(i//2%2)-1)
        yield onion_strip(2*i+1, strips=False)
        cube = cheese_cube(material)
        cube[vein] = i/20
        yield cube
    for i in (40, 41):
        yield onion_strip(i, strips=False)


def _seat(surface, pile, rng, shoulder):
    """Try landing sites across the bowl. Keep the lowest supported pose."""
    radius, height = shoulder
    center = (surface.lo[:2]+surface.hi[:2])/2
    offsets = surface.points[:, :2]-center
    half_width = surface.hi[0]-center[0]
    phase = rng.uniform(-pi, pi)
    best = None
    sites = 18
    for j in range(sites):
        a = phase+2.4*j
        axis = np.array((cos(a), sin(a)))
        # Stay inside the bowl along each ray, leaving two lanes for the servers.
        along = offsets @ axis
        across = offsets @ (-axis[1], axis[0])
        reach = (np.sqrt((radius-.04)**2-across**2)-along).min()
        r = reach*sqrt((j+rng.random())/sites)
        if abs(r*axis[0])+half_width > 9.21:
            continue
        x, y = r*axis-center
        trial = Surface(surface.points+(x, y, 0), surface.faces)
        z = trial.drop(FLOOR, pile)
        settled = pile.pop()
        # A walnut can slip through a gap to the narrower foot of the bowl.
        if settled.lo[2] < height:
            continue
        if best is None or z < best[2]:
            best, support = (x, y, z), settled
    assert best is not None, 'No supported site clear of bowl walls and servers'
    pile.append(support)
    return best


def salad(*, assembling=False):
    shell = bowl()
    greens = tissue_material()
    cuts = []
    rng = Random(310)
    for i in range(COUNT):
        for j in range(6):
            piece = lettuce(None, greens, i, j)
            _land(piece, i, j, piece.location.copy())
            piece.location.xy *= 1.19
            piece.location.z += FLOOR-.51*i
            cuts.append((piece, 4+round(.52*(6*i+j))))
    bed = len(cuts)
    for i, piece in enumerate(_toppings()):
        piece['body'] = piece.name
        if piece.name.startswith('Onion strip'):
            piece['role'] = 'soft'
        tilt = rng.uniform(-.13, .13)
        if piece.type == 'EMPTY':
            tilt += pi/2
        piece.location = (0, 0, 0)
        piece.rotation_euler = (tilt, rng.uniform(-.12, .12), rng.uniform(-pi, pi))
        cuts.append((piece, 39+round(.52*i)))
    graph = bpy.context.evaluated_depsgraph_get()
    pile = []
    for i, (piece, land) in enumerate(cuts):
        piece['inside'] = shell.name
        surface = _surface(piece, graph)
        if i < bed:
            if surface.lo[2] < FLOOR:
                lift = FLOOR-surface.lo[2]
                piece.location.z += lift
                surface = surface.shifted(lift)
            pile.append(surface)
        else:
            piece.location = _seat(surface, pile, rng, shell['cavity'][2])
        if assembling:
            _drop(piece, land)
    return shell.parent, [p for p, _ in cuts], pile


def assemble_salad(view):
    salad(assembling=True)
    camera((0, 0, 5.3), 38 if view == 'main' else 43, 42 if view == 'main' else 60, 6)
