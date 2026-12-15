"""Cut flattened mantles into strips, dice across, and refrigerate separately."""

from math import pi

from assets.appliances.refrigerator import refrigerator
from assets.cookware.board import board
from assets.ingredients.seafood_portions import HEIGHT, PITCH, seafood_bowl, squid
from assets.utensils.knife import knife
from core.motion import ease, key
from operations.crosscuts import stroke
from operations.prep_cut import cut_to_station


def _chill():
    refrigerator()
    for shrimp, x in ((False, -9.83), (True, 8.64)):
        container = seafood_bowl(shrimp=shrimp)
        start = 71 if shrimp else 77
        key(container, start, (x, -17.8, 3.47))
        key(container, start+19, (x, 13.6, 1.24))
        key(container, start+24, (x, 13.6, 0))


def dice_and_chill(view):
    board()
    blade = knife()
    for i in range(5):
        stroke(blade, 5+6*i, (-1.88, PITCH*(i-2)), 0, 2.87, 4.72, 6)
        stroke(blade, 41+6*i, (-1.88+PITCH*(i-2), -1.02), -pi/2, 2.87, 4.72, 6)
    key(blade, 1, (-4.65, -2*PITCH, 5.96))
    key(blade, 35, (-3, 0, 6.26), (0, 0, -.77))
    key(blade, 71, (4, 1, 7))
    for i in range(6):
        for j in range(6):
            piece = squid(edge=j == 5)
            cut = 5+6*min(i, 4)
            dice = 41+6*min(j, 4)
            x, y = -1.88+PITCH*(j-2.5), PITCH*(i-2.5)
            for f in range(cut, dice+7):
                strip = ease(f, cut, cut+4)
                split = ease(f, dice, dice+5)
                key(piece, f, (x-.72*(5-j)*split, y-.51*(5-i)*strip, HEIGHT/2))
    cut_to_station(72, ((0, -.54, 1.7), 57 if view == 'main' else 61, 43 if view == 'main' else 53, 6),
                   ((0, 0, 7), 63, 23 if view == 'main' else 30, -10), _chill)
