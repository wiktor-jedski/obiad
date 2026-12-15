"""Deglaze toasted rice, then stir as the sharp wine cooks nearly dry."""

from core.camera import camera
from core.motion import ease
from effects.absorbing_stock import wash
from effects.frying import pan_steam
from effects.grain_motion import stir_grains
from effects.simmer import simmer
from operations.grain_pan import DRY, TOAST, bed, grain_pot
from operations.pour_wine import white_wine
from operations.spoon_work import stirring_spoon

WET = DRY+.54
REDUCED = DRY+.13


def wine(view, *, reduce=False):
    pan = grain_pot(0 if reduce else -5.3)

    def level(f):
        return DRY+.13*ease(f, 15, 97) if reduce else DRY

    def surface(f):
        if reduce:
            return WET-(WET-REDUCED-.065)*ease(f, 15, 97)
        return DRY+.09+(WET-DRY-.09)*ease(f, 28, 83)

    def extent(f):
        return 1-.95*ease(f, 14, 102) if reduce else ease(f, 27, 73)

    grains, _ = bed(pan, level, TOAST, glassy=True)
    liquid = wash(pan, 'Wine in pan', '#dfb340', surface, extent)
    pan_steam(pan, warming=not reduce)
    if reduce:
        simmer(liquid, gentle=False)
        stirring_spoon(12, 97, height=2.86, path=(4.21, 3.8), turns=2)
        stir_grains(grains, 12, 97, turns=2)
        camera((0, 0, 3.68), 39, 55 if view == 'main' else 71)
    else:
        white_wine((-2.5, 0, 17.32), surface, start=22, end=79, ml=150, offset=11.6)
        camera((.21, 0, 8.06), 47, 51 if view == 'main' else 64)
