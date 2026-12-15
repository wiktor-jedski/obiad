"""Tap jet, impact spray and runoff from a moving strainer."""

from math import cos, hypot, pi, sin, sqrt, tau
from random import Random

from assets.cookware.strainer import wire_height
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.palette import WATER
from core.primitives import ball, lathe, tube
from core.timing import FRAMES
from effects.liquids import liquid


def tap_jet(water, height_at, start=7, stop=77):
    """Run from the aerator to a moving surface, including the detached tail."""
    jet = liquid(lathe('Running water', [(0, 0), (.53, 0), (.54, -.09), (.488, -.33),
                                         (.431, -.66), (.419, -.92), (.47, -1.), (0, -1.)],
                       water, (0, .36, 9.55)))
    for x, y, size in ((-.29, -.36, .044), (.15, -.412, .026)):
        liquid(tube('Stream light', [(x*(1.12-.25*t), y*(1.12-.25*t), -t)
                                     for t in (0, .31, .75, .99)], size, '#c6f5fa', jet))
    for f in FRAMES:
        head = ease(f, start, start+7)
        tail = ease(f, stop, stop+6)
        w = (head-tail)*(.95+.048*sin(f*.82))
        drop = 9.55-height_at(f)
        key(jet, f, (0, .36, 9.55-drop*tail))
        scale_at(jet, f, (w, w, drop*(head-tail)))


def rinse_water(basket, basket_position, *, surface=4.02):
    rng = Random(3280)
    water = translucent('Cool running water', WATER, .64)
    spray = translucent('Aerated water', '#9ce7f5', .48)
    tap_jet(water, lambda _: surface-.43)
    # Impact fans into the gaps, below a broken crown of glinting spray.
    splash = liquid(ball('Splash', (0, .36, surface), (1.03, .86, .28), spray))
    for f in range(12, 86):
        amp = ease(f, 12, 16)*(1-ease(f, 80, 85))
        scale_at(splash, f, (amp*(1+.19*sin(f*.6)), amp*(1+.24*cos(f*.41)), amp))
    for f0 in range(14, 80):
        a = rng.uniform(0, tau)
        distance = rng.uniform(1.34, 2.79)
        rise = rng.uniform(.64, 1.55)
        size = rng.uniform(.091, .164)
        drop = liquid(ball('Splash drop', (0, 0, 0), (size, size, size*1.3), '#a3e4f7'))
        for f in range(f0, f0+10):
            t = (f-f0)/9
            r = .61+distance*t
            key(drop, f, (r*cos(a), .36+r*sin(a), surface+.11+rise*4*t*(1-t)-.69*t*t))
            scale_at(drop, f, (sin(pi*t)**.4,)*3)
    for j in range(5):
        x = (j-2)*1.13
        y = rng.uniform(-.6, .61)
        z = wire_height(hypot(x, y))+.18
        drain = liquid(lathe('Draining water', [(0, 0), (.21, 0), (.15, -.19), (.074, -.8),
                                                (.103, -.95), (0, -1.)], spray, (x, y, z), basket, n=12))
        first, last = 17+abs(2-j)*2, 86+2*(j % 4)
        for f in range(first, last+1):
            t = ease(f, first, first+6)*(1-ease(f, last-9, last))
            length = (2.12+.55*sin(f*.46+j)+.26*cos(f*.31-j))*t
            scale_at(drain, f, (sqrt(t), sqrt(t), length))
            if (f-first-5) % 7 or f < first+5:
                continue
            # Detach each bead from its own moving thread; keep lateral velocity.
            bx, by, bz = basket_position(f)
            px, py, _ = basket_position(f-1)
            angle = basket.rotation_euler.z
            x0 = bx+x*cos(angle)-y*sin(angle)
            y0 = by+x*sin(angle)+y*cos(angle)
            bead = liquid(ball('Drain bead', (0, 0, 0), (.13, .13, .23), '#94daef'))
            for n in range(7):
                u = n/6
                key(bead, f+n, (x0+n*(bx-px), y0+n*(by-py), z+bz-length-.93*u-1.64*u*u))
                scale_at(bead, f+n, (sin(pi*u)**.37,)*3)
