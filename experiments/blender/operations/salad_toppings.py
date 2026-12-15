"""Break walnut halves by hand and dice a slab into even salad cubes."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.blue_cheese import PITCH, blue_cheese_material, cheese_cube
from assets.ingredients.walnut import walnut_piece
from core.camera import camera
from core.motion import ease, key
from operations.cut import draw, station


def crack_walnuts(view):
    board()
    camera((0, 0, 1.26), 22, 46 if view == 'main' else 64, 7)
    for i, (x, y) in enumerate(((-5.3, 2.4), (.12, 2.51), (5.67, 2.37), (-2.82, -2.57), (2.79, -2.14))):
        start = 2+18*i
        for sx in (-1, 1):
            for sy in (-1, 1):
                kernel = walnut_piece(i, sx, sy)
                base = min(v.co.z for v in kernel.data.vertices)
                for f in range(start, start+23):
                    up = ease(f, start, start+6)
                    split = ease(f, start+6, start+11)
                    snap = ease(f, start+10+sx, start+15+sx)
                    land = ease(f, start+14+sx, start+20+sx)
                    a = .16*sin(2*i+1)+.19*sy*sx*snap
                    dx = sx*(.69+.14*cos(i+sy))*split
                    dy = sy*(.83+.18*sin(sx+i))*snap
                    key(kernel, f, (x+dx, y+dy, 2.48*(up-land)-base),
                        (sy*.63*(snap-land), -sx*.41*(split-land), a))


def dice_cheese(view):
    tool = station()
    lengthwise = [(11+10*i, 1.25+(i-1)*PITCH, 10) for i in range(3)]
    across = [(55+13*i, 1+(i-1.5)*PITCH, 13) for i in range(4)]
    draw(tool, [*lengthwise, *across], 4.84)
    material = blue_cheese_material()
    for i in range(4):
        for j in range(5):
            cube = cheese_cube(material)
            z = (PITCH-.014)/2
            x, y = (j-2)*PITCH, (i-1.5)*PITCH
            hit = lengthwise[min(i, 2)][0]
            key(cube, hit, (x-1.7, y+1.25, z))
            y -= (3-i)*.32
            key(cube, hit+4, (x-1.7, y+1.25, z))
            for f in range(36, 49):
                u = ease(f, 36, 48)
                a = u*pi/2
                key(cube, f, (-1.7+x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)+1.25-.25*u, z), (0, 0, a))
            hit = across[min(3, j)][0]
            key(cube, hit, cube.location, (0, 0, pi/2))
            key(cube, hit+8, (-1.7-y+(1.5-i)*(.54+.45*(4-j)), x+1-1.19*(4-j)+.32*sin(i+j), z),
                (0, 0, pi/2+.24*sin(i*3+j)))
