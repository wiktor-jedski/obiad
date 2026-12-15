"""Dress two gutted fish on parchment and slide the lined tray onto the rack."""

from math import sin

from assets.appliances.oven import oven
from assets.cookware.parchment import PAPER, lined_sheet
from assets.ingredients.gilthead import surface
from assets.ingredients.rosemary import rosemary
from assets.utensils.herb_tongs import herb_tongs
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import ball
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.bream_prep import LANES
from operations.bream_seasoning import seasoned
from operations.roast_peppers import rack
from operations.spice_mix import pour_tablespoon

JUICE = '#ffe576'


def _sprig(fish, inside, state, start=None):
    x, y, length = (-2.21, -2.76, 5.94) if inside else (-1.25, 1.91, 9.18)
    z = surface(x, y)
    shoot = rosemary(fish, length=length, height=lambda dx: surface(x+dx, y)-z, state=state)
    shoot.location = (x, y, z)
    if start is None:
        return
    # Pinch the stem at its cut end. Ease the grip just above the pocket,
    # letting the shoot settle under gravity when the pads part.
    tool, arms = herb_tongs()
    tool.parent = fish
    tool['body'] = tool.name
    grip = x-length/2+.1
    for f in range(start, start+27):
        t = f-start
        reach = 1-ease(t, 0, 10)
        lift = ease(t, 16, 23)
        spread = ease(t, 12, 16)
        drop = min(1, max(0, (t-13)/3))**2
        release = 2.15 if inside else 1.1
        dz = release+4.4*(1-ease(t, 6, 12))
        dx = -31*reach
        key(shoot, f, (x+dx, y+1.6*reach, z+dz-release*drop))
        key(tool, f, (grip+dx-30*ease(t, 20, 26), y+1.6*reach,
                      surface(grip, y)+dz-.105+6*lift))
        for sign, arm in arms:
            key(arm, f, rot=(-sign*(.103-.033*spread-.07*lift), 0, 0))


def dressed(i, tray, *, state='oiled', placing=False, juice=False):
    fish = seasoned(i, tray, state=state)
    fish.location = (0, LANES[i], PAPER)
    for j in range(2):
        _sprig(fish, not j, state, (1+50*i+24*j) if placing else None)
    if placing or state in ('baked', 'baking'):
        return fish
    start = 15+47*i
    if juice:
        pour_tablespoon('Lemon juice', JUICE, (-1, LANES[i]+2.03, 10.1),
                        lambda f: PAPER+surface(-1, -.32), start, start+21)
    for j in range(15):
        x = -1+1.49*sin(2.4*j)
        y = -.32+.66*sin(1.7*j)
        drop = liquid(ball('Lemon beads', (x, y, surface(x, y)), (.33, .24, .12), JUICE, fish))
        if juice:
            f = start+5+j
            scale_at(drop, f, (0,)*3)
            scale_at(drop, f+3, (1,)*3)
    return fish


def stuff(view):
    tray = lined_sheet()
    for i in range(2):
        dressed(i, tray, placing=True)
    camera((0, 3.08, 4.5), 46, 66 if view == 'main' else 73, 0)


def lemon(view):
    tray = lined_sheet()
    for i in range(2):
        dressed(i, tray, juice=True)
    camera((0, 1.9, 3.1), 51, 49 if view == 'main' else 66)


def bake(view):
    _, door = oven()
    tray = lined_sheet()
    for i in range(2):
        fish = dressed(i, tray, state='baking')
        for j in range(2):
            curl = steam(fish, -4+6*j, 0, 4.27, 4.53, j+i*2)
            for f, size in ((61, 0), (78, 1)):
                scale_at(curl, f, (size,)*3)
    cam = camera((0, 0, 0), 62)
    for f in FRAMES:
        rack(cam, door, tray, view, f, ease(f, 11, 34)-ease(f, 72, 96),
             ease(f, 35, 44)-ease(f, 61, 71), ease(f, 1, 16)-ease(f, 89, 104))
