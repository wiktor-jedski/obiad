"""Check same-assembly control spacing and ladle immersion outside rigid-body tests."""

import numpy as np

from assets.utensils.ladle import INTERIOR, LIP_RADIUS
from core.materials import linear
from core.palette import STEEL
from effects.liquids import CUTTER_HALF_HEIGHT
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
    if frame > PICKUP+1:
        return
    rim = cup.matrix_world.translation.z
    stock = objects['Creamed soup']
    surface = stock.matrix_world.translation.z + stock.scale.z/2
    fill = objects['Ladle soup free surface'].location.z + CUTTER_HALF_HEIGHT
    if frame <= SUBMERGED and fill > rim+INTERIOR[0][1]+TOL:
        flag(frame, 'Ladle cup', 'Ladle soup', 'filled before immersion')
    if SUBMERGED <= frame <= PICKUP and rim+LIP_RADIUS > surface+TOL:
        flag(frame, 'Ladle lip', 'Creamed soup', 'rim above liquid during pickup')
    if frame >= PICKUP and not rim-.35 <= fill <= rim+TOL:
        flag(frame, 'Ladle cup', 'Ladle soup', 'incorrect fill on lift')
