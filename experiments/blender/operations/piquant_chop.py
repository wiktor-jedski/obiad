"""Mince garlic separately, then crosscut pitted fruit, buds and dry pods."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.aromatic_cuts import MINCE_PITCH, minced
from assets.ingredients.capers import cut_bud
from assets.ingredients.dried_chile import PITCH, pod_ring
from assets.ingredients.olive_sections import CUTS, SKIN, olive
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from operations.cut import draw


def _cloves(hits):
    for c in range(5):
        x = -7.47+2.99*c
        for i in range(6):
            hit = hits[min(i, 4)][0]+(2 if i == 5 else 0)
            y = -6.61+i*MINCE_PITCH
            for j in range(4):
                piece = minced((x, y, 0), i, 6, j, 4, ginger=False)
                key(piece, hit, (x, y, 0))
                dx = (c-2)*1.95+(j-1.5)*.38+.06*cos(c+i+j)
                key(piece, hit+7, (x+dx, -10.94+i*.82+.074*sin(c+i+j), 0))


def _olives(hits):
    for i in range(9):
        section = i%3
        hit = hits[i if section < 2 else i-1][0]
        if section == 2:
            hit += 2
        for col in range(4):
            piece = olive(section=section)
            x, y = -7.61+col*2.14, 1.6+(i-section+1)*PITCH
            dx = -5.8+1.66*col+.28*sin(col+2*i)
            for f in range(hit, hit+10):
                shift = ease(f, hit, hit+7)
                angle = -pi/2-(.38+.064*sin(col+i))*ease(f, hit+4, hit+9)
                # Roll on the lower tangent as the cut face turns toward the cook.
                skin = SKIN[CUTS[section]:CUTS[section+1]+1]
                z = max(r*abs(sin(angle))-h*cos(angle) for r, h in skin)
                key(piece, f, (x+dx*shift, y-.81*(8-i)*shift, z), (angle, 0, 0))


def _buds(hits):
    for i in (0, 3, 6):
        hit, lane, _ = hits[i]
        for col in range(3):
            x = .4+col*1.04
            for side in (-1, 1):
                half = cut_bud(None)
                key(half, hit, (x, lane, .44), (-side*pi/2, 0, 0))
                key(half, hit+8, (x+col*.57, lane-.81*(8-i)+side*.6, .44), (-side*pi/2, 0, 0))


def chop_condiments(view):
    board()
    blade = knife()
    garlic = [(8+i*7, -6.61+(i+.5)*MINCE_PITCH, 7) for i in range(5)]
    hits = [(45+i*7, 1.6+(i+.5)*PITCH, 7) for i in range(8)]
    draw(blade, garlic+hits, 3.6, initial_chops=len(garlic+hits))
    _cloves(garlic)
    _olives(hits)
    _buds(hits)
    for col, x in enumerate((3.91, 5.34)):
        for i in range(9):
            hit = hits[min(i, 7)][0]
            ring = pod_ring(None, i)
            y = 1.6+i*PITCH
            key(ring, hit, (x, y, 0))
            key(ring, hit+8, (x+3.46+col*1.4+.37*sin(i+col), y-.81*(8-i), 0))
    camera((.5, 0, 3.5), 47, 45 if view == 'main' else 62, 7)
