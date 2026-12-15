"""Marinate narrow breast strips and separated onion layers in a wide stoneware bowl."""

from math import cos, sin

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.dicing_grid import FRESH
from assets.ingredients.garlic import crushed
from assets.ingredients.onion_strip import onion_strip
from assets.ingredients.tenderloin import strip
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import group
from operations.garlic_press import squeeze
from operations.slide import slide
from operations.spice_flight import sprinkle
from operations.spice_mix import small_pour
from operations.spoon_work import stirring_spoon
from operations.stir_fry import feed_board

RAW = (FRESH, '#fff3d4')
COATED = ('#d76a36', '#f8bf68')
BROWN = ('#eea44b', '#a7441b')
MEAT = 16
TOTAL = 40


def colors(start, end, first, last):
    return tuple(tint(b, [(first, a), (last, b)]) for a, b in zip(start, end, strict=True))


def cut(parent, i, shades):
    if i < MEAT:
        piece = strip(i, shades[0], parent)
        piece.name = 'Chicken strip'
    else:
        piece = onion_strip(i, strips=False)
        piece.parent = parent
        piece.active_material = mat(shades[1])
        if shades != BROWN:
            piece.data.materials[1] = mat('#cf9b52')
    return piece


def site(i):
    if i < MEAT:
        bank, row = divmod(i, 8)
        return (-2.85+5.7*bank+.25*cos(i), (row-3.5)*1.48, FLOOR), .081*sin(i)
    bank, row = divmod(i-MEAT, 8)
    return ((bank-1)*4.39, (row-3.5)*1.49, FLOOR+1.39+.22*(bank%2)), .27*sin(i*2)


def _load(stage):
    shell = bowl()
    body = shell.parent
    layer = group('Marinating strips', parent=body)
    layer['role'] = 'soft'
    shades = colors(RAW, COATED, 65, 92) if stage == 'season' else RAW
    if stage in ('meat', 'onion'):
        poses = feed_board(body, 19, 76, travel=7, height=11.4)
        if stage == 'meat':
            for obj in body.children_recursive:
                if obj.type == 'MESH' and obj.name.startswith('Maple'):
                    obj.active_material = mat('#e0eeee')
    for i in range(MEAT if stage == 'meat' else TOTAL):
        piece = cut(layer, i, shades)
        pos, turn = site(i)
        if stage == 'meat' or (stage == 'onion' and i >= MEAT):
            bank, row = divmod(i if stage == 'meat' else i-MEAT, 8)
            if stage == 'meat':
                x, z, angle = 3.2+6.6*bank, 0, 0
                release = 24+41*bank+row%3
            else:
                x, z, angle = 2.7+4.4*bank, .23+.44*(row%2), 0
                release = 21+24*bank+row%2*4
            slide(piece, poses, release, x, (row-3.5)*1.31, z, angle, pos, turn, 2.6)
        else:
            piece.location, piece.rotation_euler.z = pos, turn
        if stage == 'season':
            x, y, z = pos
            for f in range(63, 94):
                t = ease(f, 63, 93)
                a = t*(6.2-.023*(x*x+y*y))+.21*sin(i)*sin(3.14*t)
                key(piece, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z+.25*sin(3.14*t)),
                    (0, 0, a+turn))
    return body


def add_strips(view, *, onion=False):
    _load('onion' if onion else 'meat')
    camera((6, 0, 7.1), 46, 48 if view == 'main' else 64, 8)


def add_garlic(view):
    _load('garlic')
    squeeze((0, 0, 2.72), 1, 89, cloves=1, load=True)
    cam = camera((3, 0, 10.1), 46, 39 if view == 'main' else 57, 8)
    home = cam.location.copy()
    for frame, dz, width in ((1, 0, 46), (36, 0, 46), (64, -3, 39)):
        key(cam, frame, (home.x, home.y, home.z+dz))
        cam.data.ortho_scale = width
        cam.data.keyframe_insert('ortho_scale', frame=frame)


def marinade(view):
    body = _load('season')
    garlic = crushed((0, 0, 2.72), 1)
    scale_at(garlic, 65, (1,)*3)
    scale_at(garlic, 78, (0,)*3)
    for f, x in ((12, -3.1), (32, 3.1)):
        sprinkle('Gyros seasoning', '#bd4820', f, (x, x*.92, 2.83), 12, dissolve=79-f)
    small_pour('Oil', '#f3aa1c', (-2.42, 0, 12.2), lambda f: 2.7, 45, 58, height=1.58, width=.55)
    spoon = stirring_spoon(63, 93, height=3.19, path=(4.8, 4.7), retreat=(0, 9.5))
    approach = group('Spoon approach')
    spoon.parent = approach
    key(approach, 51, (0, 32, 7))
    key(approach, 63, (0, 0, 0))
    key(approach, 95, (0, 0, 0))
    key(approach, 105, (0, 33, 7))
    key(body, 96, (0, 0, 0))
    key(body, 105, (-7.6, 2, 0))
    camera((-.9, 0, 6), 43, 48 if view == 'main' else 62, 3)
