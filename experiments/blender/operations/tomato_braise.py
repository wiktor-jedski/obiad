"""Fold diced tomatoes through the softened zucchini and season the exposed surfaces."""

from math import cos, sin
from random import Random

import bpy
from mathutils import Euler, Matrix

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.ingredients.blanch_tomato import HEIGHT, PITCH, cell
from assets.ingredients.cut_rosemary import needle
from assets.ingredients.herbs import parsley
from assets.ingredients.seasoning import peppercorn, seasoning_flake
from assets.utensils.turner import wooden_turner
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.rigid_food import _shape, bake_contacts
from effects.steam import steam
from operations.crostini import frame_camera
from operations.dry_teaspoon import season_by_spoon
from operations.garnish import pile_top
from operations.grind_pepper import grind
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.spice_mix import add_spoonful
from operations.stir_fry import feed_board
from operations.summer_braise import (
    AMBER,
    BRAISED,
    _seat,
    _tip,
    broth,
    garlic,
    salt_sites,
    vegetables,
)

JUICE = '#c33d15'
LEVEL = 2.26
_STIRRED = []


def _turn(f):
    reach = 1-ease(f, 45, 59)
    plunge = 1-ease(f, 55, 69)
    leave = ease(f, 87, 100)
    theta = -1.89+2.42*ease(f, 65, 89)
    r = 5.18+.53*sin(theta*2)
    pose = Euler((.32, 0, theta)).to_matrix().to_4x4()
    # Slow down at the surface and work into the packed cuts before
    # sweeping, rather than driving the edge through the top layer.
    pose.translation = (r*cos(theta)-38*reach**2, r*sin(theta)+35*leave**2,
                        1.84+13*reach+5.24*plunge+18*leave)
    return pose


def _tomatoes(pot, pile, adding):
    cells = []
    for i in range(28):
        row, lane = divmod(i, 7)
        strip, col = divmod((5*i)%9, 3)
        cut = cell(None, strip, col)
        # The grid uses the whole tomato as the common origin. Put each
        # detached cut's pivot over its own flat footprint for the slide.
        cut['body'] = cut.name
        cut.data.transform(Matrix.Translation(((1-col)*PITCH, (1-strip)*HEIGHT/3, 0)))
        cut.location = ((row-1.5)*4.29+.51*sin(i*1.52), (lane-3)*2.77+.21*cos(i), 0)
        cut.rotation_euler.z = .23*sin(i*3.4)
        cells.append((cut, 11+6*row, 1.6+2.78*row, (lane-3)*2.77, 1.36))
    poses = _tip(11, 29, -3.64, 9.91) if adding else None
    _seat(cells, pile, FLOOR, pot['wall'], poses)
    if adding:
        bpy.context.scene.frame_set(41)
    return [cut for cut, *_ in cells]


def _stew(*, adding=False):
    pot = dutch_oven()
    skillet_hob(pot, Heat.LOW)
    pieces, pile = vegetables(pot, cooked=True)
    if adding:
        pulp = garlic(pile)
        scale_at(pulp, 25, (1.32, 1.22, .16))
        scale_at(pulp, 57, (0, 0, 0))
    pieces.extend(_tomatoes(pot, pile, adding))
    if adding or not _STIRRED:
        spoon = wooden_turner()
        bpy.context.view_layer.update()
        bake_contacts(pieces, [(bpy.data.objects[pot['wall']], None)], release=41,
                      tool=(spoon, _turn), final_only=not adding)
        if adding:
            for f in FRAMES:
                pose = _turn(f)
                key(spoon, f, pose.translation, pose.to_euler())
        else:
            _STIRRED.extend(piece.matrix_world.copy() for piece in pieces)
            bpy.data.batch_remove(ids=[spoon, *spoon.children_recursive])
    else:
        for piece, pose in zip(pieces, _STIRRED, strict=True):
            piece.matrix_world = pose
    return pot, pieces


def _steam(top):
    for i, x in enumerate((-7, .4, 6)):
        steam(top, x, 4.5, 0, 10.1+i, x)


def fold(view):
    pot, _ = _stew(adding=True)
    color = tint(JUICE, [(19, AMBER), (55, '#ce5919'), (97, JUICE)])
    _steam(broth(pot, lambda f: BRAISED+(LEVEL-BRAISED)*ease(f, 19, 84), color))
    cam = camera((0, 0, 0), 74)
    for f in FRAMES:
        close = ease(f, 31, 57)
        frame_camera(cam, f, (11-11*close, 0, 9-2*close), 76-24*close,
                     (37 if view == 'main' else 49)+9*close, 12-6*close)


