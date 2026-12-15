"""Load hollow halves, transfer by their shoulders, bake and plate on tomato sauce."""

from math import atan

from mathutils import Vector

from assets.containers.measuring_jug import DEPTH, INTERIOR, RADIUS, measuring_jug
from assets.cookware.gratin_dish import FLOOR as BASE
from assets.cookware.gratin_dish import gratin_dish
from assets.cookware.parchment import parchment
from assets.cookware.plate import FLOOR, plate
from assets.cookware.skillet import FLOOR as PAN_FLOOR
from assets.cookware.skillet import skillet
from assets.cookware.trivet import trivet
from assets.ingredients.pepper_halves import HEIGHT, half
from assets.ingredients.spinach_stuffing import spoonful
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import cyl
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from effects.steam import steam
from operations.bake_dish import bake, heat_curls
from operations.crostini import frame_camera
from operations.pour import flow, tip
from operations.tomato_puree import PUREE
from operations.tong_carry import carry

PITCH = 4.74
SEAT = BASE+.065
PAN = 19.5
LEFT, RIGHT = -15.75, 15.75


def _dish(x=0):
    dish = gratin_dish()
    parchment(dish, BASE, half_width=9.95, half_depth=7.36)
    dish.location.x = x
    return dish


def _pepper(i, *, filled=True, heating=False, baked=False):
    shell = half('Stuffed pepper')
    shell['body'] = shell.name
    if heating or baked:
        for k, (fresh, roast) in enumerate((('#de3624', '#b92d17'), ('#f35a32', '#e84a24'),
                                             ('#ff9658', '#e77735'))):
            shell.data.materials[k] = mat(roast) if baked else tint(fresh, [(42, fresh), (64, roast)])
    if filled:
        for j in range(2):
            spoonful(shell, 2*i+j)
    if baked:
        steam(shell, .33, .71, HEIGHT+.9, 6, i)
    return shell


def _scoop(index):
    return PAN-1.6+.47*(index%2), (index-1.5)*3.56


def _load(spoon, shell, index):
    portion, (cupped, packed), garnish = spoonful(shell, index, carried=True)
    px, py = _scoop(index)
    dx = shell.location.x
    for n in range(52):
        t = n/2
        f = 1+26*index+t
        dip = ease(t, 0, 3.5)
        scoop = ease(t, 2.5, 6)
        lift = ease(t, 6, 9.5)
        transfer = ease(t, 8, 14)
        roll = ease(t, 13, 17.5)-ease(t, 19, 22.5)
        leave = ease(t, 20, 26)
        nx, ny = _scoop(index+1) if index < 3 else (PAN+18, 0)
        x = px+7.54*(1-scoop)+(dx-px)*transfer+(nx+7.54-dx)*leave
        y = py+(2.28-py)*transfer+(ny-2.28)*leave
        z = 8.44-5.62*dip-.65*scoop+6.27*lift
        tilt = -.68*dip+.41*scoop+.27*lift
        key(spoon, f, (x, y, z), (1.96*roll, tilt, 0))
        # Lever the soft portion up over the advancing lip. The handle is
        # raised until the full bowl clears the skillet, then levels for travel.
        slip = ease(t, 15, 17.5)
        seat = ease(t, 17.5, 20.5)
        if t < 6:
            pos = px, py, PAN_FLOOR+(z-PAN_FLOOR)*scoop
            angle = 0, tilt*scoop, 0
        elif t <= 15:
            pos = x, y, z
            angle = 1.96*roll, tilt, 0
        else:
            pos = dx, 2.28*(1-slip), (8.44-1.91*slip)*(1-seat)+FLOOR*seat
            angle = .817*(1-slip), 0, 0
        key(portion, f, pos, angle)
        cupped.value = scoop-seat
        packed.value = seat
        cupped.keyframe_insert('value', frame=f)
        packed.keyframe_insert('value', frame=f)
        for part, resting, held, final in garnish:
            key(part, f, Vector(resting).lerp(Vector(held), scoop).lerp(Vector(final), seat))


def stuff(view):
    plate(LEFT)
    pan = skillet()
    pan.location.x = PAN
    pan.rotation_euler.z = -1.08
    trivet(PAN)
    spoon = tablespoon()
    for i, side in enumerate((-1, 1)):
        shell = _pepper(i, filled=False)
        shell.location = LEFT+side*PITCH, 0, FLOOR
        for j in range(2):
            _load(spoon, shell, 2*i+j)
    cam = camera((0, 0, 0), 76)
    for f in FRAMES:
        close = ease(f, 90, 105)
        frame_camera(cam, f, (10+(LEFT-11)*close, 0, 4.24-2.13*close), 85-49*close,
                     47 if view == 'main' else 61, 4)


