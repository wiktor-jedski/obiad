"""Cook chopped sauerkraut in a lift-out sieve. Rest on a drip plate before squeezing."""

from math import atan, cos, pi, sin

import bpy

from assets.appliances.hob import Heat, hob
from assets.containers.measuring_jug import DEPTH, RADIUS, measuring_jug
from assets.cookware.basket import basket
from assets.cookware.plate import FLOOR, plate
from assets.cookware.pot import POT_FLOOR, STOCK_FLOOR, stockpot
from assets.ingredients.allspice import berry
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.sauerkraut import colors, heap
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.leaf_water import runoff
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.covered_grain import _cover
from operations.crostini import frame_camera
from operations.pea_stock import _cover as remove_lid
from operations.pour import flow, tip
from operations.slide import slide
from operations.stir_fry import feed_board

GRID = STOCK_FLOOR+.58
REST = STOCK_FLOOR-POT_FLOOR
LEVEL = STOCK_FLOOR+1250/(pi*8.96**2)
HEIGHT = 4.93
COOL_X = 29


def _insert():
    insert = basket()
    # Fold the two hinged grips inward so the sieve fits below the glass dome.
    for handle in insert.children:
        if handle.name.startswith(('Lift handle', 'Insulated grip')):
            sign = 1 if handle.data.splines[0].points[0].co.x > 0 else -1
            pivot = group('Grip hinge', (sign*8.62, 0, 5.55), insert)
            handle.parent = pivot
            handle.location = -pivot.location
            pivot.rotation_euler.y = -.42*sign
    return insert


def _sites():
    return sorted((3.17*(col-row*.5), 2.746*row) for row in range(-2, 3) for col in range(-2, 3)
                  if abs(col-row) <= 2)


def _fill(parent, *, adding=False, cooking=False, squeeze=False):
    palette = colors(not adding, cooking)
    board = feed_board(None, 10, 35, travel=11.6) if adding else None
    if adding:
        # Clear the jug's approach lane when the unloaded board retreats.
        carrier = bpy.data.objects['Maple board']
        for f, (lip, tilt) in board.items():
            if f > 36:
                lip.y -= 32*ease(f, 36, 47)
                key(carrier, f, lip, (0, -tilt, 0))
    for i, (x, y) in enumerate(_sites()):
        obj = heap(parent, radius=2.06, height=HEIGHT, seed=70+i, palette=palette)
        yaw = i*1.81
        if adding:
            row, col = divmod(i, 4)
            slide(obj, board, 10+6*row+col%2, 1.94+2.55*row, (col-1.5)*2.5, 0, 0,
                  (x, y, GRID), yaw, 2.07)
        else:
            obj.location = x, y, 0
            obj.rotation_euler.z = yaw
            if cooking:
                scale_at(obj, 25, (1, 1, 1))
            scale_at(obj, 100 if cooking else 1, (1, 1, .91))
            if squeeze:
                _compress(obj, i, x, y)
    _spices(parent, adding, cooking, squeeze)


def _spices(parent, adding, cooking, squeeze):
    sites = ((-3.1, 2.86, .51), (2.91, -2.72, -.83), (-3.19, -.46, 0), (3.17, .17, 0), (.17, .07, 0))
    for i, (x, y, a) in enumerate(sites):
        obj = bay_leaf(parent) if i < 2 else berry(parent)
        start = 32+3*i
        for f in FRAMES:
            fall = min(1., (max(0., f-start)/16)**2) if adding else 1
            settle = .09*(ease(f, 25, 100) if cooking else int(not adding))
            height = HEIGHT*(1-settle)-.07
            if squeeze:
                height *= 1-.34*_pressure(f, x)
            key(obj, f, (x, y, height+(GRID if adding else 0)+65*(1-fall)),
                (.53*(1-fall), .26*(1-fall), a+.7*(1-fall)))


def _water(pan, level):
    fluid = liquid(cyl('Cabbage stock', (0, 0, 0), 8.96, 1,
                       translucent('Light brine', '#abcaae', .46), parent=pan, n=96))
    top = group('Water line', parent=pan)
    for f in FRAMES:
        h = level(f)
        key(fluid, f, (0, 0, (h+STOCK_FLOOR)/2))
        scale_at(fluid, f, (1, 1, h-STOCK_FLOOR))
        key(top, f, (0, 0, h))
    return top


