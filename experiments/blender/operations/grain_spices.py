"""Rock the seasoning jars, then tip measured spoonfuls of ground spices."""

from assets.ingredients import lentils
from core.camera import camera
from core.motion import key
from effects.frying import sizzle
from operations.grain_pan import THIN, TOAST, bed, grain_pot
from operations.oil import oil
from operations.seasoning import shake
from operations.spice_mix import add_spoonful


def season(view, *, pulses=False):
    pan = grain_pot(pulses=pulses)
    oil(pan)
    bed(pan, THIN, lentils.TOASTED if pulses else TOAST, pulses=pulses, radius=7.61)
    sizzle(pan, 1, 106, THIN+.05)
    last_x, last_y = (2.71, 3.27) if pulses else (0, -.96)
    sites = [(last_x, last_y, 1.66)]
    if pulses:
        sites.extend([(-3.1, -.96, 1.66), (0, -5.13, 1.66)])
    for pepper in (False,) if pulses else (False, True):
        shake(pan, sites, pepper=pepper, level=THIN, first=48 if pepper else 16, duration=12,
              surface=lambda x, y: THIN+.14)
    if pulses:
        # Clear the rear lane of the third spoon once the shaker returns.
        jar = next(obj for obj in pan.children if obj.name == 'Salt shaker')
        key(jar, 61, (37, 14, 13.32))
        add_spoonful(pan, 'Baharat', '#a53b20', -3.1, -.96, 42, THIN+.17, 132, powder=True)
        add_spoonful(pan, 'Cumin', '#df922f', 0, -5.13, 65, THIN+.17, 132, powder=True)
    add_spoonful(pan, 'Cardamom', '#c4be69', last_x, last_y, 88, THIN+.17, 132, powder=True)
    camera((4.3, -.36, 6.14), 44, 51 if view == 'main' else 67)
