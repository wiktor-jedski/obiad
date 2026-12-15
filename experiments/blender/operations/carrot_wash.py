"""Draw a peeler down the tapered root, leave the skin and rinse at the tap."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.peels import CARROT
from assets.utensils.peeler import peeler
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.crostini import frame_camera
from operations.peel import _ribbon
from operations.wash_produce import rinse_row


def peel_rinse(view):
    station = 40
    board().location.x = station
    root = CARROT.peeled(station, 2.45)
    skin = group('Peelings', root.location)
    for side in (-1.5, -.5, .5, 1.5):
        _ribbon(skin, CARROT, side, 9, 36)
    tool = peeler()
    key(tool, 1, (station, 6, 9), (.24, 0, -.99))
    for i in range(57):
        t = .065+.87*i/56
        radius, z, y = CARROT.cross_section(t)
        key(tool, 9+i/2, (station, 2.45+y, z+radius+.11), (-.31+.25*t, 0, 0))
    key(tool, 43, (station, -3, 8), (.12, 0, -.36))
    key(tool, 54, (station+11, 4, 6), (.74, 0, 0))
    key(tool, 60, (station+11, 4, .05), (1.044, 0, 0))
    cam = camera((0, 0, 0), 40)
    height = {}
    for f in FRAMES:
        t = ease(f, 47, 70)
        y = 2.45*(1-t)+3.6*t*sin((f-70)*.23)
        z = 3*sin(pi*t)-3*ease(f, 64, 71)
        key(root, f, (station*(1-t), y, z))
        height[f] = z+2*CARROT.cross_section(.5+(y-.36)/CARROT.length)[0]
        frame_camera(cam, f, (station*(1-t), 0, 3.8), 45-12*t, (48-16*t) if view == 'main' else 57)
    rinse_row(70, 99, height.__getitem__)