def _move_pair(*, serve):
    tongs, _, jaws = grill_tongs('for peppers')
    # The inward edges of the paddles meet the widest point of the shoulder.
    start, span, idle = (35, 18, 12) if serve else (12, 27, 16)
    source, target = (SEAT, FLOOR) if serve else (FLOOR, SEAT)
    for i, side in enumerate((1, -1)):
        shell = _pepper(1-i, baked=serve)
        sx, dx = LEFT+side*PITCH, RIGHT+side*PITCH
        first = start+i*(span+idle)
        for f in range(first, first+span+1):
            x, z = carry(f-first, span, (sx, source), (dx, target), 8.2)
            key(shell, f, (x, 0, z))
    for f in FRAMES:
        t = f-start
        if t < 0:
            x = LEFT+PITCH-33*(1-ease(t, -16, -8))
            z = source+10*(1-ease(t, -9, -2))
            opening = 1-ease(t, -3, 0)
        elif t <= span:
            x, z = carry(t, span, (LEFT+PITCH, source), (RIGHT+PITCH, target), 8.2)
            opening = 0
        elif t < span+idle:
            t -= span
            x, z = carry(t-1, idle-2, (RIGHT+PITCH, target), (LEFT-PITCH, source), 11)
            opening = ease(t, 0, 2)-ease(t, idle-2, idle)
        elif t <= 2*span+idle:
            x, z = carry(t-span-idle, span, (LEFT-PITCH, source), (RIGHT-PITCH, target), 8.2)
            opening = 0
        else:
            t -= 2*span+idle
            opening = ease(t, 0, 3)
            x, z = RIGHT-PITCH-51*ease(t, 6, 16), target+10*ease(t, 2, 8)
        key(tongs, f, (x, .71, z+HEIGHT+.3), (-.66, 0, 0))
        for jaw, sign in zip(jaws, (-1, 1)):
            key(jaw, f, rot=(0, 0, sign*(.077-.057*opening)))


def _transfer_view(view, *, serving=False):
    cam = camera((0, 0, 0), 68)
    span = (36 if view == 'main' else 39) if serving else 31.5
    centre = span/2-.65 if serving else RIGHT
    for f in FRAMES:
        detail = ease(f, 87, 105)
        # A low head-on view foreshortens the rising shafts into the jaws.
        elevation = 61 if view == 'main' else 72
        target = centre*detail, 0, 4.36-(2.36 if serving else 1.27)*detail
        frame_camera(cam, f, target, 68+(span-68)*detail,
                     elevation-(18 if serving else 12)*detail, 12-10*detail)


def arrange(view):
    plate(LEFT)
    _dish(RIGHT)
    _move_pair(serve=False)
    _transfer_view(view)


def roast(view):
    dish = _dish()
    for i, side in enumerate((-1, 1)):
        shell = _pepper(i, heating=True)
        shell.parent = dish
        shell.location = side*PITCH, 0, SEAT
    heat_curls(dish, SEAT+HEIGHT+.75, start=72)
    bake(view, dish, size=39)


def _sauce(plate_body):
    jug = measuring_jug()
    plane = horizontal_cut('Blended passata', [(0, -DEPTH), *INTERIOR, (0, 0)], PUREE, jug)
    lip = (RIGHT+3.1, 0, 12.22)
    radius, depth = 10.77, .44
    contact = atan((DEPTH-depth*(radius/RADIUS)**2)/RADIUS)
    angles = tip(jug, plane, INTERIOR, lip, contact, 5, 27,
                 approach=1, retreat=(28, 41), offset=19)
    pool = liquid(cyl('Serving sauce', (0, 0, 0), radius, depth, PUREE, .15, plate_body, n=96))

    def level(f):
        return FLOOR+depth*ease(f, 10, 32)**.4

    flow('Sauce ribbon', PUREE, lip, -3.1, level, 1.05, angles, 5, highlight='#ff9651')
    for f in range(1, 34):
        h = level(f)-FLOOR
        spread = ease(f, 10, 32)**.3
        key(pool, f, (0, 0, FLOOR+h/2))
        scale_at(pool, f, (spread, spread, h/depth))


def serve_warm(view):
    _dish(LEFT)
    trivet(LEFT)
    _sauce(plate(RIGHT))
    _move_pair(serve=True)
    _transfer_view(view, serving=True)