def _herbs(pot, pile, adding):
    rng = Random(4717)
    spots = []
    for _ in range(600):
        x, y = rng.uniform(-10.5, 10.5), rng.uniform(-10.5, 10.5)
        if x*x+y*y < 111 and all((x-u)**2+(y-v)**2 > 2.33**2 for u, v in spots):
            spots.append((x, y))
            if len(spots) == 30:
                break
    spots.sort()
    herbs = []
    for j in range(0, 30, 5):
        for col, (x, y) in enumerate(sorted(spots[j:j+5], key=lambda xy: xy[1])):
            i = col+j
            if i%5 == 4:
                sprig = seasoning_flake(pot, (0, 0, 0), i)
                sprig.active_material = mat('#95a64b')
                sprig.name = 'Marjoram'
                h = .14
            elif i%3 == 2:
                sprig = needle(pot, tip=i%2, silver=i%2 == 0)
                h = .022
            else:
                sprig = parsley(pot, (0, 0, 0), 0)
                h = .085
            sprig['inside'] = pot['wall']
            sprig['body'] = sprig.name
            sprig.rotation_euler = (0, 0, 0)
            sprig.location = (x, y, 0)
            sprig.rotation_euler.z = rng.uniform(-1.3, 1.3)
            herbs.append((sprig, h))
    graph = bpy.context.evaluated_depsgraph_get()
    poses = feed_board(None, 73, 93, height=13.8, approach=60, travel=13.5) if adding else None
    for i, (herb, h) in enumerate(herbs):
        z = _shape(herb, graph).drop(LEVEL-.035, pile)
        herb.location.z = z
        if adding:
            row, col = divmod(i, 5)
            release = 73+4*row
            landing = herb.location.copy()
            spin = herb.rotation_euler.copy()
            slide(herb, poses, release, 1.09+1.87*row, 1.98*(col-2), h, 0, landing, spin.z, .96)
            # The light leaves finish drifting before they settle vertically
            # into the narrow gaps between the tomatoes.
            key(herb, release+9, (*landing.xy, z+.19*(13.4-z)), spin)
    return [herb for herb, _ in herbs]


def _season(pot, pieces, adding):
    graph = bpy.context.evaluated_depsgraph_get()
    pile = [_shape(piece, graph) for piece in pieces]

    def level(x, y):
        return max(LEVEL, pile_top(pile, x, y)[0].z)

    # Keep the ground pepper on the same exposed faces beneath the herbs in
    # both the seasoning shot and the following simmer.
    spots = [(.99*i**.5*cos(2.4*i)-1.21, .99*i**.5*sin(2.4*i)) for i in range(1, 21)]

    def pepper_level(x, y):
        return max(level(x+dx, y+dy) for dx in (-.11, 0, .11) for dy in (-.11, 0, .11))+.13

    if adding:
        season_by_spoon(pot, salt_sites(pile, LEVEL), 12, dissolve=32)
        grind(pot, pepper_level, 21, 46, spots=spots)
        # The dry spice disperses at the surface before the herb board arrives.
        x, y = 4.07, -2.16
        z = max(level(x+dx, y+dy) for dx in (-.7, 0, .7) for dy in (-1, 0, 1))
        add_spoonful(pot, 'Sweet paprika', '#de3517', x, y, 53, z+.15, 85, powder=True)
        bpy.context.scene.frame_set(52)
    else:
        for i, (x, y) in enumerate(spots):
            grain = peppercorn(pot, (x, y, pepper_level(x, y)))
            grain.rotation_euler.z = i
            grain.scale = (.69, .58, .54)
    graph = bpy.context.evaluated_depsgraph_get()
    pile.extend(_shape(obj, graph) for obj in pot.children if obj.name.startswith('Peppercorn'))
    return _herbs(pot, pile, adding)


def season(view):
    pot, pieces = _stew()
    _season(pot, pieces, True)
    _steam(broth(pot, lambda _: LEVEL, JUICE))
    camera((.82, 0, 8.19), 55, 45 if view == 'main' else 57, 8)


def finish(view):
    pot, pieces = _stew()
    herbs = _season(pot, pieces, False)
    color = tint('#ab3514', [(3, JUICE), (97, '#ab3514')])
    top = broth(pot, lambda f: LEVEL+.27*ease(f, 3, 48)-.32*ease(f, 49, 102), color)
    _steam(top)
    for leaf in herbs:
        if leaf.location.z < LEVEL+.25:
            z = leaf.location.z
            for f in FRAMES:
                key(leaf, f, (*leaf.location.xy, max(z, LEVEL+.27*ease(f, 3, 48)-.32*ease(f, 49, 102))))
    cam = camera((0, 0, 0), 47)
    for f in FRAMES:
        close = ease(f, 4, 98)
        frame_camera(cam, f, (0, 0, 6.62-close), 51-9*close, (42 if view == 'main' else 53)+10*close,
                     -11+17*close)
