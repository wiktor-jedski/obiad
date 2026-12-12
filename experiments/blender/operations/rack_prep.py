"""Divide two six-bone racks, then salt, pepper and turn the four portions."""

from math import pi, sin

from mathutils import Euler, Vector

from assets.cookware.board import board
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.ribs import HALF, LABELS, portion
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.knife import knife
from assets.utensils.shaker import shaker
from core.camera import camera
from core.materials import mat
from core.motion import ease, hidden_at, key
from core.timing import FRAMES, LAST
from operations.brown import LANE


def _raw(name, *, seasoned):
    rib, _ = portion(name, sides=(mat('#ed8878'),)*2, seasoned=seasoned)
    return rib


def divide_racks(view):
    board()
    tool = knife()
    # Knuckles point outwards. Both strokes draw away from the adjacent rack;
    # the knife turns in the air between strokes, with the edge facing down.
    for side, hit, pair in ((1, 29, 'AB'), (-1, 78, 'CD')):
        x = side*9.1
        az = 0 if side == 1 else -pi
        for f, offset, z in ((hit-25, -2.6, 6), (hit-17, -2.3, 3.8),
                             (hit, 1.16, .006), (hit+2, 1.46, .09), (hit+11, .26, 6.6)):
            key(tool, f, (x+side*offset, 0, z), (0, 0, az))
        for lane, name in zip((-1, 1), pair):
            rib = _raw(name, seasoned=False)
            rib.rotation_euler = (0, pi, -side*pi/2)
            for f in range(hit, hit+13):
                gap = 1.55*ease(f, hit, hit+11)
                key(rib, f, (x, lane*(5.1+gap), HALF))
    key(tool, LAST, (-9, 3, 7), (0, 0, -pi))
    camera((0, 0, 3.4), 65, 53)


def _flip(rib, name, x, y):
    # Grip each row from the free end of the platter. Roll the jaws and the
    # meat about the same horizontal axis after lifting clear of the rim.
    handle, wrist, jaws = grill_tongs(name)
    sign = 1 if y < 0 else -1
    for f in range(34, 73):
        reach = ease(f, 34, 42)-ease(f, 64, 72)
        pinch = ease(f, 42, 44)-ease(f, 61, 64)
        up = ease(f, 44, 49)-ease(f, 56, 61)
        angle = pi*(1-ease(f, 48, 57))
        z = FLOOR+HALF+6.6*up
        key(rib, f, (x, y, z), (0, angle, 0))
        key(handle, f, (x, y-sign*31*(1-reach), z+3*(1-reach)), (0, 0, 0 if sign==1 else pi))
        key(wrist, f, rot=(0, sign*angle, 0))
        for jaw, side in zip(jaws, (-1, 1)):
            key(jaw, f, rot=(0, 0, -side*.03*(1-pinch)))


def _shake(pepper, passes):
    body, holes = shaker(pepper=pepper)
    side = 1 if pepper else -1
    poses = {}
    for start in passes:
        for f in range(max(1, start-7), min(LAST, start+42)+1):
            t = f-start
            reach = ease(t, -7, 0)-ease(t, 31, 36)
            pulse = sin(t*.98)*reach
            x = LANE*(2*ease(t, 2, 11)-1) + side*(3-1.22*reach) + .38*pulse
            y = -7.35+14.7*ease(t, 12, 19)
            x -= 2*LANE*ease(t, 20, 29)+44*(1-reach)
            pos = Vector((x, y, 11.6+.25*pulse))
            rot = Euler((.16*reach, -side*(2.72*reach+.07*pulse), 0))
            key(body, f, pos, rot)
            poses[f] = pos, rot.to_matrix()
    return poses, holes


def _sprinkle(rib, pos, jars, passes):
    # Use the actual marbled surface's seasoning sites. Fall in local space
    # so the first coating stays attached through the turn and becomes hidden.
    for grain in rib.children:
        if not grain.name.startswith(('Salt', 'Pepper')):
            continue
        dest = grain.location.copy()
        sign = 1 if dest.z > 0 else -1
        poses, holes = jars[grain.name.startswith('Pepper')]
        target = pos + Vector((sign*dest.x, dest.y, sign*dest.z))
        start = passes[sign > 0]
        release = min(range(start, start+32), key=lambda f: (poses[f][0]-target).length_squared)
        origin, rotation = poses[release]
        hole = min(holes, key=lambda p: (rotation @ p).z)
        offset = origin + rotation @ (hole + Vector((0, 0, .45))) - pos
        source = Vector((sign*offset.x, offset.y, sign*offset.z))
        hidden_at(grain, release-1, True)
        hidden_at(grain, release, False)
        for dt in range(6):
            u = dt/5
            p = source.lerp(dest, u)
            p.z = source.z+(dest.z-source.z)*u*(.38+.62*u)
            key(grain, release+dt, p)


def season_racks(view):
    platter('Raw platter', (0, 0, 0))
    passes = (7, 69)
    jars = [_shake(pepper, passes) for pepper in (False, True)]
    for i, name in enumerate(LABELS):
        x, y = (-LANE if i%2==0 else LANE), (-7.35 if i<2 else 7.35)
        rib = _raw(name, seasoned=True)
        _flip(rib, name, x, y)
        _sprinkle(rib, Vector((x, y, FLOOR+HALF)), jars, passes)
    cam = camera((0, 0, 5.3), 57, 42)
    for f in FRAMES:
        cam.data.ortho_scale = 57+25*(ease(f, 32, 42)-ease(f, 64, 74))
        cam.data.keyframe_insert('ortho_scale', frame=f)
