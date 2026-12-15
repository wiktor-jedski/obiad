"""Draw across a pair of carrots to cut nine thick coins from each."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.fixtures.faucet import faucet
from assets.ingredients.board_cuts import vegetable_round
from assets.ingredients.peels import CARROT
from assets.utensils.peeler import peeler
from core.camera import camera
from core.materials import finish, translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import ball
from effects.liquids import liquid
from effects.rinse_water import tap_jet
from operations.cut import draw, spread, station
from operations.peel import _ribbon


def rinse_and_peel(view):
    _, lever = faucet(finish('Mixer', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (5, .99), (22, .99), (27, .31)):
        key(lever, f, rot=(0, angle, 0))
    board().location.x = 29
    cam = camera((0, 0, 4.2), 34, 39 if view == 'main' else 54)
    home = cam.location.copy()
    tool = peeler()
    key(tool, 41, (40, 4, .05), (1.044, 0, 0))
    for f in range(31, 48):
        t = ease(f, 31, 47)
        key(cam, f, (home.x+29*t, home.y, home.z))
        cam.data.ortho_scale = 34+12*t
        cam.data.keyframe_insert('ortho_scale', frame=f)
    for i, x in enumerate((23.94, 29.24)):
        root = CARROT.peeled(x, 2.45)
        start = 51+26*i
        for side in (-1.5, -.5, .5, 1.5):
            _ribbon(root, CARROT, side, start, 21)
        for f in range(48):
            transit = ease(f, 31, 47)
            wash = ease(f, 14, 17)
            dx = (i-wash)*5.3
            dy = 3.7*cos(pi*(f-5)/10)
            key(root, f, (dx+(x-dx)*transit, dy+(2.45-dy)*transit,
                          (1-transit)*1.5+2*sin(pi*transit)))
        key(tool, start-5, (x, 6, 8), (.2, 0, -.38))
        for f in range(33):
            t = .065+.87*f/32
            radius, z, y = CARROT.cross_section(t)
            key(tool, start+f/2, (x, 2.45+y, z+radius+.1), (-.31+.25*t, 0, 0))
        key(tool, start+19, (x, -3, 8), (.12, 0, -.36))
    key(tool, 101, (40, 4, 8), (.74, 0, 0))
    key(tool, 105, (40, 4, .05), (1.044, 0, 0))

    def impact(f):
        return 4.48-.69*cos(pi*(f-5)/10) if f not in (15, 16) else -1

    tap_jet(translucent('Water', WATER, .79), impact, start=1, stop=24)
    for f in range(7, 29):
        bead = liquid(ball('Spray', (0, 0, 0), (.17, .18, .24), '#9ce7f5'))
        for dt in range(8):
            t = dt/7
            key(bead, f+dt, (2.31*t*cos(f*2.4), .36+2.31*t*sin(f*2.4),
                             impact(f)+4*t-7*t*t))
            scale_at(bead, f+dt, (sin(pi*t)**.44,)*3)


def thick_rounds(view):
    tool = station()
    strikes = [(11+i*12, -1.2+i*1.1, 12) for i in range(8)]
    draw(tool, strikes, 4.7)
    for x, direction in ((-5.06, -1), (.24, 1)):
        for i in range(9):
            piece = vegetable_round((x, -1.75+1.1*i, 0), i, leek=False)
            spread(piece, strikes[min(7, i)][0], 1.09*(8-i), min(.56, (8-i)*.24),
                   fan=direction*(8-i)*.68)
