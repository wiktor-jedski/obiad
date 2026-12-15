"""Wash soup greens, peel the roots and crosscut them on the stationary board."""

from math import cos, pi, sin

from assets.cookware.basket import basket
from assets.cookware.board import board
from assets.ingredients.bouquet import PARSLEY, leek, root_cut, sprig
from assets.ingredients.peels import CARROT, CELERIAC, skin
from assets.utensils.knife import knife
from assets.utensils.peeler import peeler
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from core.timing import FRAMES
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.peel import _release, _ribbon
from operations.wash_produce import rinse_row


def wash(view):
    first, second, third = basket(), basket(), basket()
    for i, root in enumerate((CARROT, CARROT, PARSLEY, PARSLEY)):
        piece = root_cut(root, 0, first, whole=True, peeled=False)
        piece.rotation_euler.z = pi/2 if i%2 else -pi/2
        piece.location.y = 3.14*(i-1.5)
    celery = root_cut(CELERIAC, 0, second, whole=True, peeled=False)
    celery.rotation_euler.z = pi/2
    celery.location.y = -4.87
    allium = leek(second)
    allium.rotation_euler.z = pi/2
    allium.location.y = 2.94
    for i in range(4):
        leaf = sprig(third, lovage=i == 3)
        leaf.location = (0, (-5.85, -2.02, 1.81, 5.86)[i], 0)
        leaf.rotation_euler.z = pi/2
    # The handles travel outside the jet. Work from the first row of roots to the herbs.
    def travel(f):
        return (4.72-9.44*ease(f, 6, 32)-11.8*ease(f, 32, 46)-6*ease(f, 46, 60)
                -9.56*ease(f, 60, 74)-11.78*ease(f, 74, 97))

    def level(f):
        return -2.7+.51*cos(f*.61)+1.4*ease(f, 37, 46)-1.12*ease(f, 49, 55)-3.08*ease(f, 62, 70)

    rinse_row(1, 97, level)
    cam = camera((0, 0, 1), 44)
    for f in FRAMES:
        y = travel(f)+.36
        for i, tray in enumerate((first, second, third)):
            key(tray, f, (0, y+19*i, -5.82))
        frame_camera(cam, f, (-1, 0, .35), 52, 48 if view == 'main' else 64, 15)


def _quarter_peel(body, start):
    def position(t, s, phase=0):
        r, _, y = CELERIAC.cross_section(.003+.994*t)
        a = (s+.5)*pi/2
        u = ease(phase, t*.7, t*.7+.3)
        x = (r+.06)*sin(a)
        z = (r+.06)*cos(a)
        return (x*(1-u)+(2.4+3*s)*u, y*(1-u)+(-8+1.9*cos(t*6))*u,
                z*(1-u)+(.15+1.4*(1+sin(t*6)))*u+2*sin(pi*u))
    sheet, uv = skin('Celeriac rind', body, CELERIAC.shades, position)
    _release(sheet, uv, start, 10, position)


def peel_and_chunk(view):
    board()
    row = ((CARROT, -13.6), (CARROT, -9.1), (PARSLEY, -4.7), (PARSLEY, -.36), (CELERIAC, 3.3))
    tool = peeler()
    for column, (root, x) in enumerate(row):
        start = 4+column*11
        body = group('Root jacket', (x, 3, 0))
        if root == CELERIAC:
            _quarter_peel(body, start)
        else:
            for side in (-1.5, -.5, .5, 1.5):
                _ribbon(body, root, side, start, 10)
        key(tool, start-2, (x, 6, 9.8), (.16, 0, -.2))
        for k in range(15):
            t = .068+.864*k/14
            r, z, y = root.cross_section(t)
            if root == CELERIAC:
                z, r = 0, root.cross_section(t+.012 if t < .5 else t-.012)[0]
            key(tool, start+k/2, (x, y+3, z+r+.12), (-.18, 0, 0))
        key(tool, start+8, (x, -2.2, 8.44))
        for i in (0, 1):
            piece = root_cut(root, i)
            hit = 72 if column < 3 else 92
            offset = (.25-.5*i)*root.length
            key(piece, hit, (x, 3+offset, 0))
            key(piece, hit+10, (x, 3+offset+1.72*(1-2*i), 0))
    key(tool, 62, (14, 4, 8))
    key(tool, 68, (15, 5, .04), (1.044, 0, 0))
    blade = knife()
    key(blade, 58, (-40, 4, 9))
    # Draw toward the left grip for the first three roots, then return to the right.
    stroke(blade, 72, (-9.1, 3), pi, 2.3, 7.7, 17)
    key(blade, 81, (-5, 2, 10), (0, 0, pi/2))
    stroke(blade, 92, (1.8, 3), 0, 3, 7.7, 17)
    key(blade, 105, (1, 4.8, 6.7))
    cam = camera((0, 0, 3.8), 52)
    for f in FRAMES:
        turn = ease(f, 66, 81)-ease(f, 81, 93)
        frame_camera(cam, f, (-6*ease(f, 59, 67)+6*ease(f, 77, 89), 3+3*turn, 4.8),
                     53+17*turn, 40 if view == 'main' else 55)
