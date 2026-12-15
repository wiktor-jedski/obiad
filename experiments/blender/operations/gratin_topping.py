"""Scatter cheese from the grating board and lay narrow ribbons of egg over the shreds."""

from math import cos, pi, sin
from random import Random

import bpy
from mathutils import Vector

from assets.cookware.dipping_dish import INTERIOR, dipping_dish
from assets.ingredients.gratin import sauce
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, key, scale_at
from core.primitives import ball
from core.timing import FRAMES
from effects.gratin_crust import crust
from effects.liquids import liquid
from operations.beat_eggs import BEATEN
from operations.crostini import frame_camera
from operations.grate_mozzarella import grated
from operations.pour import flow
from operations.savoy_mixture import filling
from operations.slide import slide
from operations.tip_fillings import liquid_angles, pivot


def _surface():
    graph = bpy.context.evaluated_depsgraph_get()
    scene = bpy.context.scene

    def level(x, y):
        _, p, *_ = scene.ray_cast(graph, (x, y, 5), (0, 0, -1))
        return p.z

    return level


def _cheese_sites():
    level = _surface()
    rng = Random(9348)
    locations = []
    for i in range(168):
        layer, index = divmod(i, 28)
        lane, column = divmod(index, 4)
        row = 6*column+layer
        x = -8.95+.78*row+rng.uniform(-.26, .26)
        y = (lane-3)*2.12+rng.uniform(-.65, .65)
        yaw = rng.uniform(-pi/2, pi/2)
        # A long shaving can bridge two crests even if its centre is in a gap.
        z = max(level(x+d*cos(yaw), y+d*sin(yaw)) for d in (-.58, 0, .58))-.086
        locations.append((row, (x, y, z), yaw))
    return locations


def scatter(view):
    dish = filling()
    sites = _cheese_sites()
    board = transfer_board()
    poses = {}
    for f in FRAMES:
        reach, leave = ease(f, 1, 21), ease(f, 84, 105)
        tilt = .48*reach+.26*ease(f, 21, 80)-.74*leave
        x = -5.13+17.9*max(0, min(1, (f-21)/58))
        lip = Vector((x+10*(1-reach)+24*leave, 0, 9.17+1.6*leave))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    for pair, (row, loc, turn) in zip(grated(dish, yellow=True), sites, strict=True):
        x, y, z = pair.location
        slide(pair, poses, 21+round(row*58/23), x+7.35, y, z, pair.rotation_euler.z,
              loc, turn, clearance=1.35)
    cam = camera((5, 0, 7), 48)
    for f in FRAMES:
        done = ease(f, 84, 105)
        frame_camera(cam, f, (6-6*done, 0, 7.79-4.9*done), 49-11*done,
                     (44 if view == 'main' else 58)+9*done, 6)


def _topped(*, oven=False, uncovered=False):
    dish = filling()
    sites = _cheese_sites()
    if oven:
        warm = crust(True) if uncovered else tint('#ffce56', [(51, '#ffce56'), (88, '#ffe8ad')])
    for pair, (_, (x, y, z), yaw) in zip(grated(dish, yellow=True), sites, strict=True):
        pair.location = x, y, z
        pair.rotation_euler.z = yaw
        if oven:
            for strand in pair.children:
                strand.active_material = warm
            # The curls relax across the neighbouring leaves as the cheese melts.
            for f, melt in ((1, 1),) if uncovered else ((51, 0), (89, 1)):
                scale_at(pair, f, (1+.1*melt, 1+.97*melt, 1-.39*melt))
                key(pair, f, (x, y, z-.08*melt))
    return dish


def _lip(f):
    t = ease(f, 14, 86)
    return -5.24+16.68*t, 5.61*sin(5*pi*t), 12.62


def _eggs(dish, *, pouring=False, uncovered=False):
    level = _surface()
    heights = {}
    for f in range(19, 92):
        x, y, _ = _lip(f-5)
        heights[f] = level(x-3.1, y)
    pool = sauce(dish)
    pool.name = 'Egg binder'
    golden = finish('Egg glaze', BEATEN, .21) if pouring else (
        crust(True) if uncovered else tint(BEATEN, [(50, BEATEN), (95, '#ffe8ad')]))
    pool.active_material = golden
    pool.scale.z = 1.19
    if pouring:
        for f in FRAMES:
            scale_at(pool, f, (1, 1, 1.19*ease(f, 19, 91)))
    # The upper film follows actual ridges. Bulk liquid fills the interstices below it.
    for f in range(21, 90):
        x, y, _ = _lip(f-5)
        drop = liquid(ball('Egg glaze', (x-3.1, y, heights[f]-.064), (.73, .86, .14), golden, dish))
        if pouring:
            scale_at(drop, f-1, (0, 0, 0))
            scale_at(drop, f+3, (1, 1, 1))
    if pouring:
        bowl = dipping_dish()

        def lip(f):
            x, y, z = _lip(f)
            return x+9.4*(1-ease(f, 2, 14))+17*ease(f, 90, 105), y, z

        angles = liquid_angles(bowl, INTERIOR, 'Beaten eggs', BEATEN, 150, lip, 14, 86)
        pivot(bowl, *INTERIOR[-1], lip,
              lambda f: angles.get(f, angles[14]*ease(f, 2, 14) if f < 14 else pi/2*(1-ease(f, 89, 105))))
        flow('Egg stream', BEATEN, lip, -3.1, lambda f: heights[max(f, 19)], .66,
             angles, 5, ripples=False, highlight='#ffec89')


def pour_eggs(view):
    _eggs(_topped(), pouring=True)
    cam = camera((4, 0, 8), 52)
    for f in FRAMES:
        done = ease(f, 88, 105)
        frame_camera(cam, f, (5-5*done, 0, 9.1-5.8*done), 57-18*done,
                     (44 if view == 'main' else 56)+9*done, 5)


def topped_gratin(*, uncovered):
    dish = _topped(oven=True, uncovered=uncovered)
    _eggs(dish, uncovered=uncovered)
    return dish
