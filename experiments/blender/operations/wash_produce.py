"""Roll whole produce under the running tap, then blot with striped linen."""

from math import cos, pi, sin

import numpy as np

from assets.fixtures.faucet import faucet
from assets.ingredients.pepper_cups import RIM, cap, cup
from assets.ingredients.pepper_halves import HEIGHT
from assets.utensils.tea_towel import U, V, tea_towel
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import ball, group
from core.timing import FRAMES
from effects.liquids import liquid
from effects.rinse_water import tap_jet
from operations.crostini import frame_camera


def rinse_row(first, last, height_at):
    tap, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((first-2, .31), (first+5, .99), (last-4, .99), (last+4, .31)):
        key(lever, f, rot=(0, angle, 0))
    tap_jet(translucent('Water', WATER, .68), height_at, first, last)
    for f in range(first+7, last+2):
        bead = liquid(ball('Splash drop', (0, 0, 0), (.136, .136, .19), '#9ce7f5'))
        for i in range(10):
            t = i/9
            key(bead, f+i, (3*t*sin(2.4*f), .36+3*t*cos(2.4*f), height_at(f)+5*t-6*t*t))
            scale_at(bead, f+i, (sin(pi*t)**.4,)*3)
    return tap


def wash_peppers(view):
    # Bring each pepper past the tap in turn; rotate about its longitudinal axis.
    centres = (12, 31, 50)
    def height(f):
        d = min(abs(f-c) for c in centres)
        return max(.06, 2*HEIGHT-.047*d*d)
    rinse_row(1, 49, height)
    for i, centre in enumerate(centres):
        base = group('Wash pepper')
        body = cup(0, base)
        cap(0, body).location.z = RIM
        for f in FRAMES:
            y = .36+(min(50, max(12, f))-centre)*.58
            x = 14*ease(f, 55, 74)
            roll = .68*sin(.27*(f-centre))*max(0, 1-abs(f-centre)/10)
            key(base, f, (x, y+4.25, HEIGHT), (pi/2, 0, 0))
            key(body, f, rot=(0, 0, roll))
        for j in range(8):
            a = .71*sin(j*4)
            drop = liquid(ball('Water bead', (3.4*sin(a), 3.4*cos(a), 1.77+.68*j),
                               (.18, .24, .26), '#93dceb', base))
            scale_at(drop, centre-5, (0,)*3)
            scale_at(drop, centre+2, (1,)*3)
            scale_at(drop, 81, (1,)*3)
            scale_at(drop, 87, (0,)*3)
    cloth = tea_towel(np.dstack((6*U, 15*V, -.125*(6*U)**2+.03*np.cos(23*V))))
    cloth['role'] = 'soft'
    for f in (1, 57, 75, 84, 90, 94, 105):
        t = ease(f, 57, 75)
        pad = (ease(f, 75, 84)-ease(f, 84, 90)+ease(f, 90, 94)-ease(f, 94, 101))
        key(cloth, f, (14+41*(1-t+ease(f, 94, 105)), 11.4, 12.4-5.10*pad))
    cam = camera((0, 0, 0), 43)
    for f in FRAMES:
        t = ease(f, 52, 74)
        frame_camera(cam, f, (-1+15*t, -10.66+.58*(min(50, max(12, f))-12), 5.26),
                     57, 40 if view == 'main' else 52, 16)
