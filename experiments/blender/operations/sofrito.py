"""Sauté shellfish in stages; soften garlic, reduce grated tomatoes, coat rice."""

from math import cos, pi, sin, tau
from random import Random

from mathutils import Vector

from assets.cookware.board import HALF_WIDTH, board
from assets.cookware.paellera import FLOOR, OIL, RADIUS
from assets.cookware.salad_bowl import FLOOR as BOWL_FLOOR
from assets.cookware.salad_bowl import bowl
from assets.ingredients.crustaceans import PEARL, RAW, SHELL, prawn
from assets.ingredients.dice import minced_garlic
from assets.ingredients.rice import WHITE
from assets.ingredients.seafood_portions import HEIGHT, IVORY, squid
from assets.ingredients.tomato_pulp import RED
from core.camera import camera
from core.materials import mat, tint
from core.motion import ease, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.grain_motion import stir_grains
from effects.liquids import horizontal_cut, liquid
from operations.crostini import frame_camera
from operations.garlic_rice import GOLDEN
from operations.grain_pan import RAW as WHITE_RICE
from operations.grain_pan import bed
from operations.heat_paellera import on_heat
from operations.pan_pour import _limit
from operations.pour import flow, tip, volume
from operations.slide import pour_grains, slide
from operations.spice_mix import add_spoonful
from operations.stir_fry import feed_board, sweep

GARLIC = '#ffe4a6'
TOAST = '#f9d69f'
REDUCED = '#bc3a16'
DRY = 1.35
COATED = ('#ee9035', '#ffc069', '#d9681f', '#e77b1e')
PAPRIKA = ('#d8681c', '#f89739', '#c25517', '#ed7e25')
GOLD = ('#ffbf35', '#ffdf6e', '#e48a17', '#ffa617')
STIRS = {12: (56, 92, 3.64), 13: (56, 91, 4.84), 14: (56, 92, 3.54), 15: (64, 93, 5.29),
         16: (51, 91, 5.52), 17: (49, 88, 5.77), 18: (64, 81, tau)}
# Index the turner into a gap between the inner two rings on each return.
ENTRY = {12: -.2, 13: -.7, 14: -3, 15: .52, 16: -.48, 17: -.38, 18: -.91}


def stir(pan, step, depth):
    start, end, arc = STIRS[step]
    sweep(pan, start, end, arc, angle=ENTRY[step], depth=depth)
    turner = next(obj for obj in pan.children if obj.name == 'Wooden turner')
    # Clear the wider ingredient-transfer camera before and after each sweep.
    path = group('Turner approach', parent=pan)
    turner.parent = path
    for f in range(start-18, start-7):
        key(path, f, (0, 24*(1-ease(f, start-18, start-8)), 0))
    for f in range(end+5, end+13):
        key(path, f, (0, 10*ease(f, end+5, end+12), 0))


def _spots(kind):
    rng = Random(kind)
    bands = {12: [(6, 2.85), (12, 11.34), (18, 18.51)], 13: [(8, 7.72), (10, 14.92)],
             14: [(12, 5.02), (12, 11.4)]}
    points = []
    for number, radius in bands[kind]:
        for i in range(number):
            a = tau*(i+.73)/number+rng.uniform(-.041, .041)
            if kind == 13:
                # Stagger the two prawn rings to keep four clear lanes as they fall.
                a = tau*(i+(.5 if number == 8 else .87))/number
            elif kind == 14 and radius > 10:
                a += STIRS[12][2]+STIRS[13][2]+pi/number
            r = radius if kind == 13 else radius+rng.uniform(-.12, .12)
            points.append((r*cos(a), r*sin(a), rng.uniform(-pi, pi)))
    points.sort()
    counts = {12: (6,)*6, 13: (4, 5, 5, 4), 14: (5, 5, 5, 5, 4)}
    first = 0
    for row, count in enumerate(counts[kind]):
        for col, point in enumerate(sorted(points[first:first+count], key=lambda p: p[1])):
            yield row, col, count, point
        first += count


