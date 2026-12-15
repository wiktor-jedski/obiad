"""Wash a row of soup vegetables and rinse the leek down to its heart."""

from math import sin, sqrt

from assets.ingredients.board_cuts import vegetable_round
from assets.ingredients.peels import CARROT, CELERIAC, onion
from assets.ingredients.root_shreds import PARSLEY, open_leek
from core.camera import camera
from core.materials import mat
from core.motion import ease, key
from core.timing import FRAMES
from operations.cut import draw, spread, station
from operations.peel import peel_onion_skin, peel_roots
from operations.wash_produce import rinse_row


def wash(view):
    row = ((CARROT, 10), (CARROT, 24), (PARSLEY, 38), (CELERIAC, 52))
    produce = []
    for root, center in row:
        body = root.peeled(0,0)
        body.children[0].active_material = mat(root.shades[0])
        body.children[0].name = 'Unwashed '+root.name
        produce.append((body, center))
    bulb = onion(0,0)
    for part in bulb.children:
        part.active_material = mat('#bc6626')
    leek, layers = open_leek()
    produce.extend(((bulb,66),(leek,80)))

    def offset(f):
        return min(85, f)*.83-5*ease(f,85,96)

    def height(f):
        for root, center in row:
            t = .5+(offset(f)-center*.83)/root.length
            if 0 < t < 1:
                r, z, _ = root.cross_section(t)
                return r+z
        d = abs(offset(f)-66*.83)
        if d < 3.42:
            return 3.42+sqrt(3.42**2-d**2)
        if abs(offset(f)-80*.83)<4.95:
            return 3.52-1.11*ease(f,77,85)
        return .06

    rinse_row(1,96,height)
    for body, center in produce:
        for f in FRAMES:
            key(body, f, (.22*sin(.48*f), .36+offset(f)-center*.83, 0))
    for layer in layers:
        for f, value in ((73,0),(84,1),(96,1),(105,0)):
            layer.value = value
            layer.keyframe_insert('value', frame=f)
    camera((-1,0,4.9), 34, 36 if view=='main' else 54, 27)


def peel(view):
    peel_roots(view, row=((CARROT,-16),(CARROT,-11),(PARSLEY,-5.7),(CELERIAC,2.1)))
    peel_onion_skin(onion(11.25,1), start=77, stagger=2, duration=13)


def rounds(view):
    tool = station()
    strikes = [(11+i*12,-1.2+i*1.1,12) for i in range(8)]
    draw(tool, strikes, 4.7)
    for i in range(9):
        piece = vegetable_round((2,-1.75+1.1*i,0), i//3, leek=True)
        spread(piece, strikes[min(7,i)][0], 1.09*(8-i), min(.56,(8-i)*.24), fan=-1.24*(8-i))
