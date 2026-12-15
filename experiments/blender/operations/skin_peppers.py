"""Roast cut-side down, steam under glass, strip the skins and slice the flesh."""

from math import cos, pi, sin

from assets.appliances.oven import oven
from assets.cookware.board import board
from assets.cookware.glass_lid import SEAT, glass_lid
from assets.cookware.parchment import PAPER, lined_sheet
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.pepper_halves import HEIGHT, half
from assets.ingredients.roasted_pepper import PITCH, ribbon, roasted
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.timing import FRAMES
from effects.steam import steam
from operations.crosscuts import stroke
from operations.crostini import frame_camera
from operations.roast_peppers import rack


def _position(i):
    return (1-i//2)*11.76, 11.6*(i%2-.5), PAPER


def bake_halves(view):
    _, door = oven()
    tray = lined_sheet()
    cam = camera((0, 0, 0), 62)
    for i in range(6):
        x, y, z = _position(i)
        fresh = half('Red pepper')
        fresh.parent = tray
        for f in range(1, 23):
            a = pi*ease(f, 1+i, 17+i)
            # Rotate around the centre of the shell rather than the bottom tangent.
            key(fresh, f, (x-.5*HEIGHT*sin(a), y, z+HEIGHT*(1-cos(a))/2+4.4*sin(a)),
                (0, a, 0))
        hidden_at(fresh, 53, False)
        hidden_at(fresh, 54, True)
        cooked = roasted(tray)
        cooked.location = x, y, z
        for part in cooked.children:
            hidden_at(part, 53, True)
            hidden_at(part, 54, False)
    for f in FRAMES:
        rack(cam, door, tray, view, f, ease(f, 25, 43)-ease(f, 74, 94),
             ease(f, 44, 52)-ease(f, 63, 73), ease(f, 14, 29)-ease(f, 83, 101))


def steam_halves(view):
    tray = lined_sheet()
    tray.location = -20, 0, SEAT
    pan = pot(17)
    for i in range(6):
        start = 2+9*i
        x, y, z = _position(i)
        z += tray.location.z
        piece = roasted()
        piece['inside'] = pan['wall']
        end = (17+6.78*(.5-i%2), 0, POT_FLOOR+2.28*(i//2))
        for f in range(start, start+28):
            rise = ease(f, start, start+7)
            t = ease(f, start+6, start+19)
            settle = ease(f, start+19, start+27)
            key(piece, f, (x-20+(end[0]-x+20)*t, y*(1-t),
                           z+(10.1-z)*rise+(end[2]-10.1)*settle))
    cover = glass_lid()
    key(cover, 70, (56, 4, 17))
    key(cover, 82, (17, 0, 11))
    key(cover, 92, (17, 0, SEAT))
    for i in range(3):
        plume = steam(pan, -4.2, 3.1, SEAT+1.98, 6+i, 2*i)
        scale_at(plume, 89, (0,)*3)
        scale_at(plume, 99, (1,)*3)
    cam = camera((0, 0, 0), 80)
    for f in FRAMES:
        t = ease(f, 55, 96)
        frame_camera(cam, f, (-5+22*t, 0, 7-t), 81-43*t, 44 if view == 'main' else 59, 2)


def skin_halves(view):
    board()
    camera((0, 0, 3.4), 45, 37 if view == 'main' else 56, 6)
    for i in range(6):
        side = 1 if i%2 else -1
        flesh = roasted(peel=(3+i*12, side*8.15))
        flesh.location = 4*side, 8.44*(i//2-1), 0
        flesh.rotation_euler.z = 0


def cut_strips(view):
    board()
    camera((0, 0, 3.4), 48, 41 if view == 'main' else 56, 4)
    tool = knife()
    key(tool, 1, (-4.2, -6.83, 4.2))
    for row in range(3):
        y = 8.18*(row-1)+.64
        hits = [9+30*row+6*i for i in range(5)]
        for i, hit in enumerate(hits):
            stroke(tool, hit, (-2, y+(i-2)*PITCH), 0, 2.71, 3.9, 6)
        for side in (-1, 1):
            x = -2.25+4.51*side
            for i in range(6):
                strip = ribbon(i)
                hit = hits[min(i, 4)]
                lane = y+(i-2.5)*PITCH
                key(strip, hit, (x, lane, 0), (0, 0, pi/2))
                key(strip, hit+5, (x+side*(5-i)*.51, lane-.25*(5-i), 0))
                key(strip, 99, strip.location)
                key(strip, 105, (strip.location.x+side*2.15, strip.location.y, 0))
    key(tool, 105, (-3, 10.1, 4.4))
