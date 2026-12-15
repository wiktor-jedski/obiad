"""Dry-fry the aromatics, wilt chopped spinach and season the reduced leaves."""

from math import cos, sin
from random import Random

from mathutils.bvhtree import BVHTree

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.baby_spinach import ribbons
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import liquid
from operations.bake_dish import heat_curls
from operations.mince_filling import _enter_turner
from operations.pinch_pair import pinch_pair
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.spice_mix import pour_tablespoon
from operations.stir_fry import aromatics, feed_board, stir_layer, sweep

TURN = 4.65


def _station(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    camera((.5, 4.2, 3.8), 68, 42 if view == 'main' else 54, 35)
    return pan


def dry_fry(view):
    pan = _station(view)
    aromatics(pan, adding=True)
    sweep(pan, 56, 95, 4.4)
    _enter_turner(pan, 56)
    heat_curls(pan, 1.18, start=48, strength=.61)


def _greens(pan, *, adding):
    layer = group('Spinach filling', parent=pan)
    onions = aromatics(layer)
    for i, piece in enumerate(onions.children):
        x, y, z = piece.location
        # Pull the ring of browned onion under the greens and fold some through the top.
        key(piece, 97 if adding else 1, (.59*x, .59*y, z+.47*(i%3 == 0)))
        if adding:
            key(piece, 54, (x, y, z))
    if adding:
        poses = feed_board(pan, 12, 42, travel=10.4)
        stir_layer(layer, 54, 97, TURN)
        sweep(pan, 54, 97, TURN)
        _enter_turner(pan, 54)
    else:
        layer.rotation_euler.z = TURN
    rng = Random(428)
    for i in range(120):
        row, col = divmod(i//4, 5)
        level = i%4
        x = 2.71*(row-2.5)+rng.uniform(-.63, .63)
        y = 3.37*(col-2)+rng.uniform(-.66, .66)
        z = FLOOR+.53*level
        bundle = ribbons(layer, i, adding=adding)
        if adding:
            slide(bundle, poses, 12+row*5+col%3+level, 1.38+row*2.35, (col-2)*2.02,
                  .52*level, 0, (x, y, z), i%6, clearance=1.62)
        for f in range(54, 106, 2) if adding else (104,):
            mix = ease(f, 54, 97)
            wilt = ease(f, 54+level*3, 103)
            angle = -.014*(x*x+y*y)*mix
            u = 1-.22*mix
            loc = (u*(x*cos(angle)-y*sin(angle)), u*(x*sin(angle)+y*cos(angle)),
                   z-.28*level*wilt)
            rot = (0, 0, i%6+angle)
            size = (1-.18*wilt, 1-.23*wilt, 1-.5*wilt)
            if adding:
                key(bundle, f, loc, rot)
                scale_at(bundle, f, size)
            else:
                bundle.location, bundle.rotation_euler, bundle.scale = loc, rot, size
    return layer


def wilt(view):
    pan = _station(view)
    _greens(pan, adding=True)
    juice = liquid(cyl('Spinach juices', (0, 0, 0), 12.32, 1,
                       translucent('Green cooking liquid', '#9eb651', .72), .09, pan))
    for f in FRAMES:
        amount = ease(f, 26, 59)-ease(f, 63, 101)
        key(juice, f, (0, 0, FLOOR+.46*amount))
        scale_at(juice, f, (amount**.3, amount**.3, .92*amount))
    heat_curls(pan, 2.5, start=31, end=105, strength=1.2)


def _surface(layer):
    # The cooked leaves are uneven: rest the salt on the first strip below each fall.
    verts, faces = [], []
    for part in layer.children_recursive:
        if part.type != 'MESH':
            continue
        transform = part.matrix_basis.copy()
        parent = part.parent
        while parent is not layer.parent:
            transform = parent.matrix_basis @ transform
            parent = parent.parent
        offset = len(verts)
        verts.extend(transform @ v.co for v in part.data.vertices)
        faces.extend(tuple(offset+i for i in p.vertices) for p in part.data.polygons)
    food = BVHTree.FromPolygons(verts, faces)

    def landing(x, y):
        hit = food.ray_cast((x, y, 5), (0, 0, -1))[0]
        return max(FLOOR+.3, hit.z+.19) if hit else FLOOR+.3

    return landing


def season(view):
    pan = _station(view)
    surface = _surface(_greens(pan, adding=False))
    heat_curls(pan, 1.6, strength=.52)
    pinch_pair(pan, 1.45, surface=surface)
    pour_tablespoon('Lemon juice', '#ffec86', (-1, 1.95, 10.1),
                     lambda f: surface(-1, -.4)-.21, 72, 89)
