"""Break a slab by hand, crumbling the fractured edges into a bowl."""

from math import sin
from random import Random

import bpy
from mathutils import Vector

from assets.cookware.serving_bowl import INTERIOR, porcelain
from assets.ingredients.feta import feta
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, key
from operations.garnish import drop_piece


def crumble_cheese(view):
    bowl = porcelain(0)
    shell = bpy.context.scene.objects[bowl['wall']]
    rng = Random(1032)
    pieces = []
    # Split at the centre, exposing two fresh edges. Retreat along
    # each edge in turn without rescaling the remaining cheese.
    for i, (curd, center) in enumerate(feta()):
        curd.name = 'Twaróg curd'
        curd['inside'] = shell.name
        side = -1 if i < 16 else 1
        order = 15-i if side < 0 else i-16
        column = order//4
        release = 13+column*21+(0 if side < 0 else 9)+2*(order%4)
        start = Vector((center.x+.17*side, center.y*1.35, 11.6+.24*sin(center.y)))
        curd.location = (center.x*.93, center.y*1.27, 0)
        curd.rotation_euler = tuple(rng.uniform(-.35, .35) for _ in range(3))
        pieces.append((release, curd, center, start))

    graph = bpy.context.evaluated_depsgraph_get()
    pile = [Surface.evaluated(shell, graph)]
    for release, curd, center, start in sorted(pieces):
        curd.location.z = Surface.evaluated(curd, graph).drop(INTERIOR[0][1], pile)
        drop_piece(curd, release, 10, start, (0, 0, 0), delay=4, push=.15)
        for f in range(1, release):
            part = ease(f, 2, 15)
            pos = Vector((center.x+.49*part*(1 if center.x > 0 else -1), center.y*(1+.35*part), 11.6))
            key(curd, f, pos.lerp(start, ease(f, release-10, release)), (0, 0, 0))
    camera((0, 0, 6.35), 25.5, 39 if view == 'main' else 58, 8)
