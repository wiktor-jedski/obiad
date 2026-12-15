"""Keep the same pan, cuts and stir trajectories from chicken through the last sauté."""

from math import cos, floor, sin, sqrt, tau
from random import Random

import bpy
from mathutils import Vector

from assets.appliances.hob import Heat
from assets.cookware.batter_bowl import FLOOR as BOWL_FLOOR
from assets.cookware.batter_bowl import batter_bowl
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.curry_chicken import BROWNED, COATED, coat, cube
from assets.ingredients.curry_vegetables import linked, peas, peppers
from assets.ingredients.dice import onion_dice
from assets.ingredients.root_shreds import shreds
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.primitives import ball, group
from effects.frying import pan_steam, sizzle
from operations.chicken_bowl import MEAT, ONION, bowl_site
from operations.preheat import heat_skillet, skillet_hob
from operations.skillet_spill import spill
from operations.slide import slide
from operations.stir_fry import feed_board, sweep

PEPPERS = 28
CARROT = 36
PEAS = 480
PEA_RADIUS = .43
VEG = PEPPERS+CARROT


class _Scatter:
    """Keep only nearby neighbours in each spacing or support test."""

    def __init__(self, spacing):
        self.spacing = spacing
        self.points = []
        self.cells = {}

    def _cell(self, x, y):
        return floor(x/self.spacing), floor(y/self.spacing)

    def add(self, p):
        self.cells.setdefault(self._cell(p[0], p[1]), []).append(p)
        self.points.append(p)

    def near(self, x, y):
        a, b = self._cell(x, y)
        for i in range(a-1, a+2):
            for j in range(b-1, b+2):
                yield from self.cells.get((i, j), ())


def _spots(count, radius):
    rng = Random(3400+count)
    sites = _Scatter(1.37*radius/sqrt(count))
    for _ in range(60*count):
        a = rng.uniform(0, 6.283)
        r = radius*sqrt(rng.random())
        p = Vector((r*cos(a), r*sin(a), FLOOR))
        if all((q-p).length >= sites.spacing for q in sites.near(p.x, p.y)):
            sites.add(p)
            if len(sites.points) == count:
                return sites.points
    raise ValueError('Insufficient pan area for sauté')


def _stir(pos, t, *, rolling=False):
    r = pos.xy.length
    a = (3.8-.011*r if rolling else 4.72-.116*r)*t
    x, y = pos.xy
    return Vector((x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), pos.z)), a


def _cook(pan, pieces, spots, start, *, cooking):
    if cooking:
        sweep(pan, start, 96, 4.52)
        paddle = next(o for o in pan.children if o.name.startswith('Wooden turner'))
        key(paddle, start-20, (0, 40, 43))
        sizzle(pan, 22, 105, FLOOR+.13)
    for i, (piece, pos) in enumerate(zip(pieces, spots, strict=True)):
        rolling = piece.get('rolls', False)
        for f in range(start, 102, 2) if cooking else (101,):
            u = ease(f, start, 98)
            point, a = _stir(pos, u, rolling=rolling)
            yaw = .57*sin(i*1.72)+a+.38*sin(i*3.47)*u
            if cooking:
                key(piece, f, point, (0, 0, yaw))
            else:
                piece.location = point
                piece.rotation_euler.z = yaw


