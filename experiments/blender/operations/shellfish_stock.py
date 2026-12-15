"""Make, reduce and strain stock in a large pot with a lift-out solids basket."""

from math import atan, cos, pi, sin, tau

from assets.appliances.hob import Heat
from assets.cookware.boiling_kettle import (
    INTERIOR,
    MESH_Z,
    RADIUS,
    RIM,
    kettle,
    stock_basket,
)
from assets.cookware.pot import POT_FLOOR, STOCK_FLOOR, stockpot
from assets.cookware.pot import RIM as CLEAN_RIM
from assets.cookware.strainer import strainer
from assets.ingredients.crustaceans import crab, shrimp_head
from assets.ingredients.garlic import clove
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.stock_onion import onion_wedge
from assets.utensils.ladle import DEPTH, LIP_RADIUS, ladle
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.palette import STEEL, WATER
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.boil import rolling_boil
from effects.liquids import horizontal_cut, liquid, set_level
from effects.simmer import ripple
from effects.steam import steam
from operations.pour import flow, tip
from operations.preheat import skillet_hob

STOCK = '#ee9c3e'
AREA = pi*RADIUS**2
FULL = POT_FLOOR+4000/AREA
REDUCED = POT_FLOOR+2000/AREA
BUOYANCY = 1.41


def _ingredients(basket):
    # Footprints in the insert: two central press lanes, with each pair of
    # onion wedges sharing a flat cut face in an outer ring of aromatics.
    yield crab(), -3.72, 0, 0, 2.92, 0
    for i in range(3):
        yield shrimp_head(), 3.64, (i-1)*3.2, 0, 2.06, 1
    for i in range(6):
        a = i*tau/6
        for lower in (True, False):
            wedge = onion_wedge(-1 if lower else 1)
            wedge.rotation_euler.x = pi if lower else 0
            yield wedge, 9.5*cos(a), 9.5*sin(a), a-pi/2, 3.42, 2 if lower else 3
    for i in range(6):
        a = (i+.5)*tau/6
        leaf = i == 4
        obj = bay_leaf(basket) if leaf else clove()
        r = 10.42 if leaf else 11.03
        yield obj, r*cos(a), r*sin(a), a, .12 if leaf else 1.53, 5 if leaf else 4


def _linear_press(obj):
    # Independent Bézier tangents let the cup pass through a shell between contact keys.
    height = obj.animation_data.action.fcurve_ensure_for_datablock(obj, 'location', index=2)
    for point in height.keyframe_points:
        point.interpolation = 'LINEAR'


def _solids(basket, level, *, loading=False, press=None, lifting=False):
    for i, (obj, x, y, a, height, lane) in enumerate(_ingredients(basket)):
        obj.parent = basket
        obj['body'] = obj.name
        obj.rotation_euler.z = a
        start = (1, 21+4*(i-1), 37+i, 52+i, 63+i, 91)[lane]
        if loading:
            ripples = group('Impact', (0, 0, level(start+9)))
            ripple(ripples, (x, y), start+9, 2.5 if lane < 2 else 1.45)
        for f in FRAMES:
            h = level(f)
            if lane < 2:
                z = h-height+.89
                if press:
                    z = max(MESH_Z, min(z, press(f, lane)-height, press(f, 1-lane)-height+.27))
            elif lane < 4:
                z = max(MESH_Z+height, h-2.13)
            else:
                z = h-height*.51
            if loading:
                z += ((21 if not lane else 57+4*lane)-z)*(1-ease(f, start-7, start+11))
            if lifting:
                z = max(MESH_Z+(.04 if lane == 5 else 0), z-9*ease(f, 4, 17))
                if lane in (2, 3):
                    z = MESH_Z+height
            key(obj, f, (x, y, z))
        if press and lane < 2:
            _linear_press(obj)


def _broth(pot, level, color):
    fluid = liquid(cyl('Seafood stock', (0, 0, 0), 13.97, 1, color, parent=pot, n=96))
    surface = group('Broth level', parent=pot)
    for f in FRAMES:
        h = level(f)
        key(fluid, f, (0, 0, (h+POT_FLOOR)/2))
        scale_at(fluid, f, (1, 1, h-POT_FLOOR))
        key(surface, f, (0, 0, h))
    return fluid, surface


def make_stock(view):
    pot = kettle()
    basket = stock_basket()

    def level(f):
        return FULL+BUOYANCY*ease(f, 9, 93)

    _broth(pot, level, translucent('Clear water', WATER, .54))
    _solids(basket, level, loading=True)
    camera((0, 0, 10.8), 60, 41 if view == 'main' else 57)