def _seafood_board():
    # Use the full-size board for a single layer. Keep the low edge ahead
    # of each row until its trailing edge has cleared the maple.
    deck = board()
    poses = {}
    for f in range(1, 58):
        rise = ease(f, 1, 12)
        leave = ease(f, 40, 57)
        tilt = .36*rise+.08*ease(f, 12, 40)-.39*leave
        x = -6.55+9*(1-rise)+23*ease(f, 12, 40)+31*leave
        lip = Vector((x, 0, 10.85))
        key(deck, f, lip+Vector((HALF_WIDTH*cos(tilt), 0, HALF_WIDTH*sin(tilt))), (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _batch(pan, step, kind):
    adding = step == kind
    if adding:
        poses = feed_board(pan, 13, 43, travel=20.51, height=10.72) if kind == 14 else _seafood_board()
    batch = group(('Calamari', 'Shrimp', 'Garlic')[kind-12], parent=pan)
    # The mantle contracts as it becomes opaque. Moist garlic melts into the sofrito.
    raw, done, center, size = {12: (IVORY, TOAST, HEIGHT/2, .84),
                               13: (RAW, PEARL, .02, .94), 14: (GARLIC, GOLDEN, .325, .82)}[kind]
    color = tint(done, [(35, raw), (101, done)]) if adding else done
    if kind == 13:
        stripe = tint(SHELL, [(32, '#9b8788'), (91, SHELL)]) if adding else SHELL
    for i, (row, col, count, (x, y, yaw)) in enumerate(_spots(kind)):
        if kind == 12:
            item = squid(color, edge=i%4 == 3)
            along, across, z, clearance = 1.48+row*2.35, (col-2.5)*3.83, center+.05, 1.35
        elif kind == 13:
            item = prawn(color, stripe)
            along, across, z, clearance = 2.55+row*4.7, (col-(count-1)/2)*4.84, center+.04, 2.34
        else:
            item = minced_garlic()
            item.active_material = mat(color)
            along, across, z, clearance = 1.36+row*1.63, (col-2)*1.85, center+.04, .64
        item.parent = batch
        item['role'], item['body'] = 'particle', item.name
        item['inside'] = pan['wall']
        if adding:
            release = 12+row*10 if kind == 13 else 13+row*5
            slide(item, poses, release, along, across, z, 0, (x, y, FLOOR+.024+center), yaw, clearance)
        for f in (range(53, 106, 2) if adding else (1,)):
            contract = ease(f, 53, 98) if adding else 1
            scale = 1+(size-1)*contract
            scale_at(item, f, (scale, scale, scale))
            key(item, f, (x, y, FLOOR+.024+center*scale), (0, 0, yaw))
    # A common angular displacement keeps adjacent steps on the same poses.
    angle = sum(arc for j, (_, _, arc) in STIRS.items() if kind <= j < step)
    if step in STIRS:
        start, end, arc = STIRS[step]
        for f in range(start, end+1):
            key(batch, f, rot=(0, 0, angle+arc*ease(f, start, end)))
    else:
        batch.rotation_euler.z = angle
    return batch


def seafood(pan, step):
    squid_layer = _batch(pan, step, 12)
    shrimp_layer = _batch(pan, step, 13) if step >= 13 else None
    if 14 <= step <= 15:
        _batch(pan, step, 14)
    return squid_layer, shrimp_layer


def _tomato(pan, adding):
    def top(f):
        return .92-.16*ease(f, 55, 102) if adding else .76

    if adding:
        wall = bowl()
        profile = [(float(r), float(z)) for r, z in wall['cavity']]
        rim = profile[-1][1]
        cutter = horizontal_cut('Grated tomato', [(0, BOWL_FLOOR), *profile, (0, rim)], RED, wall.parent)
        # Solve the first spill angle of this wide curved bowl for 400 ml.
        relative = [(r, z-rim) for r, z in profile]
        angle = _limit(400, pi/2, lambda a: volume(relative, a, 0))
        lip = (-3.81, 0, 15.92)
        angles = tip(wall.parent, cutter, profile, lip, angle, 14, 43,
                     approach=1, retreat=(45, 59), offset=-39)
        flow('Tomato stream', RED, lip, 3.81, top, 2.19, angles, 5)
    color = tint(RED, [(45, RED), (96, REDUCED)]) if adding else REDUCED
    sauce = liquid(cyl('Sofrito', (0, 0, 0), 19.87, 1, color, .13, pan, n=96))
    for f in FRAMES if adding else (1,):
        spread = ease(f, 19, 72)**.5 if adding else 1
        key(sauce, f, (0, 0, (top(f)+FLOOR)/2))
        scale_at(sauce, f, (spread, spread, top(f)-FLOOR))


def rice_bed(pan, step, level=DRY):
    palette = COATED if step == 16 else PAPRIKA if step < 20 else GOLD
    initial = WHITE_RICE if step == 16 else COATED if step == 17 else None
    grains, base = bed(pan, level, palette, initial=initial, radius=RADIUS-.03, adding=step == 16)
    if step in STIRS:
        start, end, arc = STIRS[step]
        stir_grains(grains, start, end, turns=arc/tau)
    return grains, base


def saute(view, *, step):
    pan = on_heat()
    seafood(pan, step)
    start, end, arc = STIRS[step]
    stir(pan, step, .67 if step < 16 else DRY-.49)
    pan_steam(pan, warming=step == 12)
    if 15 <= step <= 16:
        _tomato(pan, step == 15)
    if step == 16:
        grains = []
        for i in range(77):
            loc = (i%11-5)*1.09, (i//11-3)*1.51, DRY+.1
            grain = ball('Dry rice', loc, (.27, .16, .11), WHITE, pan)
            grain['role'] = 'soft'
            grains.append(grain)
        pour_grains(pan, grains)
        scoop = next(obj for obj in pan.children if obj.name == 'Grain scoop')
        key(scoop, 56, (49, -12, 14))
        rice_bed(pan, step, lambda f: .82+(DRY-.82)*ease(f, 21, 44))
    elif step == 17:
        rice_bed(pan, step)
        layer = group('Sweet paprika', parent=pan)
        add_spoonful(layer, 'Paprika', '#ae2c10', 0, 0, 26, DRY+.24, 71, powder=True)
        for f in range(start, end+1):
            key(layer, f, rot=(0, 0, arc*ease(f, start, end)))
    sizzle(pan, 23 if step == 12 else 1, 105, OIL+.15 if step <= 14 else 1.05 if step == 15 else DRY+.16)
    width, angle = (66, 43) if view == 'main' else (74, 58)
    cam = camera((0, 0, 4.42), width, angle, 4)
    if step in (12, 13):
        for f in FRAMES:
            wide = 1-ease(f, 39, 61)
            frame_camera(cam, f, (13*wide, 0, 4.42+3.45*wide), width+25*wide, angle, 4)
    if step == 15:
        for f in FRAMES:
            wide = ease(f, 1, 14)-ease(f, 45, 64)
            frame_camera(cam, f, (0, 5*wide, 4.42+4.62*wide), width+16*wide, angle, 4)
