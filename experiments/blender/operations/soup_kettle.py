"""Large pot of mixed meat stock with a removable screen and close-fitting glass lid."""

from math import atan, cos, pi, sin

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.cookware.glass_lid import wide_lid
from assets.cookware.pasta_pot import FLOOR, GRID, RADIUS, RIM, boiler, colander
from assets.cookware.pot import POT_R, STOCK_FLOOR, stockpot
from assets.cookware.pot import RIM as POUR_RIM
from assets.cookware.saucer import saucer
from assets.ingredients.drumstick import HEIGHT, drumstick
from assets.ingredients.stew_beef import THICKNESS, chuck_finish, steak
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import mat, tint, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.boil import foam, rolling_boil
from effects.liquids import horizontal_cut, liquid
from effects.simmer import ripple, simmer
from effects.steam import steam
from operations.crostini import frame_camera
from operations.pour import flow, tip
from operations.preheat import skillet_hob

AREA = pi*RADIUS**2
FULL = FLOOR+4500/AREA
AMBER = '#efb049'
PALE = '#f2cb82'
SEAT = RIM+.23
MEAT_TOP = GRID+HEIGHT+THICKNESS


def load_tray(pieces, release, *, height=10.4, withdraw_front=False):
    """Draw the broad board back along the slide direction. All pieces ride it to the edge."""
    tray = board()
    tray.rotation_euler.z = pi/2
    pivot = group('Loading lip')
    tray.parent = pivot
    tray.location.x = 13
    for f in FRAMES:
        t = ease(f, release-14, release)
        tilt = .24*ease(f, release-14, release-2)
        retreat = (72 if withdraw_front else 56)*ease(f, release, release+10)
        x = -6.9+14.2*t+52*(1-ease(f, release-23, release-13))
        if not withdraw_front:
            x += retreat
        key(pivot, f, (x, -retreat if withdraw_front else 0, height), (0, -tilt, 0))
        for piece, (tx, y, z), yaw, base in pieces:
            base += .028+.068*ease(f, release-14, release-11)
            if f <= release:
                along = tx+8.8-15.35*t
                key(piece, f, (x+along*cos(tilt)-base*sin(tilt), y,
                               height+along*sin(tilt)+base*cos(tilt)), (0, -tilt, yaw))
            elif f <= release+9:
                u = (f-release)/9
                start = tx-6.55
                dx = 7.3+start*cos(.24)-base*sin(.24)-tx
                dz = height+start*sin(.24)+base*cos(.24)-z
                key(piece, f, (tx+dx*(1-u), y, z+dz*(1-u*u)), (0, -.24*(1-u), yaw))
    return pivot


def meats(insert, *, loading=False):
    legs, beef = [], []
    for i in range(5):
        leg, *_ = drumstick(boiling=loading, cooked=not loading)
        legs.append((leg, (0, 3.92*(i-2), GRID), pi*(i%2), 0))
    for i in (-1, 1):
        material = chuck_finish((70, 102) if loading else None, cooked=not loading, variant=i)
        slab = steak((0, 0, 0), material, rows=2)
        beef.append((slab, (0, 3.21*i, GRID+HEIGHT+THICKNESS/2), 0, THICKNESS/2))
    for piece, loc, yaw, _ in legs+beef:
        if loading:
            piece.rotation_mode = 'ZYX'
        else:
            piece.parent = insert
            piece.location = (loc[0], loc[1], loc[2]-GRID)
            piece.rotation_euler.z = yaw
    if loading:
        load_tray(legs, 15, height=11.6, withdraw_front=True)
        load_tray(beef, 40, height=11.6)
    return legs, beef


def stock(heat, level, color=PALE, *, loading=False, covered=None):
    pot = boiler()
    if heat:
        skillet_hob(pot, heat)
    insert = colander(folding=True)
    insert.location.z = GRID
    for layer in meats(insert, loading=loading):
        for body, *_ in layer:
            body['inside'] = pot['wall']
    surface = group('Stock surface')
    water = tint(WATER, [(61, WATER), (100, color)]) if loading else translucent('Clear stock', color, .38)
    if loading:
        water.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .38
    fluid = liquid(cyl('Meat broth', (0, 0, 0), RADIUS-.035, 1, water, parent=pot, n=96))
    for f in FRAMES:
        h = level(f) if callable(level) else level
        key(fluid, f, (0, 0, (h+FLOOR)/2))
        scale_at(fluid, f, (1, 1, h-FLOOR))
        key(surface, f, (0, 0, h))
    for i, x in enumerate((-5.7, -.21, 4.93)):
        vapor = steam(surface, x, 5.2, .15, 9.11, i*1.72)
        for f in FRAMES[::4]:
            size = ease(f, 80, 98) if loading else 1
            if covered:
                size *= 1-covered(f)
            scale_at(vapor, f, (size,)*3)
    return pot, insert, fluid, surface


