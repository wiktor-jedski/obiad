"""Turn a red kuri under the tap, trim the two ends and expose the seed chambers."""

from math import cos, pi, sin, tau

from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from assets.cookware.board import board
from assets.cookware.serving_bowl import porcelain
from assets.fixtures.faucet import faucet
from assets.ingredients.hokkaido import (
    BASE,
    DIE,
    FLAW,
    NECK,
    pulp,
    shell,
    squash_cube,
    whole,
)
from assets.utensils.knife import knife
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from operations.cut import draw, station


def _meshes(root, matrix=None):
    if matrix is None:
        matrix = Matrix.Identity(4)
    for child in root.children:
        transform = matrix @ child.matrix_basis
        if child.type == 'MESH':
            yield child, transform
        yield from _meshes(child, transform)


def _points(root):
    return [transform @ v.co for obj, transform in _meshes(root) for v in obj.data.vertices]


def wash_squash(view):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (7, .99), (79, .99), (85, .31)):
        key(lever, f, rot=(0, angle, 0))
    root, _, _ = whole()
    verts, faces = [], []
    for obj, transform in _meshes(root):
        start = len(verts)
        faces.extend([start+i for i in p.vertices] for p in obj.data.polygons)
        verts.extend(transform @ v.co for v in obj.data.vertices)
    tree = BVHTree.FromPolygons(verts, faces)
    hits, drips = {}, [{}, {}, {}]
    for f in FRAMES:
        t = ease(f, 2, 98)
        sweep = sin(t*tau)
        loc = (1.24+2.28*sin(t*2*tau)+4.23*ease(f, 87, 105), .36+2.56*sweep, -3.69)
        angles = (.41+tau*t, .48*sweep, .14+pi*t)
        key(root, f, loc, angles)
        inv = root.matrix_basis.inverted()
        for i, x in enumerate((0, -1.31, .28, 1.59)):
            sign = 1 if i == 0 else -1
            origin = inv @ Vector((x+(loc[0] if i else 0), .36 if not i else loc[1]-.7, sign*18))
            ray = inv.to_3x3() @ Vector((0, 0, -sign))
            point = tree.ray_cast(origin, ray)[0]
            world = root.matrix_basis @ point
            if not i:
                hits[f] = world.z-.04
            else:
                drips[i-1][f] = world
    leaf_spray(hits)
    for i, track in enumerate(drips):
        for start in range(14+5*i, 83, 24):
            runoff(track, start, start+15)
    camera((-.33, 0, .05), 47, 21 if view == 'main' else 38, 6)


def _draw(tool, lane, start, hit, height):
    # The bolster stays to the right of the broadest skin while the edge draws across it.
    key(tool, start, (-1.9, lane, height+1))
    key(tool, hit, (1.18, lane, .016))
    key(tool, hit+2, (1.54, lane, .15))
    key(tool, hit+10, (1.54, lane, height+1))


def _contact(points, angle):
    s, c = sin(angle), cos(angle)
    return -min(p.y*s+p.z*c for p in points)


def trim_squash(view):
    board()
    tool = knife()
    root, ends, chip = whole()
    points = _points(root)
    z = _contact(points, pi/2)
    for part in (root, *ends, chip):
        part.parent = None
        part['body'] = part.name
        part['cut_ceiling'] = z+max(p.y for p in points)+.1
    body = _points(root)
    for f in FRAMES:
        angle = pi/2*(1+ease(f, 55, 70))
        lift = _contact(body, angle)
        key(root, f, (-2, 0, lift), (angle, 0, 0))
        if f <= 89:
            key(chip, f, root.location, root.rotation_euler)
    for side, plane, end, frame in ((-1, NECK, ends[1], 17), (1, BASE, ends[0], 47)):
        _draw(tool, -plane, frame-14, frame, 2*z)
        pts = _points(end)
        for f in range(frame, frame+17):
            t = ease(f, frame, frame+16)
            angle = pi/2*(1+side*t)
            y = side*(abs(plane)+3.99*sin(t*pi/2))+plane*sin(angle)
            h = _contact(pts, angle)
            key(end, f, (-2-9*t, y, h+(z-_contact(pts, pi/2))*(1-t)), (angle, 0, 0))
    _draw(tool, -FLAW, 75, 89, NECK-BASE)
    key(chip, 92, (-2, -1.1, NECK), (pi, 0, 0))
    key(chip, 99, (-2, -2.6, _contact(_points(chip), pi)), (pi, 0, 0))
    key(tool, 105, (1.32, 0, 13.74))
    camera((1.1, 0, 7.65), 49, 33 if view == 'main' else 48, 7)


