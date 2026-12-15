"""Sweep away soil from two button mushrooms before moving to the board."""

from math import pi, sin, sqrt
from random import Random

from assets.cookware.plate import FLOOR, plate
from assets.ingredients.board_cuts import mushroom_section
from assets.utensils.scrub_brush import scrub_brush
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import ball
from core.timing import FRAMES


def clean(view):
    plate()
    brush = scrub_brush()
    next(o for o in brush.children if o.name == 'Beech block').name = 'Mushroom brush'
    rng = Random(53)
    for x, start in ((-4.1, 10), (4.1, 58)):
        for i in range(6):
            section, _ = mushroom_section((x, i-2.5, FLOOR), i)
            section['body'] = f'Button {x}'
        for i in range(16):
            dx, dy = rng.uniform(-1.43, 1.43), rng.uniform(-1.96, 1.96)
            z = FLOOR+2.27+.94*sqrt(9.02-dx*dx-dy*dy)
            fleck = ball('Compost fleck', (x+dx, dy, z+.026), (.13, .09, .058), '#432719')
            fleck['body'] = section['body']
            hit = start+(19 if dx > 0 else 0)+round(12*(2.1-dy)/4.2)
            hidden_at(fleck, hit-1, False)
            hidden_at(fleck, hit, True)
    for f in FRAMES:
        t = f-10 if f < 51 else f-58
        turn = ease(f, 44, 58)
        pass_one, reset, pass_two = ease(t, 0, 12), ease(t, 12, 19), ease(t, 19, 31)
        y = 2.1-4.2*(pass_one-reset+pass_two)
        angle = -.83*y/3
        rise = 1-ease(t, -7, 0)+sin(pi*reset)+ease(t, 31, 39)
        x = -4.1+8.2*turn-.71+1.42*reset
        key(brush, f, (x, y, FLOOR+2.2+.94*sqrt(9.02-y*y)+2.4*rise), (angle, .09, .13))
    camera((.66, 0, 3.19), 32, 36 if view == 'main' else 55, 8)
