"""Lift an actual portion out of a pan, gathering its loose coils in hinged tongs."""

from math import cos, sin

from assets.appliances.hob import ELEMENT_WIRE_RADIUS, ELEMENT_Z, PLATE_HEIGHT
from assets.cookware.plate import FLOOR, plate
from assets.ingredients.spaghetti import paths, strands, vertices
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.steam import steam
from operations.crostini import frame_camera
from operations.melt_mozzarella import CREAM, STIR, pasta_pan
from operations.tong_carry import carry
from operations.toss_pasta import BASE, MIX, surface

COUNTER = -PLATE_HEIGHT-ELEMENT_Z-ELEMENT_WIRE_RADIUS
PLATE_X = 35


def _coils(load, start, tight, loose):
    pasta = strands(load, start, CREAM)
    pasta.shape_key_add(name='On top of the pan')
    for name, lines, keys in (
        ('Gathered', tight, ((13, 0), (26, 1), (70, 1), (82, 0))),
        ('Released', loose, ((70, 0), (82, 1))),
    ):
        shape = pasta.shape_key_add(name=name)
        shape.data.foreach_set('co', vertices(lines).astype('f').ravel())
        for frame, value in keys:
            shape.value = value
            shape.keyframe_insert('value', frame=frame)


def _sauce(load, pieces, level, tight, loose, angle):
    # High pieces go with the top quarter of the noodles. As they lift, let the
    # remainder settle onto the exposed lower strands instead of hanging in air.
    pieces.sort(key=lambda piece: piece.location.z, reverse=True)
    for i, piece in enumerate(pieces):
        x, y, z = piece.location
        u, v = x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle)
        if i >= len(pieces)//4:
            h = min(z, level(u, v))
            if h < z:
                key(piece, 24, (x, y, z))
                key(piece, 35, (x, y, h))
            continue
        piece.parent = load
        piece.rotation_euler.z += angle
        key(piece, 13, (u, v, z-BASE))
        # Each topping stays attached to the same point on its strand during release.
        j, k = (7*i+3)%len(tight), (13*i+2)%tight.shape[1]
        for f, lines in ((26, tight), (70, tight), (82, loose)):
            a, b, h = lines[j, k]
            key(piece, f, (a, b, max(.62, h+.16)))


def serve_hot(view):
    _, mixed, cheese, lines = pasta_pan(serving=True)
    dish = plate(PLATE_X, glaze='#d6e4dc')
    dish.location.z = COUNTER
    load = group('Portion in tongs')
    tight, loose = paths(4.68, 6.05, 100), paths(7.43, 4.77, 100)
    _coils(load, lines[-25:], tight, loose)
    level = surface(lines[:-25])
    _sauce(load, mixed, level, tight, loose, 0)
    _sauce(load, cheese, level, tight, loose, -MIX)
    handle, _, jaws = grill_tongs('for serving')
    for f in FRAMES:
        x, z = carry(f-26, 44, (0, BASE), (PLATE_X, COUNTER+FLOOR), 12.2)
        key(load, f, (x, 0, z), (0, 0, MIX+STIR+.55*ease(f, 26, 69)))
        grip = ease(f, 13, 26)-ease(f, 70, 82)
        out = ease(f, 83, 101)
        reach = 1-ease(f, 1, 13)
        key(handle, f, (x+41*out*out, 0, z+2.88+8.1*reach+8.6*out), (-1.12, 0, -.54))
        for jaw, side in zip(jaws, (-1, 1)):
            key(jaw, f, rot=(0, 0, side*.117*grip))
    for x, y in ((-3.1, 2.4), (.44, 3.2), (2.31, .75)):
        vapor = steam(dish, x, y, FLOOR+3, 8.44, x)
        scale_at(vapor, 66, (0,)*3)
        scale_at(vapor, 80, (1,)*3)
    cam = camera((0, 0, 0), 86)
    for f in FRAMES:
        follow = ease(f, 40, 100)
        frame_camera(cam, f, (10+25*follow, 0, 5-2.7*follow), 86-41*follow,
                     (37 if view == 'main' else 48)+8*follow)
