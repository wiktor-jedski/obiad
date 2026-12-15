"""Heat the measured water to a rolling boil and trip the electric switch."""

from math import cos, pi, sin
from random import Random

from assets.appliances.kettle import BASE, RADIUS, SPOUT, kettle
from core.camera import camera
from core.materials import tint, translucent
from core.motion import key, scale_at
from core.palette import WATER
from core.primitives import cyl, group, tube
from effects.liquids import liquid
from effects.simmer import ripple
from effects.steam import steam


def boil_water(view, *, millilitres):
    light = tint('#ff8737', [(8, '#323c48'), (11, '#ff8737'), (89, '#ff8737'), (92, '#323c48')])
    body, switch = kettle(light)
    for f, angle in ((1, -.21), (7, -.21), (11, .13), (89, .13), (92, -.21)):
        key(switch, f, rot=(0, angle, 0))
    depth = millilitres/(pi*RADIUS**2)
    water = translucent('Fresh water', WATER, .54)
    liquid(cyl('Kettle water', (0, 0, BASE+depth/2), RADIUS, depth, water, .04, body, n=96))
    surface = liquid(group('Water level', (0, 0, BASE+depth), body))
    rng = Random(716)
    for i in range(32):
        a, r = i*2.4, rng.uniform(.7, RADIUS-1.08)
        x, y = r*cos(a), r*sin(a)
        size = rng.uniform(.18, .46)
        bead = liquid(cyl('Water bubble', (x, y, 0), size, .12, '#a2e8ee', .05, surface,
                          (pi/2, 0, 0), n=20))
        tube('Bright edge', [(size*.9*cos(j*.28), size*.9*sin(j*.28), .06) for j in range(4, 13)],
             .048, '#f1f9f7', bead)
        for f in range(26+int(i*1.28), 93, 18):
            for k, s in ((0, 0), (5, .76), (12, 1), (14, 0)):
                key(bead, f+k, (x, y, -depth*(1-k/14)))
                scale_at(bead, f+k, (s, s, s))
            if i % 4 == 0:
                ripple(surface, (x, y), f+12, .91, 8)
    for i in range(3):
        curl = steam(body, SPOUT[0]-.43*i, i*.38, SPOUT[2], 5.6+i*.59, i*1.17)
        for f, s in ((49+5*i, 0), (72+5*i, 1), (105, .57)):
            scale_at(curl, f, (s, s, s))
    camera((.6, 0, 10.63), 40.2, 13 if view == 'main' else 34, 11)
