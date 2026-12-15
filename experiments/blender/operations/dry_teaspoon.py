"""Scatter a measured spoon of dried herbs or crystalline salt onto prepared food."""

from math import cos, sin

from assets.ingredients.seasoning import salt_crystal, seasoning_flake
from assets.utensils.spoons import tasting_spoon
from core.materials import mat
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball
from operations.seasoning import _emit


def season_by_spoon(parent, spots, release, *, herbs=False, dissolve=None):
    spoon = tasting_spoon()
    colors = ('#8d9c39', '#87902c', '#9caa4c', '#618431')
    mound = ball('Marjoram' if herbs else 'Fine salt', (0, 0, -.09), (1.57, 1.57, .68),
                 colors[0] if herbs else '#fffef3', spoon)
    mound['role'] = 'soft'
    for f in range(release-16, release+18):
        enter = ease(f, release-16, release-5)
        leave = ease(f, release+7, release+17)
        tilt = 2.12*(ease(f, release-7, release+4)-ease(f, release+6, release+14))
        away = 1-enter+leave
        key(spoon, f, (36*away, .24+(11 if herbs else -11)*away, 11.6), (tilt, 0, 0))
        t = ease(f, release-3, release+4)
        key(mound, f, (0, -t, -.09+.27*t))
        scale_at(mound, f, (1-t,)*3)
    for i, (x, y, z) in enumerate(spots):
        start = release-3+2*(i//3)
        tilt = 2.12*ease(start, release-7, release+4)
        x0 = (i%3-1)*.84
        y0, z0 = .24-2.29*cos(tilt), 11.6-2.29*sin(tilt)
        if herbs:
            piece = seasoning_flake(parent, (0, 0, 0), i)
            piece.active_material = mat(colors[i%4])
        else:
            piece = salt_crystal(parent, (0, 0, 0), i)
        _emit(piece, start)
        piece['inside'] = parent['wall']
        for dt in range(10):
            t = dt/9
            key(piece, start+dt, (x0+(x-x0)*t, y0+(y-y0)*t, z0+(z-z0)*t*(.33+.67*t)))
        if dissolve:
            scale_at(piece, dissolve-6, (1,)*3)
            scale_at(piece, dissolve, (0,)*3)
            hidden_at(piece, dissolve, True)
