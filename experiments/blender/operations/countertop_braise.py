"""Short-cycle slow cooking or sequential, low-fill pressure cooking."""

from math import pi

from assets.appliances.countertop_cooker import (
    CUP_RADIUS,
    PRESSURE_SEAT,
    cooker,
    cooker_lid,
    liner,
)
from assets.cookware.dutch_oven import FLOOR, SEAT
from assets.ingredients.black_beans import beans
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.pork import sausage
from assets.ingredients.pork_shoulder import cube
from assets.ingredients.ribs import HALF, portion
from assets.utensils.fork import fork
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.liquids import liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.bean_stew import contents
from operations.crostini import frame_camera
from operations.load_braise import BASE, COVER, SEEDS
from operations.render_fat import strips


def _controls(pressure):
    dial, lamp = cooker(pressure=pressure)
    key(dial, 3, rot=(0, 0, 1.365))
    key(dial, 15 if pressure else 29, rot=(0, 0, -1.365))
    lamp.active_material = tint('#ff7628', [(3, '#4d5b5e'), (14 if pressure else 29, '#ff7628')])


def slow(view):
    _controls(False)
    pan = liner()
    top = contents(pan, lambda f: COVER, cooking=True)
    simmer(top, True)
    cover, _ = cooker_lid()
    # Lift the lid after cooking and check the front-left shoulder with a fork.
    piece = next(child for child in pan.children_recursive if child.name == 'Shoulder cube.001')
    tool = fork()
    for child in tool.children:
        if child.name.startswith('Tine'):
            child['insert_into'] = piece['body']
            child['insertion'] = [82, 105]
    for f in FRAMES:
        close = ease(f, 1, 21)
        lift = ease(f, 51, 65)
        clear = ease(f, 59, 77)
        key(cover, f, (-5*(1-close)-52*clear, 3*(1-close), SEAT+9*(1-close+lift)))
        enter = ease(f, 72, 83)
        pierce = ease(f, 83, 91)
        test = ease(f, 92, 102)
        key(tool, f, (-2.61+43*(1-enter), -4.53, BASE+5.25+8*(1-enter)-2.65*pierce+4*test),
            (0, -1.1, 0))
        key(piece, f, (-2.61, -4.53, BASE+4*test))
    vapour = steam(top, -6.73, 4.12, .14, 8, 2.4)
    scale_at(vapour, 56, (0,)*3)
    scale_at(vapour, 70, (1,)*3)
    camera((0, 0, 8), 70, 33 if view == 'main' else 48, 7)


def _half(index):
    pan = liner(pressure=True)
    load = group('Pressure batch', parent=pan)
    load['inside'] = pan['wall']
    cut, _ = portion('AB'[index], load, seasoned=False)
    cut.location = -1.23, 3.08, FLOOR+HALF
    for i in range(2):
        piece = cube(2*index+i, load, meat='#ba5d2f', fat='#e3a167')
        piece['body'] = piece.name
        piece.location = -1.23+(2*i-1)*2.65, -5.23, FLOOR
    if not index:
        link = sausage(load)
        link.location = 7.24, 0, FLOOR
        link.rotation_euler.z = pi/2
    for strip, col, row in strips(load, rows=2):
        strip.location = -1.23+3.4*(col-1), 3.08+(row-.5)*4.35, FLOOR+2*HALF
        strip.rotation_euler.z = pi/2
    bed = beans(load, [(-1.23+(i-2.5)*1.57, 3.08+(j-2.5)*1.02, SEEDS-BASE+FLOOR, .03*j)
                       for i in range(6) for j in range(6)])
    bed['body'] = bed.name
    level = COVER-BASE+FLOOR
    assert level-FLOOR < (PRESSURE_SEAT-FLOOR)/2
    liquid(cyl('Batch broth', (0, 0, (level+FLOOR)/2), CUP_RADIUS-.04, level-FLOOR,
               translucent('Bean stock', '#8f4931', .42), parent=pan, n=96))
    bay_leaf(load, (-1.23, 3.08, level+.09))
    return pan


def pressure(view):
    _controls(True)
    first, second = (_half(i) for i in range(2))
    cover, pin = cooker_lid(pressure=True)
    cam = camera((0, 0, 8), 60)
    for f in FRAMES:
        # The indicator sinks completely before the lid unlocks. Exchange the
        # two half-filled liners above the jacket, then run the second cycle.
        raised = 1-ease(f, 1, 10)+ease(f, 39, 45)-ease(f, 72, 79)
        away = ease(f, 41, 47)-ease(f, 66, 75)
        lock = ease(f, 10, 15)-ease(f, 34, 39)+ease(f, 79, 84)
        under = ease(f, 16, 21)-ease(f, 27, 33)+ease(f, 85, 91)-ease(f, 98, 105)
        key(cover, f, (0, 3*raised+51*away, PRESSURE_SEAT+11*raised+15*away),
            (0, 0, .84*(1-lock)))
        key(pin, f, (5.8, -5.3, 2.79+2.25*under))
        cross = ease(f, 51, 62)
        lift = ease(f, 44, 51)-ease(f, 62, 69)
        wide = ease(f, 30, 45)-ease(f, 69, 84)
        for i, pot in enumerate((first, second)):
            key(pot, f, ((54-17*wide)*(i-cross), 0, 16*lift))
        start = 1-ease(f, 1, 13)
        frame_camera(cam, f, (0, 0, 9.5+5*wide+4*start), 61+47*wide+18*start,
                     38 if view == 'main' else 51, 4)
