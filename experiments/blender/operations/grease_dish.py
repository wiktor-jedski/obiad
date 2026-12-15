"""Wipe butter into rectangular bakeware and rub crushed garlic into the film."""

from math import cos, sin
from random import Random

from assets.cookware.gratin_dish import FLOOR, gratin_dish
from assets.ingredients.butter import pat
from assets.ingredients.garlic import crushed
from assets.utensils.spoons import OUTSIDE, tasting_spoon
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES


def _position(f):
    x, y = -8.45, 6
    for i in range(4):
        start = 10+22*i
        x += (-1)**i*16.9*ease(f, start, start+17)
        if i < 3:
            y -= 4*ease(f, start+17, start+22)
    return x, y


def _film(dish, animate):
    fat = finish('Thin butter film', '#efbe53', .26)
    rng = Random(727)
    smear = group('Greased interior', parent=dish)
    smear['role'] = 'soft'
    for i in range(4):
        direction = (-1)**i
        # Narrow streaks left in the direction of each wipe.
        for j in range(9):
            y = 6-4*i+.43*(j-4)
            x = rng.uniform(-.12, .12)
            length = rng.uniform(10.21, 10.36)-max(0, abs(y)-6.7)*.8
            coat = ball('Butter streak', (x, y, FLOOR+.016), (length, .58, .027), fat, smear)
            for v in coat.data.vertices:
                # Flatten the ends of the tracks against the pan wall.
                u = v.co.x/length
                v.co.x *= 1+.47*(1-u*u)
            if animate:
                for f in range(9+22*i, 28+22*i):
                    end = _position(f)[0]+direction*1.25
                    t = ease(f, 9+22*i, 10+22*i)*(.5+direction*end/(2*9.7))
                    key(coat, f, (x-direction*length*(1-t), y, FLOOR+.016))
                    scale_at(coat, f, (t, 1, 1))


def butter_dish(view):
    dish = gratin_dish()
    _film(dish, True)
    butter = pat(dish, (0, 0, 0), (3.97, 3.98, 1.06))
    for f in FRAMES:
        x, y = _position(f)
        thickness = 1-ease(f, 10, 95)
        key(butter, f, (x, y, FLOOR+.53*thickness+6.6*(1-ease(f, 1, 10))))
        scale_at(butter, f, (1, 1, thickness))
    camera((0, 0, 2.4), 35, 57 if view == 'main' else 70, 5)


def garlic_dish(view):
    dish = gratin_dish()
    _film(dish, False)
    spoon = tasting_spoon()
    angle = .9
    bottom = min(z*cos(angle)-r*sin(angle) for r, z in OUTSIDE)
    pulp = crushed((*_position(1), FLOOR+.035))
    for f in FRAMES:
        reach = ease(f, 1, 10)-ease(f, 93, 105)
        x, y = _position(f)
        amount = 1-ease(f, 10, 93)
        key(pulp, f, (x, y, FLOOR+.035))
        scale_at(pulp, f, (1.3*amount**.25, amount**.25, amount*(1-.65*reach)))
        key(spoon, f, (x+.61, y, FLOOR+.09-bottom+2.55*(1-reach)), (0, -angle, -.26))
    rng = Random(915)
    for f in range(10, 94):
        x, y = _position(f)
        piece = ball('Garlic fleck', (x+rng.uniform(-.47, .47), y+rng.uniform(-.97, .97), FLOOR+.075),
                     (.39, .2, .08), rng.choice(('#fff1bd', '#ffedb5')), dish,
                     (0, 0, rng.uniform(-.45, .45)))
        piece['role'] = 'soft'
        scale_at(piece, f-1, (0,)*3)
        scale_at(piece, f+1, (1,)*3)
    camera((.6, 0, 5.32), 42, 49 if view == 'main' else 63, 3)
