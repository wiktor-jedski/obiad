"""Tip drained coils and a skillet of sauce, then fold, scatter and serve."""

from math import atan, cos, hypot, pi, sin, tau

import bpy
from mathutils import Vector

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.cookware.skillet import skillet
from assets.ingredients.herbs import parsley
from assets.ingredients.spaghetti import GOLD, portion
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.geometry import Surface
from core.materials import finish, tint
from core.motion import ease, key, scale_at
from core.primitives import ball, group, lathe
from core.timing import FRAMES, LAST
from effects.liquids import CUTTER_HALF_HEIGHT, horizontal_cut, liquid
from effects.steam import steam
from operations.crostini import frame_camera
from operations.olive_sauce import FINISH, REDUCED, morsel
from operations.pour import flow, tip
from operations.slide import slide
from operations.spaghetti import tip as tip_spaghetti
from operations.stir_fry import feed_board

HEIGHT = 7.6
DRESSED = '#f78b32'
LIP = (3.77, 0, 15.43)
POUR = 46
EMPTY = 70
TURN = .88


def _pour_pan():
    pan = skillet()
    profile = [tuple(p) for p in bpy.data.objects[pan['wall']]['cavity']]
    radius, rim = profile[-1]
    fill = [(0, profile[0][1]), *profile, (0, rim)]
    plane = horizontal_cut('Reduced sauce', fill, REDUCED, pan)
    reach = atan((rim-FINISH)/radius)
    angles = tip(pan, plane, profile, LIP, reach, POUR, EMPTY,
                 approach=30, retreat=(71, 84), offset=57)
    flow('Olive sauce stream', REDUCED, LIP, -LIP[0], lambda _: FLOOR+HEIGHT-.29,
         2.24, angles, 5, ripples=False, highlight='#ff8958')
    path = {}
    for f in range(1, EMPTY+1):
        arrive = ease(f, 30, POUR)
        tilt = angles.get(f, reach*arrive)
        head = radius*sin(reach-tilt)/cos(reach) if f < POUR else 0
        x = LIP[0]+57*(1-arrive)
        z = LIP[2]-head
        # Keep the cutter centred across the full width of the entering skillet.
        key(plane, f, (x+radius*cos(tilt)+rim*sin(tilt), 0, z-CUTTER_HALF_HEIGHT))
        path[f] = x, z
    return path


def _carry(piece, i, path):
    """Follow the contracting free surface to the low lip, then fall with the jet."""
    row, col = divmod(i, 3)
    release = 49+5*row
    end = piece.location.copy()
    for f in range(1, release+1):
        x, z = path[f]
        progress = ease(f, release-13, release)
        # The floating ranks stay separated as the remaining pool contracts.
        edge = .61*(release-max(f, 39))-1.04
        key(piece, f, (x+edge, (col-1)*(4.13-1.97*progress), z-.21+.96*progress))
    start = piece.location.copy()
    for dt in range(1, 8):
        t = dt/7
        point = start.lerp(end, t)
        point.z = start.z+(end.z-start.z)*t*t
        key(piece, release+dt, point, (.29*sin(pi*t), 0, (1.7*i)%tau*t))


def _gravy(dish, food, coating):
    # Most of the sauce runs between strands, leaving a shallow red pool at the foot.
    pool = liquid(lathe('Pasta sauce', [(0, 0), (9.94, 0), (10.72, .72), (11.26, 1.6),
                                        (11.17, 1.79), (0, 1.79)], REDUCED, (0, 0, FLOOR), dish))
    if coating:
        for f in range(51, 79):
            growth = ease(f, 51, 78)
            scale_at(pool, f, (growth**.5, growth**.5, growth))
    for i in range(9):
        a = i*tau/9
        trail = liquid(ball('Tomato dressing', (0, 0, 0), (3.65, 1.36, .44),
                            REDUCED, food, (0, .24, a)))
        for f in range(51, 100) if coating else (LAST,):
            spread = ease(f, 51+i%3, 73)
            fold = ease(f, 80, 99)
            r = (3.33+1.93*fold)*spread
            key(trail, f, (r*cos(a), r*sin(a), FLOOR+HEIGHT-.51-1.2*fold))
            scale_at(trail, f, (spread, spread*(1-.45*fold), spread))


def _dish(*, coating=False):
    shell = bowl()
    dish = shell.parent
    food = group('Spaghetti in sauce', parent=dish)
    food['inside'] = shell.name
    if coating:
        color = tint(GOLD, [(53, GOLD), (78, '#ffb646'), (99, DRESSED)])
        color.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .29
        nest = tip_spaghetti(food, (0, 0, FLOOR), 1, 42, grams=600, radius=10,
                             height=HEIGHT, color=color, exit_x=-60)
        path = _pour_pan()
    else:
        nest = portion(food, (0, 0, FLOOR), grams=600, radius=10, height=HEIGHT,
                       color=finish('Tomato coated', DRESSED, .29))
    _gravy(dish, food, coating)
    for i in (-1, 1):
        curl = steam(dish, i*3.49, 2.12, FLOOR+HEIGHT-.3, 6.84, i)
        if coating:
            scale_at(curl, 34, (0,)*3)
            scale_at(curl, 44, (1,)*3)
    # Measure the actual noodle pile, not a smooth proxy, at rest. The same
    # deterministic coil paths and cuts support the herbs in both later shots.
    pieces = []
    for i in range(15):
        row, col = divmod(i, 3)
        piece = morsel(food, i)
        piece.location = (-5.85+2.09*row+.14*cos(i), (col-1)*2.21+.12*sin(i), 0)
        piece.rotation_euler.z = 1.7*i
        pieces.append(piece)
    bpy.context.scene.frame_set(LAST)
    graph = bpy.context.evaluated_depsgraph_get()
    surfaces = [Surface.evaluated(nest.children[0], graph)]
    for i, piece in enumerate(pieces):
        body = next(c for c in piece.children_recursive if c.type == 'MESH')
        piece.location.z = Surface.evaluated(body, graph).drop(FLOOR, surfaces)
        if coating:
            _carry(piece, i, path)
    if not coating:
        food.rotation_euler.z = TURN
    return dish, food, nest, pieces


