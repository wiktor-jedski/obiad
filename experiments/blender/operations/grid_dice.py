"""Draw through the long axis, rotate the batons, then draw across them."""

from math import pi, sin

from assets.ingredients.dicing_grid import dice
from core.materials import mat
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw, station


def dice_in_strips(view, *, chicken=False):
    tool = station()
    if chicken:
        # Distinguish the dedicated raw-meat board from the wooden prep board.
        import bpy
        bpy.data.objects['Maple'].active_material = mat('#e0eeee')
        bpy.data.objects['End grain'].active_material = mat('#9e353b')
        bpy.data.objects['Juice groove'].active_material = mat('#c05858')
    # Lay the two halves of the peeled carrot flat before cutting the batons.
    foods = (-3.72, 3.72) if chicken else (-2.45, 2.45)
    width, rows, columns = (1.5, 8, 4) if chicken else (1.09, 12, 3)
    first, period = (56, 6) if chicken else (45, 5)
    long = [(8+i*6, y+(k-columns/2)*width, 6)
            for i, (y, k) in enumerate((y, k) for y in foods for k in range(1, columns))]
    across = [(first+i*period, 1.47+width*(i+1-rows/2), period) for i in range(rows-1)]
    draw(tool, long+across, 4.74)
    strips = group('Quarter turn')
    for f in range(long[-1][0]+2, first-2):
        t = ease(f, long[-1][0]+3, first-4)
        key(strips, f, (-1.35, 1.47*t, 0), (0, 0, pi/2*t))
    for n, lane in enumerate(foods):
        for col in range(columns):
            c = col-(columns-1)/2
            hit = long[(columns-1)*n+min(col, columns-2)][0]
            for row in range(rows):
                piece = dice(strips, row, col, rows, columns, width, chicken=chicken)
                x, y = width*(row-(rows-1)/2), lane+width*c
                key(piece, hit, (x, y, 0))
                y -= .13*(columns-1-col)
                key(piece, hit+4, (x, y, 0))
                cut = across[min(row, rows-2)][0]
                key(piece, cut, (x, y, 0))
                free = rows-row-1
                # Fan both banks outward, preserving the gap between them.
                width_step = .42 if chicken else .46
                side = (lane*.2+c*width_step)*(free+1)**.75
                dy = side+(.41 if chicken else .72)*sin(2.42*row)+.12*sin(1.31*row+col)
                key(piece, cut+6, (x-free*(.93 if chicken else .62), y+dy, 0))
