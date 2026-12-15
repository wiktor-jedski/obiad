"""Chop a small bunch, mash soft butter and refrigerate it in the mixing dish."""

from math import pi, sin

from mathutils import Vector

from assets.appliances.refrigerator import refrigerator
from assets.cookware.dipping_dish import FLOOR, dipping_dish
from assets.ingredients.chives import PITCH, chive
from assets.ingredients.herb_butter import compound
from assets.utensils.fork import fork
from core.camera import camera
from core.motion import key, scale_at
from operations.cut import draw, station


def chop_herbs(view):
    tool = station()
    strikes = [(10+9*i, PITCH*(i-2), 9) for i in range(10)]
    draw(tool, strikes, 3.2, initial_chops=10)
    for lane in range(-5, 6):
        for i in range(11):
            hit = strikes[min(9, i)][0]
            piece = chive(lane)
            x, y = -1.9+.521*lane, PITCH*(i-2.5)
            key(piece, hit, (x, y, .25), (pi/2, 0, 0))
            n = 10-i
            dx = .115*(n+1)*lane+.067*sin(2*i+lane)
            dy = -.72*n+.14*sin(i+lane*1.72)
            key(piece, hit+3, (x+.5*dx, y+.5*dy, .44), (pi/4, 0, 0))
            key(piece, hit+7, (x+dx, y+dy, .263), (0, 0, 0))


def mash_butter(view):
    from assets.ingredients.garlic import crushed

    bowl = dipping_dish()
    garlic = crushed((0, 0, FLOOR), cloves=2)
    # The garlic flattens under the softened pat and blends into it.
    garlic['role'] = 'soft'
    scale_at(garlic, 21, (1, 1, 1))
    scale_at(garlic, 57, (1.36, 1.36, .12))
    compound(bowl, (0, 0, FLOOR), mash=True)
    tool = fork()
    for i, lane in enumerate((0, 1, -.82, 0)):
        hit = 35+20*i
        key(tool, hit-11, (-2, lane, 5-.34*i), (0, -.74, .06))
        key(tool, hit-3, (-2.23, lane, 1.04), (0, -.34, 0))
        key(tool, hit, (-1, lane, .77), (0, -.31, 0))
        key(tool, hit+5, (.06, lane, 1.23), (0, -.51, .07))
    key(tool, 1, (4, -3, 5.2), (0, -.55, .1))
    key(tool, 105, (3, 1, 4), (0, -.55, .1))
    camera((4.8, 0, 2.64), 32, 46 if view == 'main' else 64, 8)


def chill_butter(view):
    refrigerator()
    bowl = dipping_dish()
    compound(bowl, (0, 0, FLOOR))
    key(bowl, 1, (-11, -18, 5.2))
    key(bowl, 31, (-3, -11, 5.7))
    key(bowl, 70, (0, 13, 2))
    key(bowl, 85, (0, 14, 0))
    cam = camera((-2, -4, 6), 55, 22 if view == 'main' else 29, -9)
    key(cam, 16, cam.location)
    cam.data.keyframe_insert('ortho_scale', frame=16)
    key(cam, 101, cam.location+Vector((2, 17, -3)))
    cam.data.ortho_scale = 35
    cam.data.keyframe_insert('ortho_scale', frame=101)
