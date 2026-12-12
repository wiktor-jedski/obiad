"""Season in paired passes, then present the first platter at the front."""

from math import pi, sin, tau

import bpy
from mathutils import Euler, Matrix, Vector

from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.shaker import shaker
from core.camera import camera
from core.geometry import Surface
from core.motion import ease, hidden_at, key
from core.timing import FRAMES
from operations.canape_dressing import dressed
from operations.canapes import PLATES, TOP, cheese_centre
from operations.crostini import frame_camera


def _shake():
    tools = [shaker(pepper=p) for p in (False, True)]
    falls = []
    # The two caps face one another. Each pair of low holes releases above
    # its own half of the slice; only the shakers move between servings.
    for col in range(6):
        for row in range(4):
            i = col+6*(3-row if col%2 else row)
            f = 10+(col*4+row)*3+(2 if col >= 3 else 0)
            x, y = cheese_centre(i)
            pulse = sin(f*tau/8)
            for k, (tool, holes) in enumerate(tools):
                side = 2*k-1
                location = Vector((x+side*2.08, y, 11.6+.25*pulse))
                rotation = Euler((.32, 2.37+.14*pulse, k*pi))
                key(tool, f, location, rotation)
                # Let the grains clear the perforations before the next sweep.
                key(tool, f+1, location+Vector((0, 0, .85)), rotation)
                for hole in holes[2:4]:
                    start = location+rotation.to_matrix() @ (hole+Vector((0, 0, .4)))
                    seat = (start.x, start.y, 0)
                    grain = peppercorn(None, seat) if k else salt_crystal(None, seat, i)
                    falls.append((grain, i, start, f))
                if f == 10:
                    key(tool, 1, (x+side*3.35, y, 14), (0, .21, k*pi))
                if f == 81:
                    key(tool, 86, (x+side*4, y, 14), (.18, 1.31, k*pi))
                    key(tool, 94, (x+side*7, y, 58), (0, .27, k*pi))
    return falls


def _season(garnish, supports):
    falls = _shake()
    graph = bpy.context.evaluated_depsgraph_get()
    for grain, i, start, release in falls:
        z = Surface.evaluated(grain, graph).drop(TOP, supports[i])
        hidden_at(grain, release-1, True)
        hidden_at(grain, release, False)
        for dt in range(6):
            t = dt/5
            key(grain, release+dt, (start.x, start.y, start.z+(z-start.z)*t*(.86+.14*t)))
        garnish[i].append((grain, release+5))


def serve(view):
    plates, garnish, supports = dressed()
    _season(garnish, supports)
    # The sprinkle paths and the raycast dressing were built in world space.
    # Bind them to the same platter as their toast without shifting those keys.
    for i, pieces in enumerate(garnish):
        plate = plates[i%6//3]
        for piece, _ in pieces:
            piece['body'] = piece.name
            piece.parent = plate
            piece.matrix_parent_inverse = Matrix.Translation(-plate.location)
    cam = camera((0, 0, 6), 76)
    for f in FRAMES:
        present = ease(f, 87, 105)
        for j, plate in enumerate(plates):
            key(plate, f, (PLATES[j], (-23 if j else 24)*present, 0))
        across = ease(f, 25, 68)
        target = ((24*across-12)*(1-present)+PLATES[1]*present, -23*present, 7.3-5.7*present)
        elevation = 47 if view == 'high' else 36
        frame_camera(cam, f, target, 65-26*present, elevation-6*present, 7*present)
