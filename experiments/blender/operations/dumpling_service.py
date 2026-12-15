"""Lift the cooked batch, start the next one and serve beside a sweet soy dip."""

from math import tau

from assets.cookware import platter
from assets.cookware.saucer import saucer
from assets.cookware.skillet import FLOOR
from assets.ingredients.gyoza import gyoza
from core.camera import camera
from core.motion import ease, key
from core.primitives import arc, lathe, tube
from effects.liquids import liquid
from effects.steam import steam
from operations.french_toast import COUNTER
from operations.potstickers import BROWN, CELLS, cover_lid, iron_pan
from operations.tong_carry import carry

SERVE_X = 33.65


def _dip(floor):
    dish = saucer((SERVE_X, -9.4, floor))
    liquid(lathe('Honey soy dip', [(0, .42), (3.33, .42), (4.11, 1.15), (0, 1.15)],
                 '#4b1f18', parent=dish))
    for i, radius in enumerate((2.54, 3.64)):
        liquid(tube('Honey swirl', arc(radius, .21+tau*i/2, 2.98+tau*i/2, 1.14),
                    .081, '#d57926', dish))


def serve_dumplings(view):
    iron_pan()
    cover_lid(None, (1, 21))
    floor = COUNTER+platter.FLOOR
    platter.platter('Gyoza platter', (SERVE_X, 0, COUNTER))
    _dip(floor)
    for i, (x, y) in enumerate(CELLS):
        item = gyoza(sear=BROWN, hot=True)
        start = 16+i*5
        for f in range(start, start+23):
            dx, z = carry(f-start, 22, (0, FLOOR), (SERVE_X, floor), 7.09)
            key(item, f, (x+dx, y+4.07*ease(f, start+5, start+17), z))
        if i%3 == 0:
            steam(item, 0, 0, 2.75, 4.62, i)
        # The next row goes onto the exposed surface only once the hot batch
        # has cleared the rim. Continue the same three-by-three arrangement.
        fresh = gyoza()
        for f in range(70+i*2, 89+i*2):
            dx, z = carry(f-70-i*2, 18, (-44, 5.94), (0, FLOOR), 5.94)
            key(fresh, f, (x+dx, y, z))
    camera((15.51, 5.17, 2.79), 72, 39 if view == 'main' else 51)
