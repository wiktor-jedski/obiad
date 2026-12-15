"""Peel, halve and quarter three yellow onions on a fixed board."""

from math import pi, sin

from assets.cookware.board import board
from assets.ingredients.garlic import clove
from assets.ingredients.peels import ONION_R, onion
from assets.ingredients.stock_onion import onion_wedge
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import group
from operations.cut import draw
from operations.peel import peel_onion_skin

CENTER = -3.27


def _cut(lane, start, first, last):
    bulb = onion(CENTER-2, lane)
    skin = group('Onion paper', bulb.location)
    peel_onion_skin(skin, start, 1, 11)
    key(skin, start+18, skin.location)
    key(skin, start+27, (-35, lane, 0))
    key(bulb, start+16, bulb.location)
    key(bulb, start+24, (CENTER, lane, 0))
    for obj in bulb.children:
        hidden_at(obj, first-1, False)
        hidden_at(obj, first, True)
    for side in (-1, 1):
        for face in (-1, 1):
            wedge = onion_wedge(face)
            for obj in wedge.children:
                hidden_at(obj, first-1, True)
                hidden_at(obj, first, False)
            for f in range(first, first+16):
                a = -side*pi/2*(1-ease(f, first+8, first+15))
                x = CENTER+side*3.68*ease(f, first, first+8)
                y = lane+side*.37*ease(f, first, first+3)*(1-ease(f, first+8, first+15))
                key(wedge, f, (x, y, ONION_R*abs(sin(a))), (a, 0, 0))
            key(wedge, last, (x, lane, 0), (0, 0, 0))
            key(wedge, last+6, (x+side*.65, lane+.52*face, 0), (0, 0, -.12*side*face))


def quarter_onions(view):
    board()
    for i in range(5):
        clove(loc=(11.82+.61*(i%2), (i-2)*3.12, 0)).rotation_euler.z = .35*sin(2*i+1)
    blade = knife()
    cuts = [(33+11*i, -8.16+i*8.16, 11) for i in range(3)]
    cuts.extend((74+11*i, 8.16-i*8.16, 11) for i in range(3))
    draw(blade, cuts, 8.16, initial_chops=6)
    for i, (hit, lane, _) in enumerate(cuts[:3]):
        _cut(lane, 1+4*i, hit, cuts[5-i][0])
    key(blade, 1, (39, -8.16, 9.1))
    key(blade, 19, (39, -8.16, 9.1))
    for hit, lane, _ in cuts[1:3]:
        key(blade, hit-6, (-1.9, lane, 7.72))
    key(blade, 105, (39, -6.5, 9.4))
    camera((.55, 0, 2.31), 47 if view == 'main' else 51, 42 if view == 'main' else 60, 3)
