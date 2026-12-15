"""Sweep solids onto the perforated spoon and leave the pan liquid behind."""

from math import cos, pi, sin

from mathutils import Vector

from assets.cookware import batter_bowl, plate
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.cookware.trivet import trivet
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import cyl
from core.timing import FRAMES
from effects.frying import pan_steam
from effects.liquids import liquid
from operations.gyros_skillet import STOCK, load, place, position, stock
from operations.pan_pour import from_pan
from operations.tong_carry import carry

PLATE_X = 34.8


def transfer(spoon, start, duration, batch, pickup, destination):
    """Lift at the leading edge, carry over both rims, then slide down the angled spoon."""
    sx, sy = pickup
    dx, dy = destination
    # Start behind the back row and sweep the entire batch before lifting.
    # Keep the spoon's nose on the pan until it has passed the front row.
    rear = max(piece.location.y for piece, *_ in batch)
    front = min(piece.location.y for piece, *_ in batch)
    sy = front+1.6
    travel = min(9.25-.35*max(0, abs(sx)-5), rear+2.7)-sy
    for k in range(2*duration+1):
        u = k/(2*duration)
        frame = start+u*duration
        sweep = ease(u, .09, .31)
        approach = 1-ease(u, 0, .1)
        x, z = carry(u-.31, .36, (sx, FLOOR+.36), (dx, 6.7), 10.1)
        z += 8*approach+6*ease(u, .86, 1)
        tilt = .85*(ease(u, .62, .77)-ease(u, .86, 1))
        y = sy+travel*(1-sweep)+(dy+2.7-sy)*ease(u, .37, .62)+4*ease(u, .76, .94)
        key(spoon, frame, (x, y, z), (tilt, 0, 0))
    for piece, target, yaw, shelf in batch:
        origin = piece.location.copy()
        angle = piece.rotation_euler.z
        ox, oy = origin.x-sx, origin.y-sy
        px = max(-2.39, min(2.39, ox*.61))
        py = -1.53+3.06*(origin.y-front)/(rear-front)
        release = .77+.024*py
        contact = .09
        for k in range(31):
            u = contact+(release-contact)*k/30
            remaining = travel*(1-ease(u, .09, .31))
            gather = ease(oy-remaining, -2.57, py)
            x, z = carry(u-.31, .36, (sx, FLOOR+.36), (dx, 6.7), 10.1)
            y = sy+remaining+(dy+2.7-sy)*ease(u, .37, .62)+4*ease(u, .76, .94)
            tilt = .85*ease(u, .62, .77)
            local_y = py-3.1*ease(u, .66, release)
            local_z = shelf
            pos = Vector((x+px, y+local_y*cos(tilt)-local_z*sin(tilt),
                          z+local_y*sin(tilt)+local_z*cos(tilt)))
            departing = origin.lerp(pos, gather)
            key(piece, start+duration*u, departing, (tilt, 0, angle))
        for k in range(1, 9):
            fall = k/8
            pos = departing.lerp(Vector(target), fall)
            pos.z = departing.z+(target[2]-departing.z)*fall*fall
            key(piece, start+duration*(release+.18*fall), pos, (tilt*(1-fall), 0, angle+(yaw-angle)*fall))


def reserve(view, *, veg=False):
    pan = skillet()
    trivet()
    hot_oil(pan)
    if veg:
        stock(pan)
    pan_steam(pan, warming=False)
    plate.plate(PLATE_X)
    pieces = load(pan, veg, done=True)
    place(pieces, veg)
    spoon = skimmer()
    batches = 3 if veg else 4
    for b in range(batches):
        x, y = ((b-1)*7.12, -1.05) if veg else ((b%2-.5)*9.77, (b//2-.5)*10.15)
        dest = (PLATE_X+.77*x, .76*y)
        batch = []
        for i in range(b, len(pieces), batches):
            pos, angle = position(i, veg, plated=True)
            shelf = 0 if i < (6 if veg else 16) else (.27*(i%3) if veg else 1.18)
            batch.append((pieces[i], (PLATE_X+pos[0], pos[1], pos[2]), angle, shelf))
        length = 25 if veg else 19
        transfer(spoon, 1+b*(length+6), length, batch, (x, y), dest)
    key(spoon, 105, (PLATE_X, 13, 14), (0, 0, 0))
    camera((17, 3.8, 4), 85, 44 if view == 'main' else 60, 3)


def pour_off(view):
    bowl = batter_bowl.batter_bowl()
    depth = 125/(pi*7.31**2)

    def level(f):
        return batter_bowl.FLOOR+depth*ease(f, 35, 83)

    from_pan(skillet(), 'Remaining broth', STOCK, 125, lambda f: (0, 0), level, 30, 78, width=.63)
    pool = liquid(cyl('Reserved stock', (0, 0, 0), 7.32, 1, STOCK, .05, bowl, n=96))
    for f in FRAMES:
        h = level(f)-batter_bowl.FLOOR
        scale_at(pool, f, (1, 1, h))
        key(pool, f, (0, 0, batter_bowl.FLOOR+h/2))
    camera((-31, 0, 15), 95, 29 if view == 'main' else 47, 5)
