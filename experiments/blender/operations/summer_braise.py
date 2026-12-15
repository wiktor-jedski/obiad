"""Load a braiser from the prep board; support the seasoning on the actual cut faces."""

from math import degrees, pi, sin

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.containers.measuring_jug import INTERIOR
from assets.cookware.dutch_oven import FLOOR, RADIUS, SEAT, dutch_oven
from assets.cookware.glass_lid import wide_lid
from assets.ingredients import courgette_dice
from assets.ingredients.garlic import crushed
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.seasoning import salt_crystal
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import liquid
from effects.rigid_food import _shape, bake_contacts
from effects.simmer import simmer
from effects.steam import steam
from operations.cover import jug_pour
from operations.crostini import frame_camera
from operations.dry_teaspoon import season_by_spoon
from operations.garlic_press import squeeze
from operations.garnish import pile_top
from operations.kielbasa_skillet import base
from operations.pan_pour import _limit
from operations.pour import volume
from operations.preheat import skillet_hob
from operations.slide import slide

WET = FLOOR+.39
BRAISED = 1.86
GOLD = '#c98229'
AMBER = '#c96822'


def _tip(first, last, x0, x1):
    pivot = transfer_board()
    # Full size chopping board with the smooth serving edge and lateral grooves.
    pivot.scale = (1.86, 2.33, 1)
    poses = {}
    for f in range(1, last+14):
        reach, leave = ease(f, 1, first), ease(f, last+1, last+13)
        tilt = .31*reach+.17*ease(f, first, last)-.41*leave
        x = x0+(x1-x0)*min(1, max(0, (f-first)/(last-first)))
        lip = Vector((x+15*(1-reach)+45*leave, 39*leave, 14.72))
        key(pivot, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _seat(items, pile, floor, wall, poses, *, upright=False):
    # Evaluate all the upright landing poses together before writing any keys.
    graph = bpy.context.evaluated_depsgraph_get()
    for piece, release, x, y, clearance in items:
        piece['inside'] = wall
        pos = piece.location.copy()
        shape = _shape(piece, graph)
        pos.z += shape.drop(floor, pile)
        piece.location = pos
        if poses:
            slide(piece, poses, release, x, y, .031-shape.lo[2],
                  0, pos, piece.rotation_euler.z, clearance)
            if upright:
                # The end of the arc is nearly vertical. Align the last two
                # frames over the landing footprint, not over the previous row.
                for dt in (8, 9):
                    h = pos.z+(14.21-pos.z)*(1-(dt/10)**2)
                    key(piece, release+dt, (*pos.xy, h), (0, 0, piece.rotation_euler.z))


_BRAISE = []


def vegetables(pot, *, adding=False, cooked=False, simmering=False):
    pieces = base(pot)
    graph = bpy.context.evaluated_depsgraph_get()
    pile = [_shape(piece, graph) for piece in pieces]
    palette = courgette_dice.soften(22, 79) if simmering else None
    cuts = []
    for row in range(6):
        for col in range(7):
            i = row*7+col
            part = courgette_dice.quarter(side=(-1)**i, cooked=cooked, simmer=palette)
            x, y = 3.28*(row-2.5), 3.03*(col-3)
            part.location = (x+.13*sin(i*1.83), y+.11*sin(i*.75), 0)
            part.rotation_euler.z = .26*sin(i*1.61)
            cuts.append((part, 10+6*row, 1.53+2.78*row, y, 1.34))
    poses = _tip(10, 52, -5.37, 13.53) if adding else None
    _seat(cuts, pile, FLOOR, pot['wall'], poses, upright=True)
    leaves = []
    for side in (-1, 1):
        bay = bay_leaf(None, (5.5, 4.24*side, 0), .54*side)
        leaves.append((bay, 52, 21.87, 4.24*side, 2.83))
    _seat(leaves, pile, FLOOR, pot['wall'], poses)
    pieces.extend(piece for piece, *_ in cuts+leaves)
    if adding:
        bpy.context.scene.frame_set(62)
        bake_contacts(pieces, [(bpy.data.objects[pot['wall']], None)], release=62)
        bpy.context.scene.frame_set(105)
    elif not _BRAISE:
        bpy.context.view_layer.update()
        bake_contacts(pieces, [(bpy.data.objects[pot['wall']], None)], release=62, final_only=True)
        _BRAISE.extend(piece.matrix_world.copy() for piece in pieces)
    else:
        for piece, pose in zip(pieces, _BRAISE, strict=True):
            piece.matrix_world = pose
    graph = bpy.context.evaluated_depsgraph_get()
    pile = [_shape(piece, graph) for piece in pieces]
    return pieces, pile


def broth(pot, level, color, *, bubbles=True):
    stock = liquid(cyl('Vegetable juices', (0, 0, 0), RADIUS-.41, 1, color, .06, pot, n=96))
    surface = group('Simmering juices', parent=pot)
    for f in FRAMES:
        h = level(f)
        key(stock, f, (0, 0, (FLOOR+h)/2))
        scale_at(stock, f, (1, 1, h-FLOOR))
        key(surface, f, (0, 0, h))
    if bubbles:
        for x in (-5.85, 5.85):
            simmer(group('Gentle heat', (x, 0, 0), surface), gentle=True)
    return surface


def salt_sites(pile, level):
    # Use the spoon's actual grain rotations. A single ray is not a safe
    # height when a grain straddles the edges of two cuts.
    grains = []
    for i in range(9):
        x, y = (i%3-1)*2.1, (i//3-1)*2.14
        # Settle each grain on a local crest, away from steep vertical edges.
        point = max((pile_top(pile, x+u, y+v)[0]
                     for u in (-.58, -.29, 0, .29, .58)
                     for v in (-.58, -.29, 0, .29, .58)), key=lambda p: p.z)
        grains.append(salt_crystal(None, (point.x, point.y, 0), i))
    graph = bpy.context.evaluated_depsgraph_get()
    sites = []
    supports = pile.copy()
    for grain in grains:
        z = _shape(grain, graph).drop(level, supports)
        sites.append((*grain.location.xy, z+.012))
    bpy.data.batch_remove(ids=[*grains, *(grain.data for grain in grains)])
    return sites


def _follow_cuts(pieces, release, dissolve):
    """Salt lands while the zucchini still rocks on the browned sausage."""
    scene = bpy.context.scene
    salt = [obj for obj in scene.objects if obj.name.startswith('Salt crystal')]
    land = {item: release+6+2*(i//3) for i, item in enumerate(salt)}
    for frame in range(release+5, dissolve):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        surfaces = [_shape(item, graph) for item in pieces
                    if abs(item.location.x) < 6 and abs(item.location.y) < 6]
        for item, hit in land.items():
            if frame < hit-1:
                continue
            shape = _shape(item, graph)
            # Dissolving grains get smaller than the vertical search increment;
            # bound the search from below by the face through the grain centre.
            seat = pile_top(surfaces, *item.location.xy)[0].z
            dz = shape.drop(seat, surfaces)+.022
            if frame >= hit or dz > 0:
                key(item, frame, (*item.location.xy, item.location.z+dz))
    scene.frame_set(105)


def load(view):
    pot = dutch_oven()
    skillet_hob(pot, Heat.MEDIUM)
    pieces, pile = vegetables(pot, adding=True)
    season_by_spoon(pot, salt_sites(pile, FLOOR), 69, dissolve=89)
    _follow_cuts(pieces, 69, 89)
    entry = group('Bring salt from front')
    bpy.context.scene.objects['Tasting spoon'].parent = entry
    key(entry, 55, (0, -44, 0))
    key(entry, 65, (0, 0, 0))
    contact = _limit(125, pi/2, lambda a: volume(INTERIOR, a, 0))
    z = pile_top(pile, -4.7, 1.24)[0].z
    jug_pour((-1.6, 1.24, 19.8), lambda _: z, start=80, end=97, flight=4,
             contact=degrees(contact), width=.78, approach=68, offset=59)
    broth(pot, lambda f: FLOOR+(WET-FLOOR)*ease(f, 84, 101), GOLD, bubbles=False)
    cam = camera((0, 0, 0), 72)
    for f in FRAMES:
        close = ease(f, 46, 67)
        frame_camera(cam, f, (12-9*close, 0, 9.4), 77-20*close,
                     (37 if view == 'main' else 49)+9*close, 12-8*close)


def garlic(pile, *, pressing=False):
    # Aim for the near, exposed shoulder of the central zucchini, not the pot floor.
    point = max((pile_top(pile, x, y)[0] for x in (-2.4, -1.7, -1.1, 0, .6)
                 for y in (-2.4, -1.5, -.8)), key=lambda pt: pt.z)
    if pressing:
        return squeeze(point, 1, 91, cloves=2, load=True)
    return crushed(point)


def press(view):
    pot = dutch_oven()
    skillet_hob(pot, Heat.MEDIUM)
    _, pile = vegetables(pot)
    broth(pot, lambda _: WET, GOLD, bubbles=False)
    garlic(pile, pressing=True)
    cam = camera((0, 0, 0), 50)
    for f in FRAMES:
        show = ease(f, 9, 29)-ease(f, 38, 48)+ease(f, 55, 74)-ease(f, 85, 100)
        frame_camera(cam, f, (1.7-3*show, 0, 10.77-3*show), 50-22*show,
                     (32 if view == 'main' else 47)-7*show, 7)


def cover(view):
    pot = dutch_oven()
    skillet_hob(pot, Heat.TO_LOW)
    _, pile = vegetables(pot, simmering=True)
    pulp = garlic(pile)
    scale_at(pulp, 23, (1, 1, 1))
    scale_at(pulp, 80, (1.32, 1.22, .16))
    color = tint(AMBER, [(12, GOLD), (83, AMBER)])
    top = broth(pot, lambda f: WET+(BRAISED-WET)*ease(f, 18, 83), color)
    lid = wide_lid(15.43)
    for f in FRAMES:
        opening = 1-ease(f, 1, 26)+ease(f, 78, 105)
        reach = ease(opening, .41, 1)
        key(lid, f, (-49*reach, 0, SEAT+9*opening), (0, -.49*reach, 0))
    for i, x in enumerate((-7, -.2, 6)):
        plume = steam(top, x, 3, 0, 10.1+i, x)
        scale_at(plume, 78, (0,)*3)
        scale_at(plume, 95, (1,)*3)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        finish = ease(f, 75, 105)
        frame_camera(cam, f, (3.4-3.4*finish, 0, 7.5-2*finish), 60-13*finish,
                     (36 if view == 'main' else 51)+16*finish, 7)