def reduce_stock(view):
    pot = kettle()
    skillet_hob(pot, Heat.MEDIUM)
    basket = stock_basket()

    def level(f):
        return FULL+BUOYANCY-(FULL-REDUCED)*ease(f, 8, 99)

    def press(f, lane):
        offset = 48*lane
        down = ease(f, offset+3, offset+22)-ease(f, offset+41, offset+54)
        # Follow the falling stock until the shell reaches the basket. Do not scoop.
        bottom = max(MESH_Z+(2.92 if not lane else 2.06), level(f)+LIP_RADIUS+.2-DEPTH)
        return bottom+(14.5-bottom)*(1-down)

    color = tint(WATER, [(1, WATER), (49, '#eab95d'), (94, STOCK)])
    color.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .68
    stock, surface = _broth(pot, level, color)
    _solids(basket, level, press=press)
    perimeter = group('Perimeter boil', parent=surface)
    perimeter.scale = (1.5, 1.5, 1)
    rolling_boil(perimeter, 3, 104, color='#ffdf95')
    for x in (-7.23, .42, 6.27):
        steam(surface, x, 6.53, .2, 9.16, x)
    spoon = ladle(stock)
    spoon.name = 'Pressing ladle'
    for f in FRAMES:
        t = ease(f, 52, 60)
        key(spoon, f, (-3.27+6.91*t, 0, min(press(f, 0), press(f, 1))+DEPTH),
            (0, 0, pi*(1-t)))
    _linear_press(spoon)
    camera((0, 0, 8.3), 54 if view == 'main' else 57, 48 if view == 'main' else 62)


def strain_stock(view):
    pot = kettle()
    basin = stockpot(25)
    basin.rotation_euler.z = pi/2
    basket = stock_basket()
    _solids(basket, lambda f: REDUCED+BUOYANCY, lifting=True)
    for f in FRAMES:
        key(basket, f, (-65*ease(f, 22, 43), 0, 14*ease(f, 3, 22)))
    sieve = strainer(STEEL)
    sieve.location = (25, 0, CLEAN_RIM+1.6)
    profile = [(0, POT_FLOOR), *INTERIOR, (0, RIM)]
    plane = horizontal_cut('Reduced stock', profile, STOCK, pot)
    start, end = 50, 84
    lip = (21.5, 0, 23.8)
    angle = atan((RIM-REDUCED)/RADIUS)
    angles = tip(pot, plane, INTERIOR, lip, angle, start, end, approach=42, retreat=(88, 104), offset=-7.5)
    # The source rests on the work surface as the loose solids clear the broth.
    for f in range(1, 43):
        rise = (lip[2]-RIM)*ease(f, 32, 42)
        key(pot, f, (0, 0, rise))
        set_level(plane, f, rise+REDUCED+BUOYANCY*(1-ease(f, 3, 17)))
    flow('Stock stream', STOCK, lip, 3.5, lambda f: sieve.location.z, 1.79, angles, 5, ripples=False)

    def clean_level(f):
        return STOCK_FLOOR+2000/(pi*9**2)*ease(f, start+10, end+10)

    cleared = liquid(cyl('Strained broth', (0, 0, 0), 8.96, 1, STOCK, parent=basin, n=96))
    for f in FRAMES:
        height = clean_level(f)-STOCK_FLOOR
        scale_at(cleared, f, (1, 1, height))
        key(cleared, f, (0, 0, STOCK_FLOOR+height/2))
        key(sieve, f, (25+39*ease(f, 93, 105), 0, CLEAN_RIM+1.6+4*ease(f, 91, 100)))
    flow('Filtered stock', STOCK, (25, 0, CLEAN_RIM+1.6), .38, clean_level, 1.04,
         {k+5: pi/2 for k in angles}, 5)
    cam = camera((9, 0, 18.5), 104, 34 if view == 'main' else 48)
    key(cam, 90, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=90)
    cam.location.x += 16
    cam.location.z -= 18.5
    key(cam, 105, cam.location)
    cam.data.ortho_scale = 48
    cam.data.keyframe_insert('ortho_scale', frame=105)
    for f in range(89, 106):
        leave = ease(f, 88, 104)
        a = pi/2*(1-leave)
        key(pot, f, (lip[0]-43.5*leave-RADIUS*cos(a)-RIM*sin(a), 0,
                     lip[2]+RADIUS*sin(a)-RIM*cos(a)))
