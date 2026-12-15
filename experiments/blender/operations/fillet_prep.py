"""Take a fillet off the cold shelf, trim the side seam and cut thin strips."""

from math import cos, pi, sin

from mathutils import Vector

from assets.appliances.refrigerator import refrigerator
from assets.containers.food_box import BATH, FLOOR, container
from assets.cookware.board import board
from assets.ingredients.tenderloin import RAW, SEAM, TOP, fillet, strip, trimmings
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw, spread, station
from operations.pat_dry import pat_dry


def take_out(view):
    refrigerator()
    tray = container(BATH)
    fillet(tray, (0, 0, FLOOR))
    trimmings(tray, (0, 0, FLOOR))
    key(tray, 1, (0, 13.4, 0))
    key(tray, 17, (0, 13.4, 1.84))
    key(tray, 58, (0, -6.3, 2.45))
    key(tray, 99, (-6, -29, 4.12), (0, 0, -.16))
    cam = camera((0, 7, 5), 56, 20 if view == 'main' else 26, -7)
    key(cam, 9, cam.location)
    key(cam, 57, cam.location+Vector((0, -13.3, 1)))
    key(cam, 99, cam.location+Vector((-6, -22.7, 1)))
    cam.data.keyframe_insert('ortho_scale', frame=40)
    cam.data.ortho_scale = 45
    cam.data.keyframe_insert('ortho_scale', frame=100)


def dry_beef(view):
    board()
    fillet()
    trimmings()
    pat_dry((0, 0, TOP+.11))
    camera((.5, 0, 3.14), 47, 35 if view == 'main' else 43, 12)


def trim(view):
    tool = station()
    fillet(loc=(-2.8, 1, 0))
    fat = trimmings(loc=(-2.8, 1, 0))
    lane = SEAM+1
    # The tip enters at the tail. Pull through the seam before rolling it off.
    key(tool, 1, (-6, lane-2, 6.1))
    key(tool, 20, (-6, lane, 4.46), (0, -.2, 0))
    key(tool, 36, (-4.8, lane, 2.58), (0, -.3, 0))
    key(tool, 48, (-2.8, lane, 1.78), (0, -.2, 0))
    key(tool, 55, (.7, lane, .82), (0, -.08, 0))
    key(tool, 60, (1.1, lane, .015), (0, 0, 0))
    key(tool, 79, (.7, lane, 6.2))
    key(tool, 105, (-4, lane+6, 6.35))
    points = [v.co for obj in fat.children if obj.type == 'MESH' for v in obj.data.vertices]
    for f in range(60, 99):
        a = pi*.5*ease(f, 67, 93)
        z = -min(p.y*sin(a)+p.z*cos(a) for p in points)
        key(fat, f, (-2.8+3*ease(f, 71, 98), 1-4*ease(f, 60, 91), z*ease(f, 60, 68)), (a, 0, 0))


def cut_strips(view):
    tool = station()
    strikes = [(11+10*i, -2+i, 10) for i in range(9)]
    draw(tool, strikes, 3.9)
    for column, x in enumerate((-5.38, .48)):
        for i in range(10):
            piece = group('Cross-grain cut', (x, i-2.5, 0))
            strip(i+column, RAW, piece, board_cut=True)
            n = 9-i
            spread(piece, strikes[min(i, 8)][0], .77*n, 0, fan=(2*column-1)*.52*n)
