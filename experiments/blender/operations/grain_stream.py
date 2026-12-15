"""A short, thick pour of cooked grains with loose kernels riding the falling front."""

from math import cos, sin
from random import Random

from core.motion import hidden_at, key
from core.primitives import ball
from operations.pour import flow


def grain_stream(name, palette, lip, distance, level, angles, *, pulses=False):
    start, stop = min(angles), max(angles)
    flight = 6
    x, y, z = lip
    flow(name, palette[2], lip, distance, level, 1.76, angles, flight,
         highlight=palette[0], ripples=False)
    rng = Random(start)
    for i in range(63):
        release = start+1+i*(stop-start-1)//63
        a = i*2.39
        size = (.314, .284, .166) if pulses else (.36, .144, .125)
        grain = ball('Falling grain', lip, size, rng.choice(palette))
        grain['role'] = 'soft'
        hidden_at(grain, release-1, True)
        hidden_at(grain, release, False)
        hidden_at(grain, release+flight, False)
        hidden_at(grain, release+flight+1, True)
        for dt in range(flight+1):
            u = dt/flight
            width = .91+.35*sin(i)
            dx = distance*(1-(1-u)**2.7)+u*width*cos(a)
            dy = (.58+1.23*u)*sin(a)
            dz = .26-(z-level(release+dt)+.25)*u*u
            key(grain, release+dt, (x+dx, y+dy, z+dz), (u*2.72, .67*u, a))
