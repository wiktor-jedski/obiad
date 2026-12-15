"""Wash the intact broccoli, cut across the branches and divide each fork."""

from math import cos, pi, sin

from mathutils import Euler, Vector
from mathutils.bvhtree import BVHTree

from assets.cookware.board import board
from assets.fixtures.faucet import faucet
from assets.ingredients.broccoli import head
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
    # The centre ray alone can pass through a narrow gap between two sprays.
    jet = [Vector((0, .36, 10))]
    jet.extend(Vector((.38*cos(i*pi/4), .36+.38*sin(i*pi/4), 10)) for i in range(8))
    for f in FRAMES:
        t = ease(f, 6, 79)
        drain = ease(f, 81, 103)
        # Roll the dome into the stream, then tip the stalk back up to drain.
        rotation = Euler((1.46+.1*sin(pi*t)-.46*drain, .33*sin(f*.074+.42), -.21*cos(f*.091)))
        center = Vector((3.17-6.34*t+4.9*drain, .43+.17*cos(f*.17), .69+.7*drain))
        matrix = rotation.to_matrix()
        pos = center-matrix @ Vector((0, 3.19, 1.84))
        key(plant, f, pos, rotation)
        inv = matrix.transposed()
        down = inv @ Vector((0, 0, -1))
        hits = (crown.ray_cast(inv @ (p-pos), down)[3] for p in jet)
        heights[f] = 9.84-min((h for h in hits if h is not None), default=21)
        for track, point in zip(tracks, edge):
            track[f] = pos+matrix @ point
    for i, track in enumerate(tracks):
        runoff(track, 13+11*i, 41+11*i)
    leaf_spray(heights)
    camera((-1.4, -.35, .58), 37, 39 if view == 'main' else 49, -10)


def divide(view):
    board()
    tool = knife()
    _, trunk, forks = head()
    lanes = (7.4, 0, -7.4)
    hits = (93, 75, 57)
    cuts = [(14, 0, 15), *reversed(list(zip(hits, lanes, (15,)*3)))]
    draw(tool, cuts, 9.15)
    key(tool, 41, (-4.2, -3.5, 6))
    for f in range(14, 44):
        key(trunk, f, (-11.9*ease(f, 20, 33), -3.8*ease(f, 14, 21), 0))
    for i, (fork, halves) in enumerate(forks):
        start = fork.location.copy()
        for f in range(14, 54):
            spread = ease(f, 16, 25)
            turn = -pi/2*ease(f, 29, 42)
            align = ease(f, 42, 53)
            x = ((1-spread)*start.x+spread*(i-1)*7.7)*(1-align)+1.2*align
            z = start.z*(1-ease(f, 23, 30))
            y = 3.6+(lanes[i]-3.6)*ease(f, 27, 41)
            key(fork, f, (x+3.6*sin(turn), y-3.6*cos(turn), z), (0, 0, turn))
        for side, piece in zip((-1, 1), halves):
            hit = hits[i]
            key(piece, hit, (0, 0, 0))
            key(piece, hit+10, (side*.72, 1.8*side, 0))
    camera((.8, 0, 2.92), 47, 42 if view == 'main' else 60, 6)
