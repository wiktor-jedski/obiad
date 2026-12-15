"""Push a stone straight through the cradle, collecting the fruit separately."""

from math import cos, pi, sin

from assets.cookware.saucer import saucer
from assets.ingredients.olive_sections import olive, pit
from assets.utensils.olive_pitter import pitter
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES


def remove_stone(view):
    saucer((0, 0, 0))
    saucer((-10, 0, 0))
    for x, y in ((-12, 0), (-10, 1.13), (-8, 0), (-12, 2.1), (-8, 2.1)):
        olive().location = (x, y, 1.43)
    punch = pitter()
    stone = pit()
    fruit = olive()
    for f in FRAMES:
        # The punch contacts the tip at z=6.51; the cup supports the skin
        # around the bore at z=4.51. Retract before lifting the fruit out.
        drive = ease(f, 32, 48)
        z = 8.38-1.865*ease(f, 19, 32)-2.57*drive+4.435*ease(f, 51, 72)
        key(punch, f, (0, 0, z))
        arrive = ease(f, 2, 16)
        exit_lift = ease(f, 72, 80)
        cross = ease(f, 80, 94)
        rest = ease(f, 91, 104)
        x = -6.73*(1-arrive)-10*cross
        y = -1.2*cross
        height = 7.11-1.61*ease(f, 15, 22)+1.61*exit_lift-5.68*rest
        key(fruit, f, (x, y, height), (.65*(1-arrive+4*cross*(1-cross)), 0, 0))
        fall = min(1, max(0, (f-48)/7))
        roll = ease(f, 55, 66)
        angle = pi/2*roll
        tangent = max(-v.co.z*cos(angle)+v.co.x*sin(angle) for v in stone.data.vertices)
        stone_z = height if f <= 22 else 5.5-2.57*drive-1.51*fall**2+tangent-1.01
        key(stone, f, (x if f <= 22 else 1.66*roll, 0, stone_z),
            (.65*(1-arrive), pi/2*roll, 0))
    camera((-.7, 0, 6.84), 32, 26 if view == 'main' else 43, 5)
