"""Transfer prepared roots, simmer uncovered and purée after lifting out the meat."""

from math import cos, hypot, pi, sin, tau

from mathutils import Vector

from assets.appliances.hob import Heat
from assets.ingredients.board_cuts import vegetable_round
from assets.ingredients.celery import stalk_piece
from assets.ingredients.dice import onion_dice
from assets.ingredients.pork import belly
from assets.ingredients.roots import cube
from assets.utensils.immersion_blender import immersion_blender
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from effects.boil import rolling_boil, vortex
from effects.simmer import ripple, simmer
from operations.cover import jug_pour
from operations.pea_stock import BASE, BELLY, BROTH, COOKED, PUREE, soup
from operations.poach import BACON, lift_meats, poach_links
from operations.seasoning import shake
from operations.slide import slide

# Release in order within each row. Keep the leafy celery tops off this board.
# Kind, starting X/Y, release, target X/Y, rotation after the drop.
CUTS = (
    ('leek', 2.26, -1.92, 24, -4.8, -1.96, .3),
    ('carrot', 5.86, -1.92, 41, -1.37, -2.13, .72),
    ('potato', 8.44, -1.92, 54, 1.27, -2.04, -.24),
    ('celery', 10.48, -1.92, 66, 3.58, -2.14, -.44),
    ('carrot', 12.98, -1.92, 79, 6.54, -1.68, -.61),
    ('onion', 1.61, 1.7, 18, -6.19, 1.09, -.61),
    ('celeriac', 3.74, 1.7, 31, -3.58, 1.01, .08),
    ('potato', 5.96, 1.7, 43, -1.18, .99, .14),
    ('celery', 8.22, 1.7, 55, 1.2, 1.01, -.72),
    ('leek', 11.84, 1.7, 72, 4.12, .28, -.41),
    ('celery', 2.6, -4.55, 26, -4.63, -5.15, -.41),
    ('onion', 4.71, -4.55, 38, -2.52, -5.18, .55),
    ('celeriac', 7.07, -3.95, 50, -.12, -5.31, .45),
    ('carrot', 9.84, -4.33, 63, 2.63, -5.04, -.55),
    ('onion', 12.58, -4.55, 74, 5.04, -4.51, 1.21),
)


def _piece(parent, kind, i):
    piece = group('Prepared '+kind, parent=parent)
    piece['body'] = piece.name
    if kind in ('leek', 'carrot'):
        leek = kind == 'leek'
        radius = 1.78 if leek else 1.17
        ring = vegetable_round((0, -radius, .56), 6 if leek and i else 1, leek=leek)
        ring.rotation_euler.x = -pi/2
        ring.parent = piece
        return piece, radius, .54
    if kind == 'celery':
        stalk_piece(piece)
        return piece, .82, .47
    if kind == 'onion':
        onion = onion_dice(piece, peel='#edc274', pulp='#fff3cf')
        onion['role'] = 'rigid'
        onion.location.z = .56
        return piece, .86, .59
    cube(piece, celeriac=kind == 'celeriac')
    return piece, .95, .98


def _vegetables(parent, height):
    for i, (kind, x, y, release, tx, ty, angle) in enumerate(CUTS):
        piece, clearance, depth = _piece(parent, kind, i)
        piece.location = tx, ty, height-depth
        piece.rotation_euler.z = angle
        yield piece, (x, y), release, clearance


def _batch(pan, height):
    batch = group('Vegetables', parent=pan)
    batch['inside'] = pan['wall']
    return [piece for piece, *_ in _vegetables(batch, height)]


def tip_across_pot(first=18, last=79):
    board = transfer_board()
    poses = {}
    for f in FRAMES:
        reach, leave = ease(f, 1, first), ease(f, last+1, last+25)
        tilt = .45*reach+.14*ease(f, first, last)-.56*leave
        travel = (f-first)/(last-first)
        lip = Vector((-2.2+13*(1-reach)+11.59*travel+17*leave, 0, 10.52))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def add_vegetables(view):
    pan, surface = soup(BROTH, lambda f: BASE+.18*ease(f, 26, 93))
    belly().location = BELLY
    poses = tip_across_pot()
    for piece, (x, y), release, clearance in _vegetables(pan, BASE+.18):
        piece['inside'] = pan['wall']
        tx, ty, tz = piece.location
        slide(piece, poses, release, x, y, .051, 0, (tx, ty, tz), piece.rotation_euler.z, clearance+.15)
        ripple(surface, (tx, ty), release+9, 1.44, 9)
    camera((6.82, 0, 4.22), 49, 50)


def uncovered(view):
    def level(f):
        return BASE+.18+(COOKED-BASE-.18)*ease(f, 58, 83)

    pan, surface = soup(BROTH, level, heat=Heat.TO_LOW)
    belly().location = BELLY
    for piece in _batch(pan, level(1)):
        x, y, z = piece.location
        for f in FRAMES:
            key(piece, f, (x, y, z+level(f)-level(1)))
    rolling_boil(surface, -9, 31)
    simmer(surface, gentle=True)
    jug_pour((5.68, -1.13, 14.35), level, start=53, end=78, contact=62, width=.63, offset=7.65)
    camera((5.61, 0, 2.46), 51, 52)


def _poaching(*, adding):
    pan, surface = soup(BROTH, COOKED)
    simmer(surface, gentle=True)
    pork = belly()
    if adding:
        key(pork, 42, BELLY)
        key(pork, 48, BACON)
    for i, piece in enumerate(_batch(pan, COOKED)):
        x, y, z = piece.location
        # Move the solids out of the way as the links displace the soup. Once
        # lifted, the cut vegetables rise in the same order as the removals.
        for f in FRAMES:
            if adding:
                dip = ease(f, 15, 20) if y < -1 else ease(f, 46, 51)
            else:
                dip = 1-ease(f, 12, 27) if y < -4 else 1-ease(f, 53, 69)
            if i in (4, 5):
                key(piece, f, (x, y+1.93*dip if i == 5 else y, z))
            else:
                key(piece, f, (x, y, z+(.64-z)*dip))
    return surface, pork


def add_links(view):
    surface, _ = _poaching(adding=True)
    poach_links(surface)
    camera((2.2, 0, 6.3), 49, 63)


def remove_meats(view):
    surface, pork = _poaching(adding=False)
    lift_meats(surface, pork, view)


def blend(view):
    color = tint(BROTH, [(35, BROTH), (83, PUREE)])
    pan, surface = soup(color, COOKED)
    blender = immersion_blender()
    pieces = _batch(pan, COOKED)
    vegetables = pieces[0].parent

    def center(f):
        a = tau*ease(f, 32, 90)
        return 2.18*cos(a), 1.94*sin(a)

    for f in FRAMES:
        plunge = ease(f, 6, 39)-ease(f, 88, 104)
        key(blender, f, (*center(f), 9.2-6.57*plunge), (0, .34-.12*plunge, 0))
        key(vegetables, f, rot=(0, 0, 2.57*ease(f, 26, 77)))
    for piece in pieces:
        x, y, z = piece.location
        # The blade draws vegetables under the opaque liquid before puréeing.
        t = int(6*max(0, hypot(x-2.18, y)-4))
        key(piece, 11+t, (x, y, z))
        key(piece, 22+t, (x, y, -1.23))
    vortex(surface, 31, 90, center)
    camera((0, 0, 3.24), 46, 61)


def season_puree(view):
    pan, _ = soup(PUREE, COOKED)
    occupied = []
    shake(pan, occupied, pepper=False, level=COOKED)
    shake(pan, occupied, pepper=True, level=COOKED)
    camera((5.65, 0, 4.12), 49, 51)
