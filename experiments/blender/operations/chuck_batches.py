"""Four batches of chuck, from the frying surface to the deep enamel pot."""

from math import sin

from assets.appliances.hob import Heat
from assets.cookware.pot import STOCK_FLOOR, stockpot
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.stew_beef import chuck_finish, chunk
from assets.utensils.serving_skimmer import serving_skimmer
from assets.utensils.slotted_turner import THICKNESS
from core.camera import camera
from core.motion import ease, key
from effects.frying import pan_steam, sizzle
from operations.deglaze import fond
from operations.preheat import skillet_hob

POT_X = 32
POT_Z = 5.2
STEP = 3.04
HEIGHT = 2.64
LIP = 8.95
CENTER = 4.65
CARRY = 13.17


def load(pot=None):
    """The same two layers, including the orientation of each cut, persist in the broth."""
    for batch in range(4):
        start = 1+26*batch
        mat = chuck_finish((start+5, start+11) if pot is None else None,
                           cooked=pot is not None, variant=batch)
        for i in range(8):
            col, row = divmod(i, 2)
            piece = chunk(batch*8+i, mat, pot, cooked=True)
            dx, dy = STEP*(col-1.5), STEP*(row-.5)
            piece.location = (dx, dy+STEP*(-1)**batch, STOCK_FLOOR+.012+HEIGHT*(batch//2))
            piece.rotation_euler.z = .063*sin(batch*8+i)
            if pot is None:
                _transfer(piece, start, dy)
            else:
                piece['inside'] = pot['wall']


def _spoon_pose(t, lane):
    lower = ease(t, 0, 6)
    reach = ease(t, 7, 11)
    lift = ease(t, 11, 14)
    travel = ease(t, 14, 18)
    withdraw = ease(t, 18, 20.5)
    back = ease(t, 21, 26)
    y = -1.44+(LIP+1.44)*reach+(lane-CENTER)*travel-8.3*withdraw
    z = CARRY+(FLOOR-CARRY)*(lower-lift)
    return POT_X*(travel-back), y+(-1.44-y)*back, z


def _transfer(piece, start, dy):
    dx, y, z = piece.location
    lane = y-dy
    # The leading bevel lifts the front row first. Draw the spoon back above
    # the rim before each row drops; neither row moves sideways in flight.
    if start > 1:
        key(piece, 1, (dx-43-2*(start-4), CENTER+dy, FLOOR+11.7))
    for n in range(max(-6, 2-2*start), 53):
        t = n/2
        f = start+t
        x, edge, h = _spoon_pose(t, lane)
        rise = ease(edge, CENTER+dy-2.25, CENTER+dy-1.45) if t <= 11 else 1
        pos_y = CENTER+dy+(lane-CENTER)*ease(t, 14, 18)
        if t < 5:
            arrival = (t+3)/8
            x -= 43*(1-arrival)**2
            height = FLOOR+11.7*(1-arrival*arrival)
        elif t <= 18:
            height = h+THICKNESS*rise
        else:
            fall = ease(t, 20 if dy > 0 else 20.5, 25.5)
            height = CARRY+THICKNESS+(POT_Z+z-CARRY-THICKNESS)*fall
            x = POT_X
        key(piece, f, (x+dx, pos_y, height))


def sear_batches(view):
    pan = skillet()
    pan.rotation_euler.z = -.81
    skillet_hob(pan, Heat.MEDIUM)
    hot_oil(pan)
    fond(pan, searing=True)
    pan_steam(pan, warming=False)
    sizzle(pan, 4, 101, .63)
    stockpot(POT_X).location.z = POT_Z
    spoon = serving_skimmer()
    for batch in range(4):
        for n in range(53):
            key(spoon, 1+26*batch+n/2, _spoon_pose(n/2, STEP*(-1)**batch))
    load()
    camera((13, 3.9, 4.4), 80, 68 if view == 'main' else 76, -15)
