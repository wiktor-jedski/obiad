"""Slice a baguette and brown the two faces on successive oven passes."""

from math import cos, pi, radians, sin

from mathutils import Vector

from assets.appliances.oven import RACK, oven
from assets.cookware.baking_sheet import FLOOR, baking_sheet
from assets.cookware.board import board
from assets.ingredients.baguette import (
    BIAS,
    CENTRE,
    COUNT,
    HALF_INCH,
    PITCH,
    baguette_slice,
    finishes,
)
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES, LAST
from operations.crosscuts import stroke


def cut_loaf(view):
    board()
    tool = knife()
    materials = finishes()
    yaw = radians(-10)
    angle = BIAS-pi/2+yaw
    hits = [11, 20, 27, 33]+[37+round(i*3.23) for i in range(COUNT-5)]
    row = 4.25
    # A hairline kerf leaves the two flat faces free to slide past.
    pitch = PITCH+.009
    key(tool, 1, (-14, 6, 6.4), (0, 0, angle))
    for i, f in enumerate(hits):
        x = (i+1-COUNT/2)*pitch
        period = min(f-hits[i-1] if i else 10, hits[i+1]-f if i+1 < len(hits) else 4)
        stroke(tool, f, (x*cos(yaw), row+x*sin(yaw)), angle, 3.2, 6.4, period)
    key(tool, LAST, (15, 5, 6.45), (0, 0, angle))
    for i in range(COUNT):
        cut = baguette_slice(i, materials)
        strike = hits[min(i, COUNT-2)]
        for f in range(strike, strike+9):
            # Alternate slices slide along the cut plane, not through the
            # preceding piece. Both rows open to reveal the diagonal faces.
            shift = 7.85*ease(f, strike, strike+8) if i%2 == 0 else 0
            x = (i+.5-COUNT/2)*pitch
            pos = (x*cos(yaw)+shift*cos(angle), row+x*sin(yaw)+shift*sin(angle), CENTRE)
            key(cut, f, pos, (pi/2, 0, angle))
    camera((0, 2, 6.2), 52 if view == 'main' else 63, 30 if view == 'main' else 45, -7)


def rack_position(i):
    row, col = divmod(i, 6)
    return (col-2.5)*7.01, (row-1.5)*7.12


def frame_camera(cam, f, target, width, elevation, azimuth=0):
    el, az = radians(elevation), radians(azimuth)
    d = Vector((cos(el)*sin(az), -cos(el)*cos(az), sin(el)))
    key(cam, f, Vector(target)+d*width*3, (-d).to_track_quat('-Z', 'Y').to_euler())
    cam.data.ortho_scale = width
    cam.data.keyframe_insert('ortho_scale', frame=f)


def toast(view):
    _, door = oven()
    tray = baking_sheet()
    materials = finishes(first=((16, 0), (33, .71)), second=((74, 0), (92, .71)))
    for i in range(COUNT):
        cut = baguette_slice(i, materials, tray)
        cut['body'] = cut.name
        x, y = rack_position(i)
        # A wave across the short rows. Lift the rim clear before turning.
        start = 44+i//6+i%6
        for f in range(start, start+14):
            angle = pi*ease(f, start+1, start+12)
            lift = 4.1*sin(pi*(f-start)/13)
            key(cut, f, (x, y, FLOOR+HALF_INCH/2+lift), (angle, 0, 0))
    cam = camera((0, -22, 12), 60)
    for f in FRAMES:
        travel = ease(f, 3, 16)-ease(f, 36, 45)+ease(f, 65, 75)-ease(f, 94, 105)
        closed = ease(f, 16, 23)-ease(f, 29, 36)+ease(f, 75, 82)-ease(f, 87, 94)
        key(door, f, rot=(pi/2*(1-closed), 0, 0))
        key(tray, f, (0, -22+40.5*travel, RACK+1.35*(1-travel)))
        wide = ease(f, 1, 15)-ease(f, 36, 48)+ease(f, 62, 75)-ease(f, 94, 105)
        el = (49 if view == 'main' else 57)*(1-wide)+17*wide
        # Keep the low door handle in frame throughout the camera arc.
        height = 11+3.4*wide-2.7*sin(pi*wide)
        frame_camera(cam, f, (0, -22*(1-wide), height), 59+36*wide, el, 3)
