"""Draw-cut fresh peppers and soft tomatoes; reserve whole sprigs before chopping."""

from math import cos, sin

from assets.containers.tin import RADIUS, tin
from assets.ingredients import chile_rings, coriander, plum_tomato
from core.motion import ease, key
from core.primitives import arc, cyl, tube
from effects.liquids import liquid
from operations.cut import draw, spread, station


def chop_chiles(view):
    tool = station()
    pitch = chile_rings.PITCH
    strikes = [(11+11*i, -1.32+pitch*i, 11) for i in range(8)]
    draw(tool, strikes, 4.65)
    for lane, x in enumerate((-6.57, -2.13, 2.26)):
        for i in range(9):
            piece = chile_rings.chile_ring(i)
            hit = strikes[min(i, 7)][0]
            gap = (8-i)*(1.23+.065*i)
            y = -1.32+pitch*(i-.5)
            fan = (lane-1)*(8-i)*.94
            points = [(p.y, p.z) for part in piece.children
                      for p in (part.matrix_basis @ v.co for v in part.data.vertices)]
            radius = sum(chile_rings.RADII[i:i+2])/2
            # Keep the low point on the board through the roll.
            for f in range(hit, hit+12):
                shift = ease(f, hit, hit+6)
                tilt = -min(1.47, (8-i)*.76)*ease(f, hit+3, hit+9)
                height = -min(b*sin(tilt)+c*cos(tilt) for b, c in points)
                key(piece, f, (x+fan*shift, y-gap*shift+radius*sin(tilt), height), (tilt, 0, 0))


def chop_tomatoes(view):
    tool = station()
    can = tin(plum_tomato.JUICE)
    can.location = 12.06, -6.72, 0
    level = plum_tomato.LEVEL
    liquid(cyl('Reserved juice', (0, 0, (level+.22)/2), RADIUS-.01, level-.22, plum_tomato.JUICE,
               parent=can, n=64))
    liquid(tube('Juice glint', arc(4.1, 1.1, 2.7, level), .092, '#ff9972', can))
    pitch = plum_tomato.PITCH
    strikes = [(16+21*i, .53+pitch*i, 21) for i in range(4)]
    draw(tool, strikes, 4.6)
    for x, direction in ((-5.67, -1), (.56, 1)):
        for i in range(5):
            for side in (-1, 1):
                piece = plum_tomato.plum_piece(i, side)
                piece.location = x, .53+pitch*(i-.5), 0
                gap = (4-i)*2.12+.31*sin(i+side)*min(1, 4-i)
                fan = (4-i)*(.85*direction-.28)+side*(.66+.29*cos(i+side))
                spread(piece, strikes[min(i, 3)][0], gap, .48 if gap else 0,
                       delay=2 if i == 4 else 0, fan=fan)


def reserve_and_chop(view):
    tool = station()
    for i in range(3):
        sprig = coriander.coriander(i, garnish=True)
        start = 2+3*i
        y = 4.14*(i-1)
        key(sprig, start, (5.91, y, 0), (0, 0, -.09))
        key(sprig, start+8, (9.13, y, 1.01), (0, 0, -.19))
        key(sprig, start+17, (12.74+.7*cos(i*2), y+.14*i, 0), (0, 0, .13*(i-1)))
    pitch = coriander.PITCH
    strikes = [(34+12*i, -2.6+pitch*i, 12) for i in range(6)]
    draw(tool, strikes, 3.42, initial_chops=len(strikes))
    key(tool, 23, (-1.9, 3.82, 3.91))
    for column, x in enumerate((-6.17, -2.04, 2.09)):
        for i in range(7):
            piece = coriander.coriander(i+column)
            hit = strikes[min(i, 5)][0]
            y = -2.6+(i-.5)*pitch
            key(piece, hit, (x, y, 0), (0, 0, 0))
            dx = (column-1)*(1.08+.73*(6-i))+.33*sin(i*2+column)
            key(piece, hit+7, (x+dx, y-1.11*(6-i), 0), (0, 0, .5*sin(3*column+1.79*i)))
