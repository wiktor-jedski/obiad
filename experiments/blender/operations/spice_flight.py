"""Measured powders broken into small falling flecks, then dispersed in the food."""

from math import cos, sin

from assets.ingredients.seasoning import seasoning_flake
from assets.utensils.spoons import tasting_spoon
from core.materials import mat
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball


def sprinkle(label, color, release, target, height, *, dose=1, dissolve=13):
    x, y, z = target
    tool = tasting_spoon()
    r = 1.48*min(1, dose**.5)
    mound = ball(label, (0, 0, -.13), (r, r, .55*max(1, dose)), color, tool)
    mound['role'] = 'soft'
    for f in range(release-12, release+14):
        enter = ease(f, release-12, release-5)
        leave = ease(f, release+3, release+13)
        tilt = 2.12*(ease(f, release-6, release+3)-ease(f, release+4, release+11))
        key(tool, f, (x+41*(1-enter+leave), y+1.6, height), (tilt, 0, 0))
        t = ease(f, release-3, release+3)
        key(mound, f, (0, -t, -.13+.27*t))
        scale_at(mound, f, (1-t,)*3)
    for i in range(round(22*dose)):
        start = release-2+i%5
        tilt = 2.12*ease(start, release-6, release+3)
        x0 = x+.87*sin(i*1.73)
        y0, z0 = y+1.6-1.94*cos(tilt), height-1.94*sin(tilt)
        p = seasoning_flake(None, (0, 0, 0), i)
        p.active_material = mat(color)
        p.name = label+' fleck'
        p['role'] = 'soft'
        hidden_at(p, start-1, True)
        hidden_at(p, start, False)
        for dt in range(8):
            t = dt/7
            key(p, start+dt, (x0+t*1.17*sin(i*1.73), y0-t*(.45+1.07*cos(i*2.35)),
                              z0+(z-z0)*(.21*t+.79*t*t)))
        scale_at(p, start+7, (1,)*3)
        scale_at(p, start+dissolve, (0,)*3)
        hidden_at(p, start+dissolve, True)
