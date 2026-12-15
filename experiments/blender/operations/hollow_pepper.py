"""Draw across a pepper's shoulder and spoon out its seed-bearing pith."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.pepper_cups import RIM, cap, cup, seeds
from assets.utensils.knife import knife
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.motion import ease, key
from core.timing import FRAMES


def _station():
    board()
    pepper = cup(0)
    pepper.location = (-1, 0, 0)
    return cap(0), seeds(pepper)


def slice_top(view):
    lid, _ = _station()
    blade = knife()
    # The edge faces the cook; the broad spine trails across the cut.
    for f in FRAMES:
        draw = ease(f, 9, 48)
        clear = ease(f, 44, 63)
        away = ease(f, 64, 86)
        key(blade, f, (-3.9+5.9*draw+42*away, 5-9*draw-5.8*clear, RIM+2.6*away),
            (-pi/2+.63*away, 0, 0))
        save = ease(f, 52, 84)
        z = RIM*(1-ease(f, 76, 97))+3.1*sin(pi*ease(f, 48, 89))
        key(lid, f, (-1-9*save, -2*save, z))
    camera((3, -1.5, 3.8), 49, 34 if view == 'main' else 53, -8)


def scoop_core(view):
    lid, pith = _station()
    lid.location = (-10, -2, 0)
    spoon = tasting_spoon()
    for f in FRAMES:
        dip = ease(f, 6, 32)
        scoop = ease(f, 24, 39)
        lift = ease(f, 38, 58)
        move = ease(f, 57, 78)
        roll = ease(f, 76, 89)
        recover = ease(f, 94, 105)
        x = -.1-.9*scoop+11.5*move+2*recover
        z = 10.74-6.49*dip+6.22*lift-6.3*move+2.5*recover
        angle = -.94+.5*scoop-1.6*roll+1.6*recover
        key(spoon, f, (x, 0, z), (0, angle, 0))
        if f <= 38:
            key(pith, f, (0, 0, RIM-1.42), (0, 0, -.54*scoop))
        elif f <= 87:
            key(pith, f, (x+1+.83*sin(angle+.44), 0, z+.81*cos(angle+.44)), (0, angle+.44, -.54))
        else:
            fall = ease(f, 87, 97)
            key(pith, f, (10.67-2.27*fall, 0, 4.17-2.77*fall), (0, -1.6-1.54*fall, -.54))
    camera((2.3, 0, 4.6), 41, 46 if view == 'main' else 63, 5)
