"""Brown racks first, then a link and two pairs of shoulder pieces, in the same fat."""

from math import cos, pi, sin

from mathutils import Euler, Vector

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.cookware.platter import FLOOR as PLATE
from assets.cookware.platter import platter
from assets.ingredients.pork import sausage
from assets.ingredients.pork_shoulder import cube
from assets.ingredients.ribs import HALF, portion
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.shaker import shaker
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, hidden_at, key
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob
from operations.render_fat import fat
from operations.tong_carry import carry

SIDE = 35.4


def meats(parent, *, browning=False):
    def shade(raw, done, start):
        return tint(raw, [(start, raw), (start+16, done)]) if browning else mat(done)

    pork = shade('#e78572', '#ae502a', 18)
    racks = [portion(label, parent, sides=(pork, pork), seasoned=False)[0] for label in 'AB']
    link = sausage(parent)
    link.children[0].active_material = shade('#d84929', '#942d12', 66)
    meat = shade('#d6605c', '#ba5d2f', 66)
    seam = shade('#fff0d6', '#e3a167', 66)
    pieces = [cube(i, parent, meat=meat, fat=seam) for i in range(4)]
    for piece in pieces:
        piece['body'] = piece.name
    return racks, pieces, link


def _position(f, start, lane, offset, batch):
    # Rear half of each platter holds both racks, front half the shoulder and link.
    left = (-SIDE+lane, PLATE)
    center = (lane, FLOOR)
    right = (SIDE+lane, PLATE)
    t = f-start
    if t <= 12:
        x, z = carry(t, 12, left, center, 12.8)
    else:
        x, z = carry(t-33, 11, center, right, 12.8)
    parked = 1-ease(t, 3, 10)+ease(t, 36, 42)
    return Vector((x, offset+(-6.48 if batch else 8.19)*parked, z))


def _shakers(batches):
    for pepper, side in ((False, -1), (True, 1)):
        jar, holes = shaker(pepper=pepper)
        for start, (racks, pieces, link) in zip((16, 73), batches):
            for i in range(-9, 20):
                f = start+i
                reach = ease(i, -9, 0)-ease(i, 9, 19)
                tilt = Euler((.33*reach, -side*(2.5+.09*sin(i))*reach, 0))
                lip = Vector((side*(3+.42*sin(i)), 20.7-reach*11.9, 17.8+.73*cos(i)))
                key(jar, f, lip, tilt)
                if i < 0 or i > 8 or i%2:
                    continue
                if racks:
                    target = racks[(i//2)%2]
                    x, y, z = 0, (i//4-1)*2.65+.54*side, HALF
                elif i < 8:
                    target = pieces[i//2]
                    x, y, z = 1.18*side, 0, 4.985
                else:
                    target = link
                    x, y, z = 1.82*side, 0, 4.8
                grain = peppercorn(target, (0, 0, 0)) if pepper else salt_crystal(target, (0, 0, 0), i)
                grain.rotation_euler = (0, 0, i)
                grain['role'] = 'particle'
                grain['body'] = grain.name
                hidden_at(grain, f-1, True)
                hidden_at(grain, f, False)
                origin = lip+tilt.to_matrix() @ (holes[i%5]+Vector((0, 0, .54)))-target.location
                end = Vector((x, y, z+(.22 if pepper else .195)))
                for dt in range(9):
                    t = dt/8
                    p = origin.lerp(end, t)
                    p.z = origin.z+(end.z-origin.z)*t*t
                    key(grain, f+dt, p)


def _clamp(tongs, frame, location, half, height, release):
    handle, _, jaws = tongs
    lift = 17*ease(release, 1, 4)+98*ease(release, 2, 4)
    key(handle, frame, location+Vector((0, 0, height+lift)), (-pi/2, 0, 0))
    angle = (5.1-half)/18 - .012*ease(release, 0, 1)
    for sign, jaw in zip((-1, 1), jaws):
        key(jaw, frame, rot=(0, 0, sign*angle))


def brown_batches(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)
    fat(pan)
    pan_steam(pan, warming=False)
    sizzle(pan, 15, 44, FLOOR+.18)
    sizzle(pan, 64, 96, FLOOR+.18)
    platter('Fresh cuts', (-SIDE, 0, 0))
    platter('Resting meat', (SIDE, 0, 0))
    racks, pieces, link = meats(None, browning=True)
    tools = [grill_tongs('for '+kind) for kind in ('left rack', 'right rack', 'sausage')]
    for f in FRAMES:
        # Open and lift off the second batch to leave both seasoning lanes clear.
        open_jaws = max(57-f, min(f-69, 90-f), f-101)
        for i, rack in enumerate(racks):
            rack.location = _position(f, 1, (2*i-1)*6.21, -1.02, False)
            rack.location.z += HALF
            key(rack, f, rack.location)
            shoulder = _position(f, 57, 0, -5.41+5.25*i, True)
            for j in range(2):
                key(pieces[2*i+j], f, shoulder+Vector(((2*j-1)*2.5, 0, 0)))
            if f <= 49:
                _clamp(tools[i], f, rack.location, 5.1, 0, f-45)
            elif f == 50:
                _clamp(tools[i], f, rack.location+Vector((0, (2*i-1)*3, 0)), 5.1, 0, 5)
            elif f >= 53:
                _clamp(tools[i], f, shoulder, 4.99, 2.66, open_jaws)
        pos = _position(f, 57, 0, 5.2, True)
        key(link, f, pos)
        _clamp(tools[2], f, pos, 6, 2.4, open_jaws)
    # Season against stationary, pan-local positions before the tongs lift again.
    for i, rack in enumerate(racks):
        rack.location = ((2*i-1)*6.21, -1.02, FLOOR+HALF)
    for i, piece in enumerate(pieces):
        piece.location = ((2*(i%2)-1)*2.5, -5.41+5.25*(i//2), FLOOR)
    link.location = (0, 5.2, FLOOR)
    _shakers(((racks, None, None), (None, pieces, link)))
    camera((0, 3, 5), 104, 49 if view == 'main' else 64)
