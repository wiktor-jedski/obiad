"""Plate paprika potatoes beside a serving of creamy pork and pepper stew."""

from math import cos, sin
from random import Random

from assets.cookware.plate import FLOOR, plate
from assets.ingredients.onion_strip import onion_strip
from assets.ingredients.pork_fillet import SEARED, fillet
from assets.ingredients.roasted_pepper import ribbon
from assets.ingredients.roots import cube
from assets.utensils.skimmer import skimmer
from core.camera import camera
from core.materials import mat
from core.motion import ease, key
from core.primitives import box, lathe
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.buttered_potatoes import GOLD
from operations.crostini import frame_camera
from operations.stew_sauce import GRAVY


def _portion(dish):
    profile = [(0, FLOOR), (7.5, FLOOR), (7.71, .74), (7.41, 1.28),
               (6.44, 1.99), (5.64, 2.37), (4.11, 2.58), (0, 2.61)]
    pool = liquid(lathe('Paprika gravy', profile, GRAVY, parent=dish, n=96))
    for p in pool.data.vertices:
        x, y, z = p.co
        p.co = -3.68+.9*x+.18*sin(y*1.72), 1.17*y+.14*cos(x*2.15), z
    for i, (x, y) in enumerate(((-4.44, 5.03), (-.58, 3.11), (-6.89, 1.39),
                                 (-2.92, -.52), (-6.28, -3.16), (-1.71, -4.74))):
        pork = fillet(dish, 1, 1, color=SEARED, index=i)
        pork['body'] = pork.name
        pork['inside'] = dish['wall']
        pork.location = x, y, FLOOR
        pork.rotation_euler.z = .44*sin(1.47*i)
    for i, (x, y, yaw) in enumerate(((-4.5, 3, 1.35), (-4.65, -1.02, .38),
                                     (-2.38, -1.14, -.34), (-4.3, -3.47, 1.33))):
        strip = ribbon(i, dish)
        strip['role'] = 'soft'
        strip.location = x, y, 2.09
        strip.rotation_euler.z = yaw
        for p in strip.data.vertices:
            p.co.x += .44*sin(i+1.41*p.co.y)
            p.co.z += .39*sin(1.01*p.co.y+i)
        onion = onion_strip(i)
        onion.parent = dish
        onion['role'] = 'soft'
        onion.location = x+.41, y+1, 2.67
        onion.rotation_euler.z = 1.57-yaw
    for x in (-5.85, -1.58):
        steam(dish, x, 3.48, 3.18, 5.62, x)


def _spoonful(dish, spoon, i, start):
    y = (1-i)*4.76
    x = 5.63+.55*sin(i*1.98)
    rng = Random(21+i)
    batch = []
    for j in range(6):
        piece = cube(dish)
        piece['body'] = piece.name
        piece['inside'] = dish['wall']
        piece.children[0].active_material = mat((GOLD, '#ffd679', '#ffdf8a')[j%3])
        for k in range(4):
            box('Paprika', (rng.uniform(-.6, .6), rng.uniform(-.6, .6), 1.837), (.21, .22, .08),
                '#c7491a', .034, piece, (0, 0, k*.66))
        batch.append(piece)
    for f in range(start, start+32):
        arrive = ease(f, start, start+12)
        slide = ease(f, start+13, start+23)
        clear = ease(f, start+22, start+31)
        rise = 1-arrive
        dx = (5.8 if i == 0 else 31)*rise
        z = FLOOR+1.79+7*rise
        key(spoon, f, (x+dx+7.86*slide+24*clear, y, z+7*clear))
        for j, piece in enumerate(batch):
            drop = ease(f, start+18+2*(j%3), start+23+2*(j%3))
            a = (j%3-1)*(1.96+.39*drop)
            b = (j//3-.5)*(1.96+.33*drop)
            key(piece, f, (x+dx+a, y+b, z-1.79*drop), (0, 0, drop*.16*sin(1.95*j+i)))


def serve_stew(view):
    dish = plate(glaze='#bfdfd6')
    _portion(dish)
    spoon = skimmer()
    for i in range(3):
        _spoonful(dish, spoon, i, 1+32*i)
    cam = camera((0, 0, 0), 51)
    for f in FRAMES:
        t = ease(f, 86, 105)
        frame_camera(cam, f, (5*(1-t), 0, 3.97-2.67*t), 52-13*t,
                     44 if view == 'main' else 57, 8)
