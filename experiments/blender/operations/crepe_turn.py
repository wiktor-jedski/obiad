"""Set, loosen and turn a thin sheet on a long offset spatula."""

from math import atan, cos, pi, sin, tan

import numpy as np

from assets.ingredients.crepe import PLAIN, SPINACH, THICKNESS, crepe
from assets.utensils.crepe_turner import DEPTH, crepe_turner
from core.camera import camera
from core.materials import linear
from core.motion import ease, key
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.crepe_heat import BASE, oil_film, warm_pan
from operations.crostini import frame_camera
from operations.pastry import shape_poses

INSERTION = 16.41


def _sear(mat, color, keys):
    """Animate water loss separately from the contact browning on each face."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes['Principled BSDF']
    base = shader.inputs['Base Color']
    mix = nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value = linear(color)
    links.new(base.links[0].from_socket, mix.inputs[2])
    links.new(mix.outputs[0], base)
    for f, u in keys:
        for socket, val in ((mix.inputs[0], u), (shader.inputs['Roughness'], .21+.31*u)):
            socket.default_value = val
            socket.keyframe_insert('default_value', frame=f)


def _in_pan(diameter, spinach, setting, turning):
    pan = warm_pan(diameter)
    radius = diameter/2-2
    oil_film(pan, radius+.23)
    sheet = crepe(radius=radius, spinach=spinach)
    # The long-cooked side is facing the pan at first, not the viewer.
    mats = sheet.data.materials
    mats[0], mats[1] = mats[1], mats[0]
    color = SPINACH if spinach else PLAIN
    top = []
    if setting:
        finish = 32 if turning else 69
        _sear(mats[1], color, [(4, 0), (finish, 1)])
        top = [(1, 0), (finish, .48)]
        sizzle(pan, 3, finish, BASE+THICKNESS-.028)
    if turning:
        top += [(80 if setting else 68, .48), (103, 1)]
    _sear(mats[0], color, top)
    pan_steam(pan, warming=False)
    return sheet, radius


def _slide(radius, depth):
    # Keep the long blade above the low wall until the raised heel clears it.
    tip = radius+.32-depth
    pitch = atan(1.48/(radius+1.43-tip))*(1-ease(depth, 15.26, INSERTION))
    return tip, pitch


def _ride(coords, tip, angle):
    # Keep lifted lengths measured along the blade, including the raised
    # corner during inspection, rather than stretching them in projection.
    x = coords[:, 0]
    x -= np.maximum(0, x-tip)*(1-cos(angle))
    lifted = (x-tip)*tan(angle)+(DEPTH+THICKNESS+.022)/cos(angle)-THICKNESS
    coords[:, 2] += np.maximum(0, lifted)


def _half_frames(first, last):
    return [k/2 for k in range(first*2, last*2+1)]


def _approach(turner, f, tip, pitch, reach, start, end):
    # Lower the tip after crossing the rolled rim, lift before withdrawing.
    high = 1-ease(f, start-2, start)+ease(f, end, end+2)
    key(turner, f, (tip+33*(1-reach), 0, BASE+3.4*high), (0, -pitch, 0))


def _inspect(view, sheet, radius, xyz):
    tool = crepe_turner()
    sheet.location.z = BASE
    cam = camera((0, 0, 0), 52)

    def position(f):
        reach = ease(f, 66, 75)-ease(f, 96, 105)
        depth = 5.26*(ease(f, 75, 84)-ease(f, 91, 96))
        tip, angle = _slide(radius, depth)
        angle += .48*(ease(f, 83, 87)-ease(f, 88, 92))
        return tip, angle, reach

    def pose(f):
        tip, angle, _ = position(f)
        coords = xyz.copy()
        _ride(coords, tip, angle)
        return coords

    shape_poses(sheet, _half_frames(75, 96), pose, 'Release')
    for f in _half_frames(1, FRAMES[-1]):
        tip, pitch, reach = position(f)
        _approach(tool, f, tip, pitch, reach, 75, 96)
        zoom = ease(f, 55, 74)-ease(f, 96, 105)
        frame_camera(cam, f, (3+7*zoom, 2, 3+7*zoom), 46+22*zoom,
                     (45 if view == 'main' else 54)-14*zoom, 12*zoom)


def _turn(view, sheet, radius, xyz, start):
    tool = crepe_turner()
    cam = camera((0, 0, 0), 60)
    # The back edge travels across the pan as the nearer half is lifted over
    # it. The blade stays under the centre until that edge bears the weight.
    end = start+54
    back = xyz[:, 1].max()
    forward = np.maximum(0, -xyz[:, 1]-2.38)/(radius-2.38)
    turn = start+19

    def pose(f):
        coords = xyz.copy()
        if f < turn:
            tip, pitch = _slide(radius, INSERTION*ease(f, start, turn))
            _ride(coords, tip, pitch)
        else:
            # Hang the overhanging half over the broad blade. Draw it in as
            # it bends so its arclength is retained during the lift.
            sag = sin(pi*ease(f, turn, end))
            coords[:, 2] -= 3.65*sag*forward**2
            coords[:, 1] += .93*sag*sag*forward**3
        return coords

    shape_poses(sheet, _half_frames(start, turn)+list(range(turn+1, end+1)), pose, 'Roll')
    for f in _half_frames(1, turn)+list(FRAMES[turn:]):
        enter = ease(f, start-7, start)
        leave = ease(f, end-10, end+3)
        a = pi*ease(f, turn, end)
        slip = INSERTION*ease(f, start, turn)
        tip, pitch = _slide(radius, slip)
        # The thickness moves from above to below the neutral turning plane.
        z = BASE+back*sin(a)+max(0, -THICKNESS*cos(a))
        z += (DEPTH+.022)*(ease(f, turn-1, turn)-ease(f, turn, turn+7))
        key(sheet, f, (0, 0, z), (-a, 0, 0))
        if f < turn:
            _approach(tool, f, tip, pitch, enter, start, end)
        else:
            withdraw = ease(f, end-13, end-5)
            key(tool, f, (tip+52*leave, -(.012+DEPTH)*sin(a),
                          z-(.012+DEPTH)*cos(a)+7.3*withdraw), (-a, 0, 0))
        tight = ease(f, start+2, turn)-ease(f, end-14, end-4)
        close = 1-ease(f, start-10, start-3)+ease(f, end+1, end+9)
        frame_camera(cam, f, (11-6*tight-8*close, 2, 10-7*close),
                     66-15*tight-20*close, (33 if view == 'main' else 46)+11*close)


def cook(view, *, diameter, spinach=False, setting=False, turning=False):
    sheet, radius = _in_pan(diameter, spinach, setting, turning)
    xyz = np.empty((len(sheet.data.vertices), 3), dtype=np.float32)
    sheet.data.vertices.foreach_get('co', xyz.ravel())
    if turning:
        _turn(view, sheet, radius, xyz, 29 if setting else 9)
    else:
        _inspect(view, sheet, radius, xyz)
