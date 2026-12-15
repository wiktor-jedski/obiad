"""Transfer the tender meat, pull off the loose strings and keep it covered."""

import numpy as np

from assets.cookware.dutch_oven import dutch_oven
from assets.cookware.platter import FLOOR, platter
from assets.ingredients.shank import HALF
from assets.utensils.tea_towel import U, V
from core.camera import camera
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from effects.steam import steam
from operations.braiser import JUS, bay, liquid_layer, wisps
from operations.crostini import frame_camera
from operations.drape import _drape
from operations.shank_carry import carry_shanks
from operations.soffritto import BED, vegetables


def _linen(x):
    # Bridge the four sawn faces and settle the border on the platter rim.
    a, b = 15.14*U, 17.45*V
    edge = np.maximum(0, np.maximum((abs(a)-11.2)/3.2, (abs(b)-10.6)/6.1))
    wrinkles = .052*np.cos(17*U+12*V)+.04*np.sin(21*V+6*U)
    z = FLOOR+2*HALF+.12+wrinkles-2.8*np.minimum(1, edge)**1.37
    linen = _drape((a, b, z), 87, 105, 10.1, x)
    key(linen, 81, (0, 0, 54))
    key(linen, 90, (0, 0, 0))


def keep_warm(view):
    pan = dutch_oven()
    pan.location.x = -18
    vegetables(pan)
    surface = liquid_layer(pan, lambda f: 3.17-.41*(ease(f, 5, 11)+ease(f, 34, 40)), JUS)
    wisps(surface)
    bay(surface, braised=True)
    plate = platter('Warm platter', (19, 0, 0))
    carry_shanks((-18, BED), (19, FLOOR), service=True)
    for x in (-5.85, 6.34):
        curl = steam(plate, x, 6, 4.5, 8.3, x)
        for f, size in ((20, 0), (33, 1), (87, 1), (97, 0)):
            scale_at(curl, f, (size,)*3)
    _linen(19)
    cam = camera((0, 0, 7), 88)
    for f in FRAMES:
        zoom = ease(f, 45, 70)
        frame_camera(cam, f, (-1+20*zoom, 1, 10-6*zoom), 88-29*zoom,
                     (43 if view == 'main' else 56)-6*zoom, 4)
