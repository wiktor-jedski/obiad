"""Slide streaky bacon into a hot braiser, then skim it out of the fat."""

from math import pi

from assets.appliances.hob import Heat
from assets.cookware.dutch_oven import FLOOR, dutch_oven
from assets.ingredients.pork import belly_slice
from assets.utensils.slotted_turner import THICKNESS, slotted_turner
from core.camera import camera
from core.materials import finish, mat, tint
from core.motion import ease, key, scale_at
from core.primitives import arc, ball, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.frying import pan_steam, sizzle
from effects.liquids import liquid
from operations.preheat import skillet_hob
from operations.slide import slide
from operations.stir_fry import feed_board

BACON_Y = 4.35
LIP_Y = 9.82


def fat(pan, *, rendering=False, radius=10.6):
    golden = finish('Golden drippings', '#e3a23b', .21)
    film = liquid(cyl('Rendered fat', (0, 0, FLOOR+.035), radius, .07, golden, parent=pan, n=96))
    for a in (1.7, 3.32, 4.16, 5.61):
        tube('Fat glint', arc(radius*.9, a, a+.59, .08), .092, '#ffe699', film)
    if rendering:
        scale_at(film, 53, (0,)*3)
        scale_at(film, 99, (1,)*3)
    return film


def strips(parent, *, frying=False, rows=4):
    colors = [tint(raw, [(60, raw), (97, done)]) if frying else mat(done) for raw, done in
              (('#c44645', '#90341b'), ('#fff0d6', '#e59a56'), ('#974329', '#622316'))]
    for i in range(3*rows):
        col, row = divmod(i, rows)
        strip = group('Flat rasher', parent=parent)
        strip['body'] = strip.name
        cut = belly_slice(strip, start=.8*i, end=.8*(i+1))
        cut.rotation_euler.x = -pi/2
        cut.location = 0, -1.26, .4
        for j, part in enumerate(sorted(cut.children, key=lambda o: o.name)):
            part.active_material = colors[2 if j == 4 else j%2]
        yield strip, col, row


def _position(col, row):
    return (col-1)*4.37, (row-1.5)*2.69


def crisp(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.TO_MEDIUM)
    pan_steam(pan, warming=True)
    fat(pan, rendering=True)
    load = group('Bacon lane', (0, BACON_Y, 0), pan)
    poses = feed_board(load, 45, 67, travel=8.6, height=13.1)
    for strip, col, row in strips(load, frying=True):
        x, y = _position(col, row)
        slide(strip, poses, 45+col*11, x+7.13, y, .06, 0, (x, y, FLOOR), 0, clearance=2.19)
    sizzle(pan, 56, LAST, FLOOR+.12)
    camera((4.6, .3, 3.5), 66, 47 if view == 'main' else 58, 4)


def skim(view):
    pan = dutch_oven()
    skillet_hob(pan, Heat.MEDIUM)
    fat(pan)
    sizzle(pan, 1, 61, FLOOR+.12)
    pan_steam(pan, warming=False)
    tool = slotted_turner()
    load = list(strips(None))
    for f in FRAMES:
        lower = ease(f, 1, 20)
        slide_in = ease(f, 20, 54)
        lift = ease(f, 54, 74)
        away = ease(f, 80, 104)
        dx = 29*away
        y = -1.16+(LIP_Y+1.16)*slide_in-3*lift
        z = FLOOR+10*(1-lower)+11.4*lift-3*away
        key(tool, f, (dx, y, z))
        for strip, col, row in load:
            x, lane = _position(col, row)
            near = BACON_Y+lane-1.3
            rise = ease(y+3*lift, near-.1, near+.69)
            key(strip, f, (dx+x, BACON_Y+lane-3*lift, FLOOR+rise*(z-FLOOR+THICKNESS)))
    for i in range(9):
        drop = liquid(ball('Dripping fat', (0, 0, 0), (.19, .19, .37), '#e39728'))
        for dt in range(8):
            t = dt/7
            f = 68+i+dt
            key(drop, f, (1.96*(i%5-2)+.49, 1.33*(i%7-3), FLOOR+11.1*(1-t*t)))
            scale_at(drop, f, ((1 if 0 < dt < 7 else 0),)*3)
    cam = camera((0, -2, 6), 61, 43 if view == 'main' else 56, 23)
    key(cam, 63, cam.location)
    key(cam, 103, (cam.location.x+9, cam.location.y, cam.location.z))
    cam.data.keyframe_insert('ortho_scale', frame=63)
    cam.data.ortho_scale = 72
    cam.data.keyframe_insert('ortho_scale', frame=103)
