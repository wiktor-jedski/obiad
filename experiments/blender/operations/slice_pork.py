"""Draw along a rib, slice the rested loin, and reserve smoked sausage coins."""

from math import pi, sin

from assets.ingredients.pork import (
    BELLY_COUNT,
    BONE_LINE,
    LINK_COUNT,
    LINK_PITCH,
    LINK_RADIUS,
    LOIN_COUNT,
    LOIN_PITCH,
    belly_slice,
    chop,
    chop_slice,
    link_radius,
    rib_bone,
    sausage_slice,
)
from core.motion import ease, key
from operations.cut import draw, spread, station

CHOP_X = -1.6
BONE_REST = (9.5, -2.72, 0)


def debone(view):
    tool = station()
    chop(bone=False).location.x = CHOP_X
    bone = rib_bone()
    draw(tool, [(46, BONE_LINE, 68)], 4.65)
    key(bone, 46, (CHOP_X, 0, 0))
    key(bone, 62, (CHOP_X+1.4, -2.72, 0))
    key(bone, 92, BONE_REST)


def slice_loin(view):
    tool = station()
    rib_bone().location = BONE_REST
    lanes = [(12+i*10, BONE_LINE+(i+1)*LOIN_PITCH, 10) for i in range(LOIN_COUNT-1)]
    draw(tool, lanes, 4.5)
    for i in range(LOIN_COUNT):
        piece = chop_slice(index=i)
        piece.location = CHOP_X, BONE_LINE+(i+.5)*LOIN_PITCH, 0
        remaining = LOIN_COUNT-i-1
        spread(piece, lanes[min(i, len(lanes)-1)][0], remaining*1.42,
               min(.78, remaining*.32), fan=-.79*remaining)
        x, y, z = piece.location
        key(piece, 82, (x, y, z))
        key(piece, 101, (x-5.3, y+1.67, z))


def _reserve(piece, row):
    """Clear the fan sideways, open a gap, then lay the coins cut side up."""
    x, y, z = piece.location
    key(piece, 74, (x, y, z))
    key(piece, 84, (-12.7, y, z))
    key(piece, 94, (-13.6, -10.45+5.25*row, z))
    tilt = piece.rotation_euler.x
    for f in range(94, 103):
        a = tilt+(-pi/2-tilt)*ease(f, 94, 102)
        key(piece, f, (-13.6, -10.45+5.25*row, -LINK_PITCH/2*sin(a)), (a, 0, 0))


def slice_links_and_belly(view):
    tool = station()
    first = -4.5
    lanes = [(9+i*6, first+(i+1)*LINK_PITCH, 6) for i in range(LINK_COUNT-1)]
    draw(tool, lanes, 5.78)
    for x in (-6.35, -1.35):
        for i in range(LINK_COUNT):
            coin = sausage_slice(index=i)
            coin.location = x, first+(i+.5)*LINK_PITCH, 0
            # The rounded ends reach the board only after separation. Lower the
            # smaller end pieces by the difference in radius at their widest point.
            distance = max(0, abs(coin.location.y-1.5)-LINK_PITCH/2)
            low = LINK_RADIUS-link_radius(distance)
            remaining = LINK_COUNT-i-1
            tilt = min(.57, max(0, remaining-2)*.072)
            spread(coin, lanes[min(i, len(lanes)-1)][0], .49*remaining, tilt, low)
            if x < -5 and 3 <= i <= 6:
                _reserve(coin, i-3)
    # The belly is shorter than the links: the first and last cuts trim thinner ends.
    edges = [-3.3, *(lane for _, lane, _ in lanes[1:-1]), 6.3]
    for i in range(BELLY_COUNT):
        front, back = edges[i:i+2]
        piece = belly_slice(start=front+3.3, end=back+3.3)
        piece.location = 3.3, (front+back)/2, 0
        remaining = BELLY_COUNT-i-1
        spread(piece, lanes[min(i+1, len(lanes)-2)][0], .72*remaining,
               min(.84, .137*remaining), fan=.47*remaining)