def _seeded(side):
    half = shell(side)
    seeds = pulp(side)
    seeds.parent = half
    seeds.location.z = -.38
    seeds.rotation_euler.x = side*pi/2
    return half, seeds


def halve_squash(view):
    board()
    tool = knife()
    _draw(tool, 0, 4, 41, NECK-BASE)
    key(tool, 63, (1, 8, 10.77))
    carrier = group('Turn cut faces up')
    for side in (-1, 1):
        half, _ = _seeded(side)
        half.parent = carrier
        half['body'] = half.name
        half['cut_ceiling'] = NECK-BASE+.1
        points = _points(half)
        for f in range(41, 79):
            t = ease(f, 46, 78)
            angle = pi+side*t*pi/2
            y = -side*(.35*ease(f, 41, 48)+6.24*sin(t*pi/2))
            key(half, f, (0, y, _contact(points, angle)), (angle, 0, 0))
    for f in FRAMES:
        turn = ease(f, 76, 102)
        key(carrier, f, (-2+2*turn, 0, 0), (0, 0, pi/2*turn))
    key(tool, 85, (1, 11, 6.42))
    key(tool, 105, (-1.8, 11, .03))
    camera((1.1, 0, 6.72), 49, 36 if view == 'main' else 51, 9)


def scoop_seeds(view):
    board()
    bowl = porcelain(-13.42)
    spoon = tablespoon()
    for i, side in enumerate((-1, 1)):
        half = shell(side)
        half.rotation_euler = (pi+side*pi/2, 0, pi/2)
        half.location = (6.14+side*6.59, 0, _contact(_points(half), half.rotation_euler.x))
        x = half.location.x+.38*side
        h = half.location.z
        seeds = pulp(side)
        start = 1+52*i
        for dt in range(52 if i else 46):
            f = dt+start
            dip = ease(dt, 0, 14)
            sweep = ease(dt, 7, 17)
            lift = ease(dt, 16, 25)
            carry = ease(dt, 23, 36)
            tip = ease(dt, 35, 44)-ease(dt, 46, 51)
            pitch = -.16-.44*dip+.47*lift
            roll = -1.87*tip
            px = x+(1.51*(1-sweep)+.15)*(1-lift)
            z = h+5.23-6.47*dip+(14-h)*lift
            loc = (px+(bowl.location.x-px)*carry, -2.13*carry, z)
            key(spoon, f, loc, (roll, pitch, 0))
            if dt < 16:
                key(seeds, f, (x, 0, h))
            elif dt <= 41:
                offset = spoon.rotation_euler.to_matrix() @ Vector((0, 0, 1.38))
                key(seeds, f, Vector(loc)+offset*(.2+.8*lift)+(1-lift)*Vector((0, 0, .97)),
                    (roll*.56, .11*lift, 0))
        key(seeds, start+44, (bowl.location.x, -.14, 9.16), (-.88, 0, 0))
        key(seeds, start+50, (bowl.location.x, 0, 3.16+2.42*i), (0, 0, .87*i))
    camera((4.67, 0, 5.94), 55, 43 if view == 'main' else 58, 4)


def cube_squash(view):
    """Split a batch of skin-on planks into batons, turn them and cross-cut."""
    tool = station()
    cuts = [(10+i*10, (i-1.5)*DIE, 10) for i in range(4)]
    cross = [(64+i*10, 1.65+(i-1.5)*DIE, 10) for i in range(4)]
    draw(tool, [*cuts, *cross], 4.65)
    for row in range(5):
        for col in range(5):
            piece = squash_cube(row*5+col, skin_face=0 if row % 2 else 1)
            x, y = (col-2)*DIE, (row-2)*DIE
            hit = cuts[min(row, 3)][0]
            key(piece, hit, (x-2, y, 0))
            y -= (4-row)*.42
            key(piece, hit+4, (x-2, y, 0))
            for f in range(45, 59):
                turn = ease(f, 45, 58)
                a = pi*turn/2
                key(piece, f, (-2+x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)+1.65*turn, 0), (0, 0, a))
            hit = cross[min(col, 3)][0]
            key(piece, hit, piece.location, piece.rotation_euler)
            px, py, _ = piece.location
            key(piece, hit+8, (px+1.58*(2-row)+.34*sin(col*3), py-(4-col)*1.57, 0),
                (0, 0, pi/2+.24*sin(col+4*row)))