def load_kraut(view):
    pan = stockpot(0)
    insert = _insert()
    insert.location.z = GRID
    _fill(pan, adding=True)

    def level(f):
        return STOCK_FLOOR+(LEVEL-STOCK_FLOOR)*ease(f, 69, 98)

    _water(pan, level)
    # Next size of measuring jug; .75 litre below its low lip at first flow.
    jug = measuring_jug()
    size = 1.24
    jug.scale = (size,)*3
    radius, depth = RADIUS*size, DEPTH*size
    profile = [(radius, -depth), (radius, 0)]
    plane = horizontal_cut('Jug water', [(0, -DEPTH), (RADIUS, -DEPTH), (RADIUS, 0), (0, 0)], WATER, jug)
    contact = atan((depth-750/(pi*radius**2))/radius)
    lip = (3.26, -.86, 19.63)
    angles = tip(jug, plane, profile, lip, contact, 64, 93, approach=49, retreat=(98, 105), offset=35)
    flow('Water jet', WATER, lip, -3.1, lambda f: max(level(f), GRID+HEIGHT-.09), 1.32, angles, 5,
         highlight='#b0e6f4')
    camera((5.56, 0, 4.72), 49, 56 if view == 'main' else 68, 4)


def simmer_kraut(view):
    pan = stockpot(0)
    hob(pan, Heat.TO_LOW)
    insert = _insert()
    insert.location.z = GRID
    _fill(insert, cooking=True)
    surface = _water(pan, lambda f: LEVEL-.32*ease(f, 40, 105))
    simmer(surface, gentle=True)
    _cover(pan, placing=True)
    camera((4.8, 0, 2), 42.8, 61 if view == 'main' else 72, 4)


def drain_kraut(view):
    pan = stockpot(0)
    plate(COOL_X).location.z = REST
    insert = _insert()
    _fill(insert)
    _water(pan, lambda f: LEVEL-.32-1.89*ease(f, 33, 43))
    remove_lid(False)
    path = {}
    cam = camera((0, 0, 0), 43)
    for f in FRAMES:
        lift = ease(f, 25, 48)
        carry, lower = ease(f, 59, 77), ease(f, 76, 91)
        x = COOL_X*carry
        z = GRID+(10.95-GRID)*lift-(10.95-REST-FLOOR-.24)*lower
        key(insert, f, (x, 0, z))
        path[f] = z
        frame_camera(cam, f, (x, 0, 3+5*lift-10.74*lower), 42+14*lift-16*lower,
                     (61 if view == 'main' else 72)-23*lift+9*lower)
    for i in range(8):
        edge = {f: (5.66*cos(i*2.39), 5.66*sin(i*2.39), z-.21) for f, z in path.items()}
        runoff(edge, 37+i, 60-i%3)
    for i in range(3):
        curl = steam(insert, 4.15*(i-1), 2.41, 4.23, 8.45, i*1.68)
        for f, size in ((15, 0), (27, 1), (64, 1), (101, 0)):
            scale_at(curl, f, (size,)*3)


def _pressure(f, x):
    start = 6+3*(x+6.34)
    return ease(f, start, start+17)-.26*ease(f, start+18, start+25)+.41*ease(f, start+26, start+42)-.15*ease(f, start+43, start+56)


def _compress(obj, i, x, y):
    obj.shape_key_add(name='Cooled')
    shape = obj.shape_key_add(name='Wring')
    for vertex in shape.data:
        vx, vy, z = vertex.co
        pull = .26+.095*sin(z*4+i)
        twist = .172*z
        vertex.co = ((vx*cos(twist)-vy*sin(twist))*(1-pull),
                     (vy*cos(twist)+vx*sin(twist))*(1-pull), z*.66)
    for f in FRAMES:
        shape.value = _pressure(f, x)/1.15
        shape.keyframe_insert('value', frame=f)
        key(obj, f, (x*(1-.12*shape.value), y*(1-.12*shape.value), 0))


def wring(view):
    dish = plate()
    insert = _insert()
    drips = liquid(cyl('Squeezed brine', (0, 0, FLOOR+.055), 7.42, .11,
                       translucent('Retained water', '#97bfc4', .68), .03, dish))
    path = {}
    for f in FRAMES:
        z = FLOOR+.24+7.61*ease(f, 1, 13)
        path[f] = z
        key(insert, f, (0, 0, z))
        fill = ease(f, 18, 88)**.5
        scale_at(drips, f, (fill, fill, 1))
    _fill(insert, squeeze=True)
    for i, (x, y) in enumerate(_sites()[::2]):
        start = round(12+2.55*(x+6.34))
        for offset in (0, 27):
            edge = {f: (x*.91, y*.91, z-.23) for f, z in path.items()}
            runoff(edge, start+offset, start+offset+20-i%4)
    camera((0, 0, 7.17), 38, 22 if view == 'main' else 41, 5)
