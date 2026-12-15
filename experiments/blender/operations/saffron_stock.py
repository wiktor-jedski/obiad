"""One pour of strained stock, one turn through the saffron, then hands off."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.paellera import RADIUS
from assets.cookware.pot import INTERIOR, POT_FLOOR, POT_R, RIM, STOCK_FLOOR, stockpot
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.crostini import frame_camera
from operations.heat_paellera import on_heat
from operations.pour import flow, tip
from operations.seasoning import shake
from operations.shellfish_stock import STOCK
from operations.sofrito import DRY, rice_bed, seafood, stir
from operations.spoon_work import taste

WET = DRY+2000/(pi*RADIUS**2)
SAFFRON = '#e28b1e'
ABSORBED = 2.55


def levels(step, f):
    if step == 18:
        return DRY, DRY+(WET-DRY)*ease(f, 19, 47)
    if step == 19:
        return DRY, WET
    if step == 20:
        u = ease(f, 35, 101)
        return DRY+.44*u, WET-.44*u
    if step == 21:
        u = ease(f, 4, 84)
        return DRY+.44+(ABSORBED-DRY-.44)*u, WET-.44-.47*u
    return ABSORBED, WET-.91


def simmer_pan(step):
    heat = Heat.TO_LOW if step == 20 else Heat.LOW if step >= 21 else Heat.MEDIUM
    pan = on_heat(heat)
    calamari = seafood(pan, step)[0]
    # The incoming stream pushes the innermost pieces away from the tasting well.
    for piece in calamari.children:
        x, y, z = piece.location
        if x*x+y*y < 16:
            if step == 18:
                key(piece, 24, (x, y, z))
            key(piece, 45, (1.51*x, 1.51*y, z))
    rice_bed(pan, step, lambda f: levels(step, f)[0])
    gravy = liquid(cyl('Saffron stock', (0, 0, 0), 19.96, 1,
                       translucent('Steeping saffron', SAFFRON, .68), parent=pan, n=96))
    surface = group('Paella surface', parent=pan)
    simmer(surface, True)
    for x, y in ((-8.3, 10.1), (6.6, 12.35), (13.61, 5.29), (-14.69, -1.21)):
        steam(surface, x, y, .21, 9.84, x)
    for i in range(5):
        a = i*tau/5+.68
        liquid(tube('Stock glint', arc(18.86, a, a+.41, .02), .105, '#ffe592', surface))
    for f in FRAMES:
        floor, level = levels(step, f)
        height = max(0, level-floor)
        key(gravy, f, (0, 0, floor+height/2))
        scale_at(gravy, f, (1, 1, height))
        key(surface, f, (0, 0, level))
        visible = ease(f, 19, 45) if step == 18 else min(1, height/.24)
        scale_at(surface, f, (visible,)*3)
    return pan, gravy


def _saffron(pan):
    for i in range(9):
        a = i*2.39
        strand = tube('Saffron filament', [(-1.3, 0, 0), (-.54, .23, .04), (.32, -.08, .08),
                                           (1.45, .35, 0)], .095, '#ab1d12' if i%2 else '#e82b0c', pan)
        strand['role'] = 'soft'
        start = 43+i
        for f in range(start, 94):
            fall = min(1, (f-start)/10)**2
            stir = ease(f, 64, 81)
            angle = a+tau*stir
            r = 2+.47*i+i*stir
            key(strand, f, (r*cos(angle), r*sin(angle), WET+67*(1-fall)-.36*ease(f, 79, 93)),
                (0, 0, a*1.41+4.57*stir))


def stock_and_saffron(view):
    pan, _ = simmer_pan(18)
    axis = group('Pour axis')
    source = stockpot(0)
    source.rotation_euler.z = pi/2
    source.parent = axis
    cavity = [(r, h+STOCK_FLOOR-POT_FLOOR) for r, h in INTERIOR[:-1]]+[INTERIOR[-1]]
    plane = horizontal_cut('Strained stock', [(0, STOCK_FLOOR), *cavity, (0, RIM)], STOCK, source)
    lip = (-3.1, 0, 21.64)
    angle = atan((RIM-STOCK_FLOOR-2000/(pi*POT_R**2))/POT_R)
    angles = tip(axis, plane, cavity, lip, angle, 14, 42, approach=1, retreat=(44, 58), offset=-51)
    flow('Strained stock stream', STOCK, lip, 3.1, lambda f: levels(18, f)[1], 2.15, angles, 5)
    _saffron(pan)
    stir(pan, 18, 1.28)
    cam = camera((0, 0, 0), 90)
    for f in FRAMES:
        close = ease(f, 38, 64)
        frame_camera(cam, f, (-4*(1-close), 0, 9.84-5*close), 88-17*close, 41 if view == 'main' else 58)


def taste_stock(view):
    pan, gravy = simmer_pan(19)
    taste(gravy, lambda f: WET, SAFFRON, start=1)
    spoon = next(o for o in gravy.modifiers if o.type == 'BOOLEAN').object.parent
    path = group('Taste the broth')
    spoon.parent = path
    key(path, 44, path.location)
    key(path, 54, (0, -63, 10))
    occupied = []
    for layer in pan.children:
        if layer.name in ('Calamari', 'Shrimp'):
            turn = layer.rotation_euler.to_matrix()
            for piece in layer.children:
                x, y, _ = turn @ piece.location
                occupied.append((x, y, 1.54 if layer.name == 'Calamari' else 2.25))
    shake(pan, occupied, pepper=False, first=69, duration=5, level=WET)
    shaker = next(obj for obj in pan.children if obj.name == 'Salt shaker')
    key(shaker, 46, (45, 0, 19.39))
    key(shaker, 54, (18.3, 5.7, 18.18))
    key(shaker, 94, (18.3, 5.7, 18.18))
    key(shaker, 105, (45, 0, 19.39))
    camera((0, 0, 3.21), 65 if view == 'main' else 75, 43 if view == 'main' else 60)
