"""Swish floating leaves as the sink empties and fills with fresh water twice."""

from math import cos, sin, tau

from assets.containers.food_box import BASIN, FLOOR, container
from assets.fixtures.drain import drain
from assets.fixtures.faucet import faucet
from assets.ingredients.cabbage import tissue_material
from assets.ingredients.lettuce import COUNT, lettuce
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import arc, ball, tube
from core.timing import FRAMES
from effects.liquids import liquid
from effects.rinse_water import tap_jet
from effects.tray_water import pool


def _depth(f):
    return .08+4.71*(1-ease(f, 9, 24)+ease(f, 27, 44)-ease(f, 49, 64)+ease(f, 67, 84))


def wash_lettuce(view):
    basin = container(BASIN, (2.9, 0, -7.47))
    outlet = drain((9.6, -7.8, FLOOR+.32))
    outlet.parent = basin
    water = pool(basin, BASIN, 'Wash water', translucent('Fresh water', WATER, .36), 1)
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for first in (20, 60):
        for f, angle in ((first-3, .31), (first+2, .99), (first+15, .99), (first+20, .31)):
            key(lever, f, rot=(0, angle, 0))
        tap_jet(translucent('Tap water', WATER, .73), lambda f: -7.06+_depth(f), first, first+18)
    material = tissue_material()
    for i in range(COUNT):
        leaf = lettuce(basin, material, i)
        for f in FRAMES:
            a = i*tau/COUNT+.63*sin(f*.134+i*.27)
            r = 5.34+1.18*sin(.22*f+i)
            z = FLOOR+.87+.29*(i%3)+(.55+.16*sin(.26*f+i))*_depth(f)
            rocking = .038+.02*_depth(f)
            key(leaf, f, (r*cos(a), r*sin(a), z), (rocking*sin(i+f*.23), -rocking*cos(i+f*.26), a+.19))
    for i in range(22):
        grain = ball('Washed grit', (0, 0, 0), (.137, .102, .097), '#804626', basin)
        grain['role'], grain['body'] = 'particle', grain.name
        end = (22 if i < 12 else 62)+i%4
        a = i*tau/12
        for f in range(end-20, end+2):
            drift = ease(f, end-18, end)
            x = (1-drift)*(-3+8*cos(2*i+f*.06))+drift*(9.6+2.76*cos(a))
            y = (1-drift)*(6*sin(i+f*.08))+drift*(-7.8+2.76*sin(a))
            key(grain, f, (x, y, FLOOR+.49+.52*_depth(f)))
            scale_at(grain, f, (1-ease(f, end-1, end+1),)*3)
    for i in range(6):
        glint = liquid(tube('Wash ripple', arc(1.3+i*.55, i, i+2.6, 0), .068, '#acf5ef', basin))
        for f in FRAMES:
            t = (f+i*2)%12/12
            x, y = (-2.9, .36) if _depth(f+1) > _depth(f) else (9.6, -7.8)
            key(glint, f, (x, y, FLOOR+_depth(f)), (0, 0, f*.23))
            scale_at(glint, f, (1+t*.47, 1+t*.47, 1) if abs(_depth(f+1)-_depth(f)) > .015 else (0,)*3)
    for f in FRAMES:
        scale_at(water, f, (1, 1, _depth(f)))
    camera((2.9, 0, -1.11), 51 if view == 'main' else 55, 39 if view == 'main' else 55, 2)
