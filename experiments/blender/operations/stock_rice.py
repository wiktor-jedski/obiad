"""Feed the rice one ladleful at a time; the top course never disappears."""

from assets.appliances.hob import Heat
from core.camera import camera
from core.motion import ease
from core.primitives import group
from effects.absorbing_stock import wash
from effects.frying import pan_steam
from effects.grain_motion import stir_grains
from operations.grain_pan import CREAMY, TOAST, bed, grain_pot
from operations.pan_ingredients import STOCK
from operations.rice_wine import REDUCED
from operations.spoon_work import stirring_spoon
from operations.stock_ladle import AREA, DOSE, ladle_stock

COOKED = REDUCED+2*DOSE/AREA


def add_stock(view):
    broth = grain_pot(-13, Heat.MEDIUM_LOW)
    rice = grain_pot(13)

    def received(f):
        return ease(f, 28, 40)+ease(f, 77, 89)

    def wet(f):
        return received(f)-ease(f, 40, 56)-ease(f, 89, 105)

    def height(f):
        return REDUCED+DOSE/AREA*received(f)-.048*wet(f)

    def level(f):
        return height(f)+.162*wet(f)

    grains, _ = bed(rice, height, CREAMY, initial=TOAST)
    wash(rice, 'Stock between grains', STOCK, level, wet)
    pan_steam(rice, warming=False)
    ladle_stock(broth, (9.17, -1.17, 11.46), level)
    spoon = stirring_spoon(9, 98, height=3.68, path=(2.51, 2.67), turns=2)
    spoon.parent = group('Far side stirring', (1.42, 2.58, 0), rice)
    stir_grains(grains, 9, 98, turns=2)
    camera((0, 0, 7.41), 56, 49 if view == 'main' else 68)
