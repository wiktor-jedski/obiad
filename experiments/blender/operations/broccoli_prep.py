"""Wash the intact broccoli, cut across the branches and divide each fork."""

from math import cos, pi, sin

from mathutils import Euler, Vector
from mathutils.bvhtree import BVHTree

from assets.cookware.board import board
from assets.fixtures.faucet import faucet
from assets.ingredients.broccoli import PITCH, head
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from operations.cut import draw


def wash(view):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (6, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    plant, _, pairs = head()
    # Sample the actual tips for the impact height and the dripping edge.
    tips, faces, edge = [], [], []
    for fork, halves in pairs:
        for piece in halves:
            base = len(tips)
            vertices = [v.co+fork.location for v in piece.data.vertices]
            tips.extend(vertices)
            faces.extend(tuple(i+base for i in p.vertices) for p in piece.data.polygons)
            edge.append(min(vertices, key=lambda p: p.z-.06*p.y))
    crown = BVHTree.FromPolygons(tips, faces)
    heights, tracks = {}, [{} for _ in edge]
    for f in FRAMES:
        t = ease(f, 6, 79)
        drain = ease(f, 81, 103)
        pos = Vector((4.8-9.6*t+6*drain, -3.58+.29*cos(f*.17), -3.96+.8*drain))
        rotation = Euler((.1+.33*drain, .09*sin(f*.14), .11*cos(f*.15)))
        key(plant, f, pos, rotation)
        inv = rotation.to_matrix().transposed()
        hit = crown.ray_cast(inv @ (Vector((0, .36, 10))-pos), inv @ Vector((0, 0, -1)))[3]
        heights[f] = 9.91-hit if hit else -11
        for track, point in zip(tracks, edge):
            track[f] = pos+rotation.to_matrix() @ point
    for i, track in enumerate(tracks):
        runoff(track, 13+11*i, 41+11*i)
    leaf_spray(heights)
    camera((-.4, -2, 1.91), 39, 36 if view == 'main' else 49, -10)


def divide(view):
    board()
    tool = knife()
    _, trunk, forks = head()
    lanes = (7.4, 0, -7.4)
    hits = (93, 75, 57)
    cuts = [(14, 0, 15), *reversed(list(zip(hits, lanes, (15,)*3)))]
    draw(tool, cuts, 5.2)
    key(tool, 41, (-4.2, -3.5, 6))
    for f in range(14, 44):
        key(trunk, f, (-11.9*ease(f, 20, 33), -3.8*ease(f, 14, 21), 0))
    for i, (fork, halves) in enumerate(forks):
        for f in range(14, 54):
            spread = ease(f, 16, 25)
            turn = -pi/2*ease(f, 29, 42)
            align = ease(f, 42, 53)
            x = (i-1)*(PITCH+2.35*spread)*(1-align)+1.2*align
            y = 3.6+(lanes[i]-3.6)*ease(f, 27, 41)
            key(fork, f, (x+3.6*sin(turn), y-3.6*cos(turn), 0), (0, 0, turn))
        for side, piece in zip((-1, 1), halves):
            hit = hits[i]
            key(piece, hit, (0, 0, 0))
            key(piece, hit+10, (side*.72, 1.8*side, 0))
    camera((.8, 0, 2.92), 47, 42 if view == 'main' else 60, 6)
