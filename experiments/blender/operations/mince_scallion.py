"""Fan the cut faces of a bundle of scallion sections toward the cook."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.minced_scallion import PITCH, ring
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from operations.cut import draw


def mince_scallion(view):
    board()
    count = 10
    strikes = [(10+i*10, (i+1)*PITCH, 10) for i in range(count-1)]
    draw(knife(), strikes, 3.64)
    for lane in range(4):
        x = (lane-1.5)*1.48-1.33
        for i in range(count):
            piece, radius = ring(lane)
            n = count-1-i
            hit = strikes[min(i, count-2)][0]
            for f in range(hit, hit+10):
                t = ease(f, hit, hit+8)
                tilt = (.88+.25*sin(i+lane))*min(1, n*.62)*t
                y = (i+.5)*PITCH - n*.99*t
                fan = (lane-1.5)*.51*n+.22*sin(4*i+lane)
                z = radius*cos(tilt)+(.5*PITCH-.003)*sin(tilt)
                key(piece, f, (x+t*fan, y, z), (pi/2-tilt, 0, .18*t*sin(3*i+lane)))
    camera((.21, -.6, 2.45), 41.5, 37 if view == 'main' else 53, 8)