def lid_position(path):
    lid = wide_lid(12.58)
    for f in FRAMES:
        gap, lift, travel = path(f)
        key(lid, f, (-gap-49*travel, 0, SEAT+8.2*lift), (0, -.32*travel, 0))
    return lid


def fill(view):
    def level(f):
        return FLOOR+(FULL-FLOOR)*ease(f, 63, 90)
    _, _, _, surface = stock(Heat.TO_MEDIUM, level, loading=True)
    jug = stockpot(0)
    jug.rotation_euler.z = pi/2
    pivot = group('Cold water pot')
    jug.parent = pivot
    interior = [(8.64, STOCK_FLOOR), (8.91, STOCK_FLOOR+.13), (POT_R, STOCK_FLOOR+.4), (POT_R, POUR_RIM)]
    plane = horizontal_cut('Three litres', [(0, STOCK_FLOOR), *interior, (0, POUR_RIM)],
                           translucent('Fresh water', WATER, .63), pivot)
    lip = (-4.2, 0, 21.1)
    angle = atan((POUR_RIM-STOCK_FLOOR-3000/(pi*POT_R**2))/POT_R)
    angles = tip(pivot, plane, interior, lip, angle, 57, 84, approach=43, retreat=(85, 100), offset=-44)
    flow('Cold water stream', WATER, lip, 3.45, level, 1.94, angles, 6, highlight='#d5feff')
    rolling_boil(surface, 85, 106, color='#ffebaf')
    cam = camera((0, 0, 6), 65)
    for f in FRAMES:
        pour = ease(f, 39, 57)-ease(f, 86, 102)
        boil = ease(f, 84, 105)
        frame_camera(cam, f, (6-8*pour-5*boil, 0, 3.9+7.82*pour-5.8*boil), 73+7*pour-18*boil,
                     (38 if view == 'main' else 53)+18*boil)


def skim(view):
    _, _, _, surface = stock(Heat.MEDIUM, FULL)
    rolling_boil(surface, -5, 65, color='#fff0bb')
    dish = 22
    saucer((dish, 0, 0))
    spoon = tasting_spoon()
    froth = foam(surface)
    for i, part in enumerate(froth.children):
        part.active_material = mat(('#958d87', '#c5c1b6', '#aa9e94')[i%3])
    ripple(surface, (1.6, 0), 43, 2.4)
    for f in FRAMES:
        down = ease(f, 13, 36)
        up = ease(f, 41, 54)
        carry = ease(f, 54, 74)
        lower = ease(f, 74, 85)
        turn = ease(f, 84, 95)
        withdraw = ease(f, 96, 105)
        x = 1.6+(dish+.98-1.6)*carry
        z = FULL-.33+10.54*(1-down+up)-9.17*lower
        yaw = .24+.69*(ease(f, 21, 29)-ease(f, 44, 54))
        key(spoon, f, (x+9*(1-down), 0, z+4*withdraw), (0, -1.32*(turn-withdraw), yaw))
        key(froth, f, (x-1.24*turn, 0, -.25*ease(f, 36, 41)+10.54*up-9.17*lower
                       +(.46-FULL+.25-10.54+9.17)*turn))
    camera((9, 0, 2.5), 57, 54 if view == 'main' else 68)


def cover(view):
    _, _, _, surface = stock(Heat.TO_LOW, FULL, covered=lambda f: ease(f, 56, 83))
    rolling_boil(surface, -10, 29, color='#ffe393')
    simmer(surface, True)
    lid_position(lambda f: (0, 1-ease(f, 62, 83), 1-ease(f, 37, 64)))
    camera((4.3, -1.7, 3), 59, 49 if view == 'main' else 62)