def _toss(food, nest, start, end, times):
    paddles = [wooden_turner() for _ in range(2)]
    # Pinch and lift the outer coils between the paddles, folding them inward.
    strands = nest.children[0]
    strands.shape_key_add(name='Settled')
    fold = strands.shape_key_add(name='Lifted edges')
    for vertex in fold.data:
        x, y, z = vertex.co
        vertex.co = x*.91, y*.97, z+.023*x*x
    for f in range(start, end+1):
        t = times*ease(f, start+5, end-6)
        rise = sin(pi*t)**2
        turn = TURN*(t+(0 if times == 1 else 1))
        key(food, f, (0, 0, 2.44*rise), (0, 0, turn))
        fold.value = rise
        fold.keyframe_insert('value', frame=f)
        leave = 1-ease(f, start, start+5)+ease(f, end-6, end)
        radius = 9.18-.68*rise+8*leave**2
        # The wide pouring shot sees far above the bowl, especially from high.
        height = 2.1+4.4*rise+30*leave+70*leave**3
        for i, paddle in enumerate(paddles):
            a = turn+i*pi
            key(paddle, f, (radius*cos(a), radius*sin(a), height),
                (.26+.18*rise, 0, a+pi/2))


def coat(view):
    _, food, nest, _ = _dish(coating=True)
    _toss(food, nest, 78, LAST, 1)
    cam = camera((0, 0, 13), 72)
    for f in FRAMES:
        pan = ease(f, 26, 45)
        close = ease(f, 72, 94)
        frame_camera(cam, f, (-5.6+17*pan-11.4*close, 8*(pan-close), 16+2*pan-10*close),
                     84+16*pan-41*close, (53 if view == 'high' else 35)+11*close, 4)


def _parsley(food, nest, pieces, sprinkling):
    if sprinkling:
        poses = feed_board(food.parent, 14, 74, travel=15.8, height=15.72)
    leaves = []
    for i in range(20):
        row, col = divmod(i, 5)
        x, y = (row-1.5)*3.3+.23*sin(i), (col-2)*2.12+.09*cos(i)
        leaf = parsley(food, (x*cos(TURN)+y*sin(TURN), y*cos(TURN)-x*sin(TURN), 0), 1.91*i)
        leaves.append(leaf)
    graph = bpy.context.evaluated_depsgraph_get()
    surfaces = [Surface.evaluated(nest.children[0], graph)]
    surfaces.extend(Surface.evaluated(c, graph) for p in pieces
                    for c in p.children_recursive if c.type == 'MESH')
    for i, leaf in enumerate(leaves):
        row, col = divmod(i, 5)
        leaf.location.z = Surface.evaluated(leaf, graph).drop(FLOOR, surfaces)
        if sprinkling:
            # The board is world-aligned. Undo the settled bowl rotation for its load.
            end = leaf.location.copy()
            leaf.parent = food.parent
            leaf['inside'] = food['inside']
            world = food.matrix_basis @ end
            slide(leaf, poses, 14+row*19+col, 1.4+row*3.06, (col-2)*1.99, .083,
                  0, world, TURN+1.91*i, .98)
    return leaves


def sprinkle(view):
    _, food, nest, pieces = _dish()
    _parsley(food, nest, pieces, True)
    camera((6.31, 0, 8.44), 47, 42 if view == 'main' else 61, 6)


def serve(view):
    dish, food, nest, pieces = _dish()
    herbs = _parsley(food, nest, pieces, False)
    _toss(food, nest, 1, 79, 2)
    for i, herb in enumerate(herbs):
        rest = herb.location.copy()
        clear = all(hypot(p.location.x-rest.x, p.location.y-rest.y) > 1.82 for p in pieces)
        for f in range(6, 74):
            t = 2*ease(f, 6, 73)
            rise = sin(pi*t)**2
            sink = .7*t if clear else 0
            key(herb, f, rest+Vector((0, 0, (.83+.54*sin(i))*rise-sink)))
    cam = camera((0, 0, 8.1), 46)
    for f in FRAMES:
        service = ease(f, 79, 103)
        key(dish, f, (0, -4.65*service, 0))
        frame_camera(cam, f, (0, -4.65*service, 8.1-2.27*service), 64-21*service,
                     57 if view == 'high' else 43, 6)
