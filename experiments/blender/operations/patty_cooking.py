"""Single-layer frying, resting on clean porcelain, then filling split rolls."""

from assets.appliances.hob import Heat
from assets.cookware import board, platter, skillet
from assets.ingredients.beef_patty import CENTRES, HALF, SEARED, patty, pepper
from assets.ingredients.burger_bun import HEEL, bun
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.frying import sizzle
from effects.liquids import liquid
from effects.steam import steam
from operations.french_toast import COUNTER
from operations.preheat import skillet_hob
from operations.tong_carry import carry

RAW_X = -37.5
CLEAN_X = 33.65
BOARD_Z = COUNTER+2.16
PLATE_Z = COUNTER+platter.FLOOR
PAN_Z = skillet.FLOOR+HALF
RIM_BROWN = .32


def hot_pan():
    pan = skillet.skillet()
    skillet_hob(pan, Heat.MEDIUM)
    return pan


def seasoned(i, lower=SEARED, upper=SEARED, *, pan=None):
    root, _ = patty(i, lower=lower, upper=upper, inside=pan['wall'] if pan else None)
    for side in (-1, 1):
        for grain in pepper(root, i, side):
            grain.location.y *= -1
    return root


def drippings(pan, x, y, start=1):
    patch = group('Pan drippings', (x, y, skillet.FLOOR), pan)
    tallow = liquid(cyl('Rendered fat', (0, 0, .027), 5.79, .054, '#ac6627', .02, patch))
    if start > 1:
        scale_at(tallow, start, (0, 0, 1))
        scale_at(tallow, start+19, (1, 1, 1))
    sizzle(patch, start, 115, .085)
    for bubble in patch.children:
        if bubble != tallow:
            bubble.location.xy = bubble.location.xy.normalized()*5.48
    return tallow


def warmth(parent, x, y, z, start=1, end=106):
    vapour = steam(parent, x-1, y+1.6, z, 5.4, x+2*y)
    if start > 1:
        scale_at(vapour, start, (0,)*3)
        scale_at(vapour, start+12, (1,)*3)
    if end <= 105:
        scale_at(vapour, end-10, (1,)*3)
        scale_at(vapour, end, (0,)*3)


def fry_patties(view):
    pan = hot_pan()
    board.board().location = RAW_X, 0, BOARD_Z
    for i, (x, y) in enumerate(CENTRES):
        start = 3+i*18
        hit = start+21
        root = seasoned(i, ((hit, 0), (hit+22, 1)), ((hit+3, 0), (hit+26, RIM_BROWN)))
        for f in FRAMES:
            dx, z = carry(f-start, 21, (RAW_X, BOARD_Z+HALF), (0, PAN_Z), 7.58)
            key(root, f, (x+dx, y, z))
        drippings(pan, x, y, hit)
        warmth(pan, x, y, PAN_Z+HALF, hit+6)
    camera((-19, 4.7, 2.38), 80, 39 if view == 'main' else 53)


def rest_patties(view):
    pan = hot_pan()
    platter.platter('Resting platter', (CLEAN_X, 0, COUNTER))
    for i, (x, y) in enumerate(CENTRES):
        root = seasoned(i)
        start = 4+i*18
        for f in FRAMES:
            dx, z = carry(f-start, 21, (0, PAN_Z), (CLEAN_X, PLATE_Z+HALF), 7.58)
            key(root, f, (x+dx, y, z))
        fat = drippings(pan, x, y)
        fat.active_material = tint('#ac6627', ((start, '#ac6627'), (start+6, '#503b30')))
        scale_at(fat, start, (1, 1, 1))
        scale_at(fat, start+10, (.86, .59, 1))
        warmth(root, 0, 0, HALF, end=79+i*8)
    camera((15.5, 5.23, 2.38), 72, 39 if view == 'main' else 50)


def fill_rolls(view):
    d = 15.6
    platter.platter('Resting platter', (-d, 0, 0))
    platter.platter('Buns platter', (d, 0, 0))
    floor = platter.FLOOR
    for i, (x, y) in enumerate(CENTRES):
        root = seasoned(i)
        lower, upper = bun(i)
        lower.location = (x+d, y, floor)
        start = 3+i*21
        for f in FRAMES:
            t = f-start
            dx, z = carry(t, 22, (-d, floor+HALF), (d, floor+HEEL+HALF), 7.25)
            key(root, f, (x+dx, y, z))
            lift = ease(t, -1, 10)
            close = ease(t, 21, 33)
            # The open crown travels outwards; let the patty seat before it closes.
            key(upper, f, (x+d+.77*(lift-close), y,
                           floor+HEEL+9.4*lift-(9.4-2*HALF)*close),
                (0, .36*(lift-close), 0))
    camera((0, .35, 3.55), 65, 33 if view == 'main' else 52, 4)
