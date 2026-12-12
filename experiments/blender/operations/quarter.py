"""Draw a chef's knife down the axis, turn both halves and divide them again."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.cabbage import fresh_quarter
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES

HEEL = -14.55
LANE = 5.25


def _draw_lengthwise(tool, start, end, lane):
    # The belly near the point stays low. The bolster and grip clear the head
    # even when the knife is cutting at the far end of this long vegetable.
    pitch = .63
    edge = next(o for o in tool.children if o.name == 'Edge')
    toe = min((v.co for v in edge.data.vertices),
              key=lambda v: v.x*sin(pitch)+v.z*cos(pitch))
    dx = toe.x*cos(pitch)-toe.z*sin(pitch)
    dz = toe.x*sin(pitch)+toe.z*cos(pitch)
    for frame in range(start-5, end+6):
        u = ease(frame, start-2, end+2)
        high = 1-ease(frame, start-5, start)+ease(frame, end, end+5)
        key(tool, frame, (HEEL-5.73+37.04*u-dx, lane, .017-dz+5.88*high), (0, -pitch, 0))


def quarter_head(view):
    board()
    tool = knife()
    _draw_lengthwise(tool, 7, 27, 0)
    _draw_lengthwise(tool, 47, 64, -LANE)
    _draw_lengthwise(tool, 79, 96, LANE)
    key(tool, 105, (42, LANE, 12.21))
    for side, second in ((-1, 64), (1, 96)):
        for outer in (-1, 1):
            root, leaves = fresh_quarter()
            for f in FRAMES:
                roll = ease(f, 28, 41)
                split = ease(f, second, second+8)
                tilt = pi/2*(1-roll)
                angle = side*(tilt + outer*pi/4)
                # Both wedges pivot on the same margin until the second cut.
                contact = side*(tilt - pi/4)
                z = -min((xyz[:, 1]*sin(contact)+xyz[:, 2]*cos(contact)).min()
                         for _, xyz in leaves)
                lane = LANE*sin(roll*pi/2) + .98*outer*split
                key(root, f, (HEEL+outer*.79*split, side*lane, z), (angle, 0, 0))
    cam = camera((7.1, 0, 7), 68, 34 if view == 'main' else 49, 7)
    key(cam, 96, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=96)
    cam.location.x -= 7.1
    cam.location.z -= 5.47
    key(cam, 105, cam.location)
    cam.data.ortho_scale = 45
    cam.data.keyframe_insert('ortho_scale', frame=105)