def _station(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    hot_oil(pan)
    pan_steam(pan, warming=False)
    camera((3, 5, 6), 69, 46 if view == 'main' else 54, 25)
    return pan


def _batch(name, pan):
    batch = group(name, parent=pan)
    batch['role'] = 'soft'
    return batch


def _pour_bowl(pieces, spots, *, travel=0):
    spill(batter_bowl(), pieces, spots, (22, 0, 8), (3.4, 0, 10.1), 17, 47, travel=travel)


def chicken(pan=None, *, fry=False):
    parts = _batch('Chicken in curry', pan)
    colors = coat(COATED, BROWNED, 45, 98) if fry else BROWNED
    onion = tint('#d79643', [(44, '#ffe2a6'), (96, '#d79643')]) if fry else '#d79643'
    pieces = []
    for i in range(MEAT+ONION):
        piece = cube(parts, i, colors) if i < MEAT else onion_dice(parts, pulp=onion, peel='#ba7631')
        x, y, z = bowl_site(i)
        if i >= MEAT:
            z += .47-(1.96 if i%2 else .21)
            x, y = -x, -y
        elif i >= 30 and i%2:
            z += .75
        piece.location = (x*cos(4.6)-y*sin(4.6), x*sin(4.6)+y*cos(4.6), z)
        piece.rotation_euler.z = .39*sin(i*1.72)
        pieces.append(piece)
    spots = _spots(len(pieces), 13.23)
    indices = sorted(range(len(pieces)), key=lambda i: pieces[i].location.x)
    for i, pos in zip(indices, sorted(spots, key=lambda p: p.x), strict=True):
        spots[i] = pos
        if i >= MEAT:
            pos.z += .56
    if fry:
        _pour_bowl(pieces, spots)
    _cook(pan, pieces, spots, 57, cooking=fry)
    return pieces


def fry_chicken(view):
    chicken(_station(view), fry=True)


def fond(pan):
    marks = _batch('Baked-on curry traces', pan)
    for i in range(24):
        r = 9+4.3*sin(7*i)
        ball('Browned traces', (r*cos(i), r*sin(i), FLOOR+.012), (.52, .22, .024),
             '#73381d', marks, (0, 0, 2.4*i))


def more_oil(view):
    heat_skillet(view, heat=Heat.MEDIUM)
    fond(bpy.data.objects['Frying pan'])


def _parcels(template, count, parent):
    template.parent = parent
    return [template]+[linked(template, parent) for _ in range(count-1)]


def _fill_bowl(green):
    """Settle each pea against the floor or the loose peas below it."""
    rng = Random(3416)
    settled = _Scatter(.9)
    base = BOWL_FLOOR+PEA_RADIUS
    for _ in green:
        # Try several drops and keep the lowest to avoid narrow towers.
        height = float('inf')
        for _ in range(12):
            a, r = rng.uniform(0, tau), 7.08*sqrt(rng.random())
            x, y = r*cos(a), r*sin(a)
            z = base
            for px, py, pz in settled.near(x, y):
                rise = settled.spacing**2-(px-x)**2-(py-y)**2
                if rise > 0:
                    z = max(z, pz+sqrt(rise))
            if z < height:
                height = z
                resting = (x, y, z)
            if z == base:
                break
        settled.add(resting)
    for seed, point in zip(green, sorted(settled.points), strict=True):
        seed.location = point


def vegetables(pan=None, *, fry=False, frozen=False):
    cuts = _batch('Softening vegetables', pan)
    pieces = _parcels(peppers(fry=fry), PEPPERS, cuts)
    pieces.extend(shreds(cuts, seed=i) for i in range(CARROT))
    positions = _spots(VEG, 13.14)
    if fry:
        board = feed_board(pan, 12, 42, travel=11.4)
        order = sorted(range(VEG), key=lambda i: positions[i].x)
        for n, i in enumerate(order):
            row, col = divmod(n, 5)
            dx, dy = 1.55+(row//2)*1.91, (col-2)*2.02
            slide(pieces[i], board, 12+row*2+col%2, dx, dy, .43*(row%2), 0,
                  positions[i], .57*sin(i*1.72), 1.43)
    _cook(pan, pieces, positions, 53, cooking=fry)
    if fry:
        return pieces
    green = peas(cuts, PEAS, thaw=frozen)
    # Let loose peas roll past the cuts. Scatter about the middle of the
    # sweep so the radial shear does not leave strings of peas at the end.
    pea_sites = []
    for point in _spots(PEAS, 14.48):
        site, _ = _stir(point, -.5, rolling=True)
        # The peas sit in the thin film of oil above the skillet floor.
        site.z += PEA_RADIUS+.05
        pea_sites.append(site)
    pea_sites.sort(key=lambda p: p.x)
    if frozen:
        _fill_bowl(green)
        _pour_bowl(green, pea_sites, travel=10.6)
    positions = [part.location.copy() for part in pieces]
    pieces.extend(green)
    _cook(pan, pieces, positions+pea_sites, 58, cooking=frozen)
    return pieces


def fry_vegetables(view, *, frozen=False):
    pan = _station(view)
    fond(pan)
    vegetables(pan, fry=not frozen, frozen=frozen)
