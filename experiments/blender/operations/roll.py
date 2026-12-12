"""Press the remaining portion into a sheet and punch wrappers with a tumbler."""

from math import pi

import bpy
import numpy as np

from assets.ingredients.pasta_dough import PHASE, loaf, mass, portion_grid
from assets.ingredients.pierogi import RADIUS, THICKNESS, wrapper
from assets.utensils.pastry import DRUM_RADIUS, inverted_glass, rolling_pin
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import cyl, link
from core.timing import FRAMES
from operations.pastry import flour_board, shape_poses

SPAN = .9999*np.sin(np.linspace(-pi/2, pi/2, 45))[:, None]


def _sheet(span):
    # The perimeter retains a few small ripples. Across the interior both
    # surfaces are truly planar, joined by a short rolled edge.
    reach = np.maximum(0, 1-span**4)**.25
    y = 10.37*reach*np.cos(PHASE)
    x = 13.51*span + .24*span**4*np.sin(y+span)
    y *= 1+.017*np.sin(1.43*x+.8)+.012*np.cos(2.83*x)
    z = THICKNESS*np.clip(.5+2.72*np.sin(PHASE)*reach, 0, 1)
    return np.dstack((x, y, z))


def _passes(f):
    # Alternate forward and return strokes. Each return is set lower.
    sink = ease(f, 4, 17)
    a, b = ease(f, 14, 30), ease(f, 30, 51)
    c, d = ease(f, 51, 72), ease(f, 72, 94)
    back = ease(f, 95, 105)
    y = 1.08-6.85*a+13.62*b-16.47*c+18.22*d+1.12*back
    gap = 7.31-5.58*sink-.72*a-.54*b-.28*c-.01*d+2.67*back
    return y, gap


def roll_dough(view):
    flour_board()
    pin = rolling_pin()
    portion = portion_grid(3, len(SPAN))
    pad = loaf(SPAN, radii=(6.71, 6.32), height=2.19)
    sheet = _sheet(SPAN)

    def rolled(frame):
        sink = ease(frame, 6, 18)
        stretch = (.36*ease(frame, 15, 30)+.34*ease(frame, 30, 51)
                   +.24*ease(frame, 51, 72)+.06*ease(frame, 72, 94))
        y, gap = _passes(frame)
        points = (portion*(1-sink)+pad*sink)*(1-stretch)+sheet*stretch
        # An advancing bank of dough gives way exactly under the barrel. The
        # portion retains a little spring until the return pass irons it flat.
        _, depth, z = points.transpose(2, 0, 1)
        z *= 1-.51*stretch*(1-stretch)
        z[:] = np.minimum(z, gap+.16*np.maximum(0, abs(depth-y)-.63)**2)
        return points

    dough = mass('Rolled dough', portion)
    for cap in dough.data.polygons[:2]:
        cap.use_smooth = False
    shape_poses(dough, range(1, 96), rolled, 'Roll thin')
    for f in FRAMES:
        y, gap = _passes(f)
        key(pin, f, (0, y, DRUM_RADIUS+gap), (-y/DRUM_RADIUS, 0, 0))
    camera((0, 0, 3.19), 45 if view == 'main' else 49, 42 if view == 'main' else 59, 5)


# Work the far row first so the tumbler never obscures the previous cut.
CENTRES = ((-8.14, 4.05), (0, 4.05), (8.14, 4.05), (8.14, -4.05), (0, -4.05), (-8.14, -4.05))
HITS = tuple(9+14*i for i in range(len(CENTRES)))


def _punch(sheet, centre, frame):
    # Keep one editable mesh per irreversible cut. The cutter is slightly
    # wider than the disc, allowing for the annulus displaced by the glass.
    x, y = centre
    cutter = cyl('Rim sweep', (x, y, 0), RADIUS+.175, .84, sheet.active_material, n=96)
    cut = sheet.modifiers.new('Punch', 'BOOLEAN')
    cut.solver = 'MANIFOLD'
    cut.operation = 'DIFFERENCE'
    cut.object = cutter
    graph = bpy.context.evaluated_depsgraph_get()
    result = bpy.data.meshes.new_from_object(sheet.evaluated_get(graph))
    sheet.modifiers.remove(cut)
    cutter_mesh = cutter.data
    bpy.data.objects.remove(cutter, do_unlink=True)
    bpy.data.meshes.remove(cutter_mesh)
    rest = link('Cut pastry', result, (0, 0, 0))
    disc = wrapper('Cut round', (x, y, 0))
    hidden_at(sheet, frame-1, False)
    hidden_at(sheet, frame, True)
    for piece in (rest, disc):
        hidden_at(piece, frame-1, True)
        hidden_at(piece, frame, False)
    return rest


def _scraps(mesh):
    original = np.empty((len(mesh.data.vertices), 3), dtype='f')
    mesh.data.vertices.foreach_get('co', original.ravel())

    def curl(f):
        # Wind up only the perforated web. Shortening the radius by a little
        # more than one gauge a turn keeps the layers clear of each other.
        front = -10.85+20.75*ease(f, 84, 105)
        x, y, z = original.T
        s = np.maximum(0, front-y)
        a = s/2.29
        rho = 2.29-z-.062*a
        return np.column_stack((x, y+s-rho*np.sin(a), 2.29-rho*np.cos(a)))

    shape_poses(mesh, range(84, 106), curl, 'Lift trimmings')


def cut_rounds(view):
    flour_board()
    sheet = mass('Thin pastry', _sheet(SPAN))
    glass = inverted_glass(RADIUS+.075)
    for hit, centre in zip(HITS, CENTRES):
        sheet = _punch(sheet, centre, hit)
    _scraps(sheet)
    for f in FRAMES:
        x, y = CENTRES[0]
        height = 3.2-3.02*ease(f, 1, HITS[0])
        turn = 0
        for i, hit in enumerate(HITS):
            if i:
                move = ease(f, hit-10, hit-3)
                x += (CENTRES[i][0]-CENTRES[i-1][0])*move
                y += (CENTRES[i][1]-CENTRES[i-1][1])*move
            if f >= hit:
                height = THICKNESS*(1-ease(f, hit, hit+1)) + .005
                height += 2.87*(ease(f, hit+3, hit+7)-ease(f, hit+9, hit+14))
                height += THICKNESS*ease(f, hit+9, hit+14)
            turn += .38*ease(f, hit, hit+3)-.38*ease(f, hit+4, hit+9)
        clear = ease(f, HITS[-1]+4, HITS[-1]+14)
        x -= 6.47*clear
        y += 4.05*clear
        height += 4.71*clear - 4.85*ease(f, 99, 105)
        key(glass, f, (x, y, height), (0, 0, turn))
    camera((0, 0, 2.8), 42.8 if view == 'main' else 44, 49 if view == 'main' else 61, 4)
