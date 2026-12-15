"""Share the skillet between two batches: sweat aromatics, then render the cured meats."""

from math import atan2, cos, hypot, sin, tau

import bpy

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.dice import onion_dice
from assets.ingredients.kielbasa import die
from assets.ingredients.mushroom import FLESH, SKIN, slice_mushroom
from assets.ingredients.pancetta import layers, slab
from core.camera import camera
from core.geometry import Surface
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.steam import steam
from operations.cured_dice import BACON_SCALE, SAUSAGE_SCALE
from operations.oil import GOLD, drizzle
from operations.preheat import skillet_hob
from operations.saute_slices import sauce
from operations.seasoning import shake
from operations.slide import slide
from operations.stir_fry import feed_board, sweep
from operations.sweat_onion import FLESH as ONION
from operations.sweat_onion import LAYERS, _sweat

TURN = 3.78


def _pan(view, *, heating=False, bacon=False):
    pan = skillet()
    pan.rotation_euler.z = 1.16
    skillet_hob(pan, Heat.TO_MEDIUM if heating else Heat.MEDIUM)
    pan_steam(pan, warming=heating)
    camera((.21, 1.67, 3.9), 65, 43 if view == 'main' else 56, 6)
    pool, glints = hot_oil(pan)
    pool.active_material = translucent('Pan film', '#dd902d' if bacon else GOLD, .64)
    for f in FRAMES if heating else (105,):
        spread = ease(f, 37, 91) if bacon else ease(f, 13, 39)**.5
        depth = .07*(.08+1.27*spread) if bacon else .105*spread
        key(pool, f, (0, 0, FLOOR+depth/2))
        scale_at(pool, f, (spread, spread, depth/.07))
        for glint in glints:
            scale_at(glint, f, (spread, spread, spread))
            key(glint, f, (0, 0, depth-.07))
    if heating and not bacon:
        cruet = drizzle((3, 0, 15), lambda f: FLOOR+.105*ease(f, 13, 39), start=8, end=29,
                        width=.67*1.5**.5, ripples=True)
        retreat = group('Return cruet')
        cruet.parent = retreat
        key(retreat, 30, (0, 0, 0))
        key(retreat, 45, (21, -47, 0))
    return pan


def _sites(n, radii):
    sites = []
    for ring, count in zip(radii, n):
        for j in range(count):
            a = tau*j/count+.23*ring
            r = ring+.38*cos(j*2.39+ring)
            sites.append((r*cos(a), r*sin(a)))
    sites.sort()
    return sites


def _cook(piece, i, start, x, y, z, drop, turns, flight):
    r, a = hypot(x, y), atan2(y, x)
    speed = .91+.14*sin(i*.81)
    yaw = i*2.39
    if start is None:
        piece.location = r*cos(a+speed*TURN*turns), r*sin(a+speed*TURN*turns), z
        piece.rotation_euler.z = yaw+TURN*turns
        return
    for f in range(flight, 106):
        move = ease(f, start, 97)
        wilt = ease(f, flight, 97)
        theta = a+speed*TURN*(turns-1+move)
        key(piece, f, (r*cos(theta), r*sin(theta), z+drop*(1-wilt)),
            (0, 0, yaw+TURN*(turns-1+move)))
        if drop:
            scale_at(piece, f, (1, 1, (z-FLOOR+drop*(1-wilt))/.56))


def vegetables(*, stage=2, frying=False):
    """The two additions have separate feed clocks and keep their positions between shots."""
    onion = frying and stage == 1
    start = 77 if onion else 55 if frying else None
    if frying:
        board = feed_board(None, 49, 69, travel=13.7, approach=35) if onion else feed_board(None, 14, 43, travel=13.7)
    pulp = _sweat('#f6f7e9', ONION) if onion else translucent('Sweet onion', ONION, .55)
    skin = _sweat('#e0e5c4', LAYERS) if onion else translucent('Onion layers', LAYERS, .55)
    pieces = []
    sites = _sites((18, 12, 6), (10.91, 7.24, 3.56))
    for row in range(6):
        for col, (x, y) in enumerate(sorted(sites[row*6:row*6+6], key=lambda xy: xy[1])):
            i = row*6+col
            obj = onion_dice(pulp=pulp, peel=skin)
            release = 49+row*4
            if onion:
                slide(obj, board, release, 1.1+row*2.17, (col-2.5)*1.79, .56, 0,
                      (x, y, FLOOR+.56), 2.39*i, .97)
            _cook(obj, i, start, x, y, FLOOR+.285, .275 if stage == 1 else 0, stage,
                  release+10 if onion else 1)
            if stage != 1:
                obj.scale.z = .285/.56
            pieces.append(obj)
    if stage == 1:
        return pieces
    skin = tint(SKIN, [(44, '#ae633e'), (97, SKIN)]) if frying else SKIN
    flesh = tint(FLESH, [(44, '#fff3da'), (97, FLESH)]) if frying else FLESH
    for i in range(12):
        row, col = divmod(i, 3)
        x = (row-1.5)*4.84+.37*sin(i)
        y = (col-1)*5.95+.47*cos(i)
        obj = slice_mushroom(f'Chestnut slice {i}', .94, 0, (0, 0, 0), skin=skin, flesh=flesh)
        obj['role'] = 'soft'
        release = 14+row*9+col
        if frying:
            slide(obj, board, release, 1.95+row*3.54, (col-1)*3.49, .36, 0,
                  (x, y, FLOOR+.43), 2.39*i, 1.97)
        _cook(obj, i, start, x, y, FLOOR+.43, 0, 1, release+10)
        pieces.append(obj)
    return pieces


