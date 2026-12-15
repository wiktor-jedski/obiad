"""Steam mussels in a covered paellera, then salt and turn langoustines."""

from math import cos, pi, sin

from assets.cookware.glass_lid import wide_lid
from assets.cookware.paellera import FLOOR, LID_SEAT, OIL, RIM_RADIUS
from assets.cookware.platter import platter
from assets.ingredients.crustaceans import CORAL, langoustine
from assets.ingredients.mussel import HEIGHT, OPEN, mussel
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.heat_paellera import on_heat
from operations.seasoning import shake
from operations.tong_carry import carry, turn

PLATE = 45
SHELLS = [(7.21*(i%3-1), 4.65*(i//3-1.5)) for i in range(12)]
LOBSTERS = [(-8.88 if i%2 == 0 else 8.88, 4.68*(i//2-1.5)) for i in range(8)]


def _station(view, name):
    pan = on_heat()
    plate = platter(name, (PLATE, 0, 0))
    key(plate, 57, (64, 0, 0))
    key(plate, 79, (PLATE, 0, 0))
    pan_steam(pan, warming=False)
    sizzle(pan, 9, 97, OIL+.09)
    cam = camera((0, 0, 5.41), 66 if view == 'main' else 75, 43 if view == 'main' else 59, 0)
    for f, x, width in ((1, 0, cam.data.ortho_scale), (61, 0, cam.data.ortho_scale), (81, 16, 95)):
        key(cam, f, (x, cam.location.y, cam.location.z))
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale', frame=f)
    return pan


def open_mussels(view):
    _station(view, 'Clean shell plate')
    lid = wide_lid(RIM_RADIUS)
    for f in FRAMES:
        high = 1-ease(f, 23, 33)+ease(f, 55, 61)
        leave = 1-ease(f, 5, 23)+ease(f, 61, 78)
        key(lid, f, (-63*leave, 0, LID_SEAT+3.75*high))
    for i, (x, y) in enumerate(SHELLS):
        rejected = i == 6
        shell, hinge = mussel(cooked=not rejected)
        seat = FLOOR+HEIGHT
        start = 1+2*(i//3)+i%3
        key(shell, start, (x, y, 14.6+1.66*(i%3)))
        key(shell, start+9, (x, y, seat))
        if rejected:
            key(shell, 90, (x, y, seat))
            key(shell, 96, (x, y, 10.77))
            key(shell, 105, (-36, y, 10.77))
            continue
        key(hinge, 36+i, rot=(0, 0, 0))
        key(hinge, 47+i, rot=(-OPEN, 0, 0))
        start = 68+5*(2-i%3)+i//3
        for t in range(24):
            dx, z = carry(t, 23, (x, seat), (x+PLATE, seat), 8.39)
            key(shell, start+t, (dx, y, z))


def sear_lobsters(view):
    pan = _station(view, 'Langoustine plate')
    shake(pan, [], pepper=False, first=16, duration=11, level=2.61)
    for part in pan.children:
        if part.name == 'Salt shaker':
            key(part, 46, (18.3, 5.7, 18.18))
            key(part, 56, (74, 24.7, 19.91))
        elif part.name.startswith('Salt crystal'):
            hidden_at(part, 45, True)
    shell = tint(CORAL, [(28, '#d9947f'), (51, '#ec5328'), (76, CORAL)])
    for i, (x, y) in enumerate(LOBSTERS):
        lobster = langoustine(shell)
        start = 41+i
        key(lobster, 1, (x, y, FLOOR))
        for dt in range(24):
            z, roll, _ = turn(dt, 23, FLOOR+1.03, lift=3.37)
            a = pi*roll
            key(lobster, start+dt, (x, y+1.03*sin(a), z-1.03*cos(a)), (a, 0, 0))
        start = 69+9*(1-i%2)+i//2
        for t in range(24):
            dx, z = carry(t, 23, (x, FLOOR+2.06), (PLATE, FLOOR+2.06), 11.31)
            dy = y+((i-3.5)*3.95-y)*ease(t, 5, 18)
            key(lobster, start+t, (dx, dy, z))
