"""A 2.5 cm slab of cured belly. Cut faces sample the original fat seams."""

from math import cos, sin

from core.materials import tint
from core.primitives import group, sections

PITCH = 2.5
ROWS, COLS = 3, 5


def layers(*, cooked=False, browning=False):
    raw = ('#d94150', '#fff0d6', '#c73543', '#ffdab6', '#e76258')
    fried = ('#aa492d', '#ffd69a', '#b34b36', '#f0b470', '#cf6440')
    if browning:
        return [tint(a, [(46, a), (98, b)]) for a, b in zip(raw, fried)]
    return fried if cooked else raw


def slab(parent, colors, row, col, rows=1, cols=1):
    piece = group('Cured pork', parent=parent)
    piece['body'] = piece.name
    for k, color in enumerate(colors):
        rings = []
        for j in range(3*rows+1):
            y = (row+j/3)*PITCH
            band = []
            for i in range(cols*4+1):
                x = (col+i/4)*PITCH
                wave = .18*sin(1.7*x+.84*y)+.105*cos(1.67*y-x)
                levels = (0, .54+wave, 1.01+.64*wave, 1.77-wave, 2.22-.38*wave, PITCH)
                band.append([(x-(col+cols/2)*PITCH, y-(row+rows/2)*PITCH, z)
                             for z in levels[k:k+2]])
            rings.append([pair[0] for pair in band]+[pair[1] for pair in reversed(band)])
        sections('Pancetta', rings, color, piece, .053)
    return piece