def fry_vegetables(view, *, mushrooms):
    pan = _pan(view, heating=not mushrooms)
    vegetables(stage=2 if mushrooms else 1, frying=True)
    sweep(None, 55 if mushrooms else 77, 97, TURN, depth=.67)
    sizzle(pan, 1 if mushrooms else 52, 105, .69)
    if mushrooms:
        sauce(pan, 'Mushroom juices', translucent('Released moisture', '#eda74e', .58),
              lambda f: .54+.71*(ease(f, 24, 57)-ease(f, 59, 97)),
              spread=lambda f: ease(f, 21, 47)-ease(f, 79, 98))
        for x in (-7.36, -.94, 6.8):
            curl = steam(None, x, 1.2, 1.4, 9.84, x)
            scale_at(curl, 31, (0,)*3)
            scale_at(curl, 56, (1,)*3)
            scale_at(curl, 97, (.17,)*3)


def season_food(pan, pieces, floor, *, duration=19, starts=(16, 59), clearance=0, reserve=()):
    """Salt and pepper stop on the cut faces or exposed well under each discharge."""
    graph = bpy.context.evaluated_depsgraph_get()
    surfaces = [Surface.evaluated(part, graph) for piece in pieces
                for part in (piece, *piece.children) if part.type == 'MESH']

    def landing(x, y):
        top = floor
        for s in surfaces:
            if s.lo[0]-.29 < x < s.hi[0]+.29 and s.lo[1]-.29 < y < s.hi[1]+.29:
                for dx, dy in ((0, 0), (.23, 0), (-.23, 0), (0, .23), (0, -.23),
                               (.21, .21), (.21, -.21), (-.21, .21), (-.21, -.21)):
                    hit = s.tree.ray_cast((x+dx, y+dy, 10), (0, 0, -1))[0]
                    if hit:
                        top = max(top, hit.z)
        return top+.24

    receiver = group('Seasoning lanes')
    receiver['wall'] = pan['wall']
    occupied = list(reserve)
    for pepper, first in zip((False, True), starts):
        shake(receiver, occupied, pepper=pepper, first=first, duration=duration, surface=landing)
        jar = bpy.data.objects['Pepper shaker' if pepper else 'Salt shaker']
        if clearance:
            lift = group('Clear the deeper vessel')
            jar.parent = lift
            for frame, dz in ((first-9, clearance), (first, 0), (first+duration, 0),
                              (first+duration+9, clearance)):
                key(lift, frame, (0, 0, dz))
        key(jar, first-21, (43, jar.location.y, jar.location.z))
        key(jar, first+duration+25, (43, jar.location.y, jar.location.z))


def season_mushrooms(view):
    pan = _pan(view)
    season_food(pan, vegetables(), FLOOR)


def meats(*, adding=None):
    """Interleaved lanes let the second boardful settle directly in the rendered fat."""
    pieces = []
    if adding:
        board = feed_board(None, 18, 54, travel=14.32)
    shades = layers(cooked=True, browning=adding == 'bacon')
    for j in range(5):
        for lane in range(-3, 4):
            sausage = lane % 2
            if abs(lane) == 3 and j in (0, 4) or (sausage and adding == 'bacon'):
                continue
            if sausage:
                piece = die(cooked=True, browning=(48, 96) if adding else None)
                piece['body'] = piece.name
            else:
                piece = slab(None, shades, lane//2+1, j)
            scale = SAUSAGE_SCALE if sausage else BACON_SCALE
            piece.scale = (scale,)*3
            pieces.append(piece)
            # Stagger the landings without changing the order down the board.
            phase = 2.39*(7*j+lane)
            x, y = 3.85*(j-2)+.62*sin(phase), 3.39*lane+.48*cos(phase)
            angle = 1.27*sin(lane+j*2.38)
            if adding == ('sausage' if sausage else 'bacon'):
                release = 18+9*j
                slide(piece, board, release, 1.2+2.23*j, lane*1.21, .014, 0,
                      (x, y, FLOOR), angle, .96)
            else:
                piece.location = x, y, FLOOR
                piece.rotation_euler.z = angle
    return pieces


def fry_meats(view, *, adding):
    pan = _pan(view, heating=adding == 'bacon', bacon=True)
    for obj in meats(adding=adding):
        obj['inside'] = pan['wall']
    sizzle(pan, 36 if adding == 'bacon' else 1, 106, .67)
