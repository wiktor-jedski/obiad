"""Check same-assembly control spacing and ladle immersion outside rigid-body tests."""

import numpy as np

from assets.utensils import sauce_ladle
from assets.utensils.ladle import INTERIOR, LIP_RADIUS
from core.geometry import Surface
from core.materials import linear
from core.palette import STEEL
from effects.liquids import CUTTER_HALF_HEIGHT
from operations import serve_rice
from operations.serve import PICKUP, SUBMERGED
from validation.collision import TOL


def control_clearance(scene, surfaces, flag):
    """Measure the dial margins and the gap to the element at phone width."""
    def surface(name):
        return surfaces[scene.objects[name]]

    base, dial = surface('Control base'), surface('Dial surround')
    left = dial.lo[0]-base.lo[0]
    right = base.hi[0]-dial.hi[0]
    if min(left, right) <= 0 or abs(left-right) > TOL:
        flag(1, 'Control base', 'Dial surround', 'unequal or negative margins')
    cam = scene.camera
    axis = np.asarray(cam.matrix_world)[:3, 0]
    gap = (base.points @ axis).min() - (surface('Heating element').points @ axis).max()
    if gap <= 0 or base.lo[0] <= surface('Cast iron').hi[0]:
        flag(1, 'Control base', 'Heating element', 'no separation')
    return {'left_cm': round(float(left), 3), 'right_cm': round(float(right), 3),
            'gap_at_204px': round(float(gap)*204/cam.data.ortho_scale, 2)}


def ladle_fill(scene, frame, graph, flag):
    objects = scene.objects
    cup = objects['Ladle cup'].evaluated_get(graph)
    color = cup.active_material.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
    if not np.allclose(color[:], linear(STEEL), atol=1e-5):
        flag(frame, 'Ladle cup', 'steel', 'material changed')
    pressing = 'Pressing ladle' in objects
    if not pressing and frame > PICKUP+1:
        return
    x, y, rim = cup.matrix_world.translation
    stock = objects['Seafood stock' if pressing else 'Creamed soup']
    surface = stock.matrix_world.translation.z + stock.scale.z/2
    floor = rim+INTERIOR[0][1]
    if floor+TOL < surface < rim+LIP_RADIUS:
        # Test the actual stock mesh, not just the separately animated serving.
        top = rim+LIP_RADIUS
        mesh = Surface.evaluated(stock, graph)
        if mesh.tree.ray_cast((x, y, top), (0, 0, -1), top-floor-TOL)[0] is not None:
            flag(frame, 'Ladle cup', stock.name, 'liquid entered before immersion')
    if pressing:
        if rim-LIP_RADIUS < surface:
            flag(frame, 'Ladle lip', stock.name, 'submerged while pressing')
        return
    fill = objects['Ladle soup free surface'].location.z + CUTTER_HALF_HEIGHT
    if frame <= SUBMERGED and fill > floor+TOL:
        flag(frame, 'Ladle cup', 'Ladle soup', 'filled before immersion')
    if SUBMERGED <= frame <= PICKUP and rim+LIP_RADIUS > surface+TOL:
        flag(frame, 'Ladle lip', 'Creamed soup', 'rim above liquid during pickup')
    if frame >= PICKUP and not rim-.35 <= fill <= rim+TOL:
        flag(frame, 'Ladle cup', 'Ladle soup', 'incorrect fill on lift')


def risotto_pickup(scene, frame, graph, flag):
    """Check both the packed layer and the loose grains, including during descent."""
    if frame > serve_rice.LIFTED:
        return
    objects = scene.objects
    cup = objects['Sauce cup']
    x, y, rim = cup.matrix_world.translation
    core = objects['Packed grain']
    level = core.matrix_world.translation.z+core.scale.z/2
    top = Surface.evaluated(objects['Sauce lip'], graph).hi[2]
    floor = rim+sauce_ladle.INTERIOR[0][1]
    fill = objects['Carried risotto free surface'].location.z+CUTTER_HALF_HEIGHT
    if frame <= serve_rice.SUBMERGED and fill > floor+TOL:
        flag(frame, cup.name, 'Carried risotto', 'filled before immersion')
    if frame <= serve_rice.PICKUP and top >= level and not objects['Scoop surface'].children[0].hide_render:
        flag(frame, cup.name, 'Scoop surface', 'grains arrived before immersion')
    if serve_rice.SUBMERGED <= frame <= serve_rice.PICKUP and top >= level:
        flag(frame, 'Sauce lip', core.name, 'rim above rice during pickup')
    if top > level and floor < level:
        surface = Surface.evaluated(core, graph)
        if surface.tree.ray_cast((x, y, top), (0, 0, -1), top-floor-TOL)[0] is not None:
            flag(frame, cup.name, core.name, 'risotto entered through cup')
    if floor < level+.35:
        grains = objects['Long grains']
        points = Surface.evaluated(grains, graph).points
        r, h = zip(*sauce_ladle.EXTERIOR)
        radius = np.interp(points[:, 2]-rim, h, r, left=0, right=0)
        if np.any(np.hypot(points[:, 0]-x, points[:, 1]-y) < radius-TOL):
            flag(frame, cup.name, grains.name, 'loose rice inside cup')
