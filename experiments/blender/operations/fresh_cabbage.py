"""Draw across a flat-sided cabbage heart, then slide the cut ribbons into a bowl."""

from math import cos, sin

from mathutils import Vector

from assets.cookware.board import board
from assets.cookware.salad_bowl import bowl
from assets.ingredients.fresh_cabbage import PITCH, heart, shredded
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from operations.cut import draw


def shred(view, *, savoy=False):
    base = board()
    tool = knife()
    cuts = [(6+4*i, (i-5)*PITCH, 4) for i in range(11)]
    draw(tool, cuts, 6.2)
    key(tool, 50, (-2, 5, 6.4))
    key(tool, 59, (36, 7, 8))
    for part in tool.children:
        hidden_at(part, 58, False)
        hidden_at(part, 59, True)
    for i in range(12):
        section = heart(i, savoy=savoy)
        hit = cuts[min(i, 10)][0]
        hidden_at(section, hit, False)
        hidden_at(section, hit+1, True)

    shell = bowl()
    shell.parent.location = (0, -29, -2.16)
    for obj in shell.parent.children:
        hidden_at(obj, 58, True)
        hidden_at(obj, 59, False)
    poses = {}
    for f in range(56, 106):
        lift = ease(f, 56, 64)
        slide = ease(f, 62, 72)-ease(f, 93, 105)
        angle = .76*ease(f, 63, 76)-.56*ease(f, 93, 105)
        lip = Vector((0, -13-11.4*slide, 10.1*lift))
        poses[f] = lip, angle
        key(base, f, lip+Vector((0, 13*cos(angle), 13*sin(angle))), (angle, 0, 0))
    for j, piece in enumerate(shredded(None, savoy=savoy)):
        i = j//2
        hit = cuts[min(i, 10)][0]
        side = 2*(j%2)-1
        end = piece.location + shell.parent.location
        yaw = piece.rotation_euler.z
        hidden_at(piece, hit, True)
        hidden_at(piece, hit+1, False)
        lane = (i-5.5)*PITCH
        key(piece, hit+1, (side*2.85, lane-.36, 0), (0, 0, 0))
        x = side*(4.4+.98*sin(1.7*i))
        y = lane-4+.34*i
        key(piece, hit+5, (x, y, 0), (0, 0, .13*sin(j)))
        release = 73+round(1.74*i)
        for f in range(56, release+1):
            lip, angle = poses[f]
            travel = ease(f, 67, release)
            offset = (y+13)*(1-travel)-1.2*travel
            start = lip+Vector((x, offset*cos(angle), offset*sin(angle)))
            key(piece, f, start, (angle, 0, .13*sin(j)))
        for dt in range(1, 10):
            t = dt/9
            pos = start.lerp(end, t)
            pos.z = start.z+(end.z-start.z)*(.39*t+.61*t*t)
            key(piece, release+dt, pos, (angle*(1-t), 0, yaw*t))
    cam = camera((0, 0, 2.8), 44, 37 if view == 'main' else 54, 6)
    initial = cam.location.copy()
    for frame, y, z, width in ((52, 0, 0, 44), (68, -14, 3, 69), (89, -17, 4, 66), (105, -29, -1, 38)):
        key(cam, frame, initial+Vector((0, y, z)))
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale', frame=frame)
