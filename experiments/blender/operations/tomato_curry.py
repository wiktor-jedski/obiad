"""Fold fresh cuts, the reserved juice and seasonings into a thickening pan sauce."""

from math import atan, pi

from assets.containers.tin import HEIGHT, INSIDE, RADIUS, tin
from assets.ingredients import chile_rings, coriander, plum_tomato
from core.materials import tint
from core.motion import ease, key, scale_at
from core.palette import SOUR_CREAM
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer, swirl
from operations.curry import PASTE, PASTE_Z, STIR, tikka_batch
from operations.pour import flow, tip
from operations.slide import slide
from operations.spice_mix import add_spoonful, pour_tablespoon, small_pour
from operations.stir_fry import aromatics, feed_board, fry_station, stir_layer, sweep

RED, CREAMY = '#bb2f11', '#e76b28'
RED_LEVEL, FINISH = 2.07, 2.24
TOMATOES = [(-12.2, -1.48), (-12.5, 2.33), (-8.82, 8.67),
            (-8.2, -9.32), (-1.91, 2.54), (-7.15, 11.83)]
CHILES = [(.06, -5.34), (3.14, -.04), (6.19, 4.12),
          (6.36, -8.97), (10.56, -3.48), (12.27, 1.53)]


def _juice_level(f):
    return PASTE_Z+1.81*ease(f, 35, 54)-.57*ease(f, 75, 104)


def _cream_level(f):
    return RED_LEVEL+(FINISH-RED_LEVEL)*ease(f, 20, 42)


def _juice(level):
    can = tin(plum_tomato.JUICE)
    plane = horizontal_cut('Reserved juice', [(0, .22), *INSIDE, (0, HEIGHT)], plum_tomato.JUICE, can)
    lip = (-5.42, -4.46, 15.63)
    contact = atan((HEIGHT-plum_tomato.LEVEL)/RADIUS)
    angles = tip(can, plane, INSIDE, lip, contact, 30, 49, approach=16, retreat=(50, 64), offset=-42)
    flow('Tomato juice stream', plum_tomato.JUICE, lip, 2.61, level, 1.32, angles, 5,
         highlight='#ff9471')


def _vegetables(parent, *, adding):
    if adding:
        poses = feed_board(parent.parent, 11, 34, travel=13.5, height=15.06)
    for i, (x, y) in enumerate(TOMATOES+CHILES):
        col, row = divmod(i, 3)
        chile = i >= len(TOMATOES)
        if chile:
            index = i-3
            piece = group('Chile ring', parent=parent)
            ring = chile_rings.chile_ring(index, piece)
            ring.rotation_euler.x = -pi/2
            ring.location.y = -sum(chile_rings.RADII[index:index+2])/2
            height, clearance = chile_rings.PITCH/2, 1.38
            along = 8.31+(col-2)*3.27
        else:
            piece = plum_tomato.plum_piece(1+i%3, 1, parent)
            height, clearance = .01, 2.79
            along = .53+3.46*col
        angle = .18*(row-1)
        if adding:
            release = 11+7*col+row
            loc = (x, y, .88+height)
            slide(piece, poses, release, along, 3.64*(row-1), height, 0, loc, angle, clearance)
            for f in range(release+11, 106):
                level = max(.88, _juice_level(f)-.36) if chile else .88
                key(piece, f, (x, y, level+height))
        else:
            piece.location = x, y, (RED_LEVEL-.36 if chile else .88)+height
            piece.rotation_euler.z = angle


def _sauce(pan, level, color, *, adding):
    sauce = liquid(cyl('Masala sauce', (0, 0, 0), 1, 1, color, .09, pan, n=96))
    bubbles = group('Sauce surface', parent=pan)
    simmer(group('Gentle simmer', (4.72, -6.31, 0), bubbles), gentle=False)
    for a, length in ((1.24, .33), (2.46, .74), (3.76, .25), (5.74, .36)):
        liquid(tube('Sauce glint', arc(13.71, a, a+length, .036), .087, '#ffb558', bubbles))
    for f in FRAMES:
        z = level(f)
        spread = ease(f, 35, 54) if adding else 1
        radius = 13.82+1.52*spread
        key(sauce, f, (0, 0, (z+.56)/2))
        scale_at(sauce, f, (radius, radius, z-.56))
        key(bubbles, f, (0, 0, .59+(z-.59)*ease(f, 53, 65) if adding else z))


def simmer_tomatoes(view):
    pan = fry_station(view)
    aromatics(pan).rotation_euler.z = 4.13+STIR
    tikka_batch(pan)
    layer = group('Tomato and chile', parent=pan)
    layer['inside'] = pan['wall']
    _vegetables(layer, adding=True)
    _juice(_juice_level)
    pour_tablespoon('Malt vinegar', '#cb8220', (5.31, 5.53, 10.37), _juice_level, 51, 65)
    add_spoonful(layer, 'Tomato paste', '#851610', 2.04, -.61, 69, _juice_level(78), 102)
    color = tint(RED, [(34, PASTE), (55, '#e34b24'), (104, RED)])
    _sauce(pan, _juice_level, color, adding=True)


def _chopped_herbs(layer):
    poses = feed_board(layer.parent, 46, 61, height=15.23, approach=33)
    spots = [(-10.31, -6.94), (-10.07, .16), (-9.16, 5.53),
             (1.23, -12.06), (3.91, -2.34), (4.18, 12.95)]
    for i, (x, y) in enumerate(spots):
        col, row = divmod(i, 3)
        leaf = coriander.coriander(i, layer)
        slide(leaf, poses, 48+9*col+row, 2.02+4.41*col, (row-1)*3.43, .012, 0,
              (x, y, FINISH-.02), .3*(row-1), 1.94)


def cream_curry(view):
    pan = fry_station(view)
    layer = group('Stirred curry', parent=pan)
    layer['wall'] = layer['inside'] = pan['wall']
    tikka_batch(layer)
    _vegetables(layer, adding=False)
    small_pour('Single cream', SOUR_CREAM, (-3.74, 1, 11.98), _cream_level, 15, 37, height=2.11)
    ribbons = group('Folding cream', parent=layer)
    ribbons.scale = (1.65, 1.65, 1)
    for index in range(3):
        swirl(ribbons, index)
    for f in FRAMES:
        key(ribbons, f, (2.51, 1.71, _cream_level(f)))
    add_spoonful(layer, 'Garam masala', '#87451b', 1.29, 1.11, 36, FINISH, 82, powder=True)
    _chopped_herbs(layer)
    stir_layer(layer, 71, 95, 3.67)
    sweep(pan, 71, 95, 3.67, angle=STIR, depth=1.37)
    color = tint(CREAMY, [(59, RED), (96, CREAMY)])
    _sauce(pan, _cream_level, color, adding=False)
