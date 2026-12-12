"""Dress a plated portion of curry, then bring it forward to serve."""

from math import cos, pi, sin, tau
from random import Random

from mathutils import Vector

from assets.cookware.plate import FLOOR, plate
from assets.ingredients import chile_rings, coriander, plum_tomato
from assets.ingredients.tikka import chicken_tikka
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import mat
from core.motion import ease, key
from core.primitives import arc, group, lathe, mesh, tube
from core.timing import FRAMES
from effects.liquids import liquid
from effects.steam import steam
from operations.slide import slide
from operations.tomato_curry import CREAMY

LEVEL = 2.34


def _seasoning(dish):
    """Tiny glints of oil and crushed spice caught at the surface of the sauce."""
    rng = Random(31)
    verts, faces = [], []
    for i in range(126):
        x, y = rng.uniform(-8.1, 8.1), rng.uniform(-8.1, 8.1)
        if x*x+y*y > 64:
            continue
        start = len(verts)
        size = rng.uniform(.081, .235)
        for j in range(6):
            a = tau*j/6
            verts.append((x+size*cos(a), y+size*(.55*sin(a)+.32*sin(i)*cos(a)), LEVEL+.015))
        faces.append(tuple(range(start, start+6)))
    specks = liquid(mesh('Spice flecks', verts, faces, '#ffa534', parent=dish))
    for color in ('#ba4417', '#52862d', '#ffbc57'):
        specks.data.materials.append(mat(color))
    for face in specks.data.polygons:
        face.material_index = face.index%4


def _portion(dish, food):
    profile = [(0, FLOOR), (9.91, FLOOR), (10.56, .73), (10.61, .91),
               (10.36, 1.34), (9.92, 1.91), (9.18, 2.28), (8.54, LEVEL), (0, LEVEL)]
    sauce = liquid(lathe('Creamy tomato gravy', profile, CREAMY, parent=dish, n=96))
    for v in sauce.data.vertices:
        x, y, z = v.co
        r = 1+.028*sin(.73*x+.42*y)+.017*cos(1.38*y-.4*x)
        v.co = x*r, y*r, z
    for a, length in ((1.24, .33), (2.46, .74), (3.76, .25), (5.74, .36)):
        liquid(tube('Sauce glint', arc(8.42, a, a+length, LEVEL+.018), .078, '#ffc264', dish))
    _seasoning(dish)
    chunks = [(-6.48, -2.76), (-5.05, 2.21), (-2.67, 6.6), (2.6, 5.3),
              (5.71, 2.04), (6.64, -2.38), (-1.46, -5.46)]
    for i, (x, y) in enumerate(chunks):
        piece = chicken_tikka(food, i)
        piece.location = x, y, FLOOR
        piece.rotation_euler.z = 2.58*i
    for i, (x, y) in enumerate(((-8.3, .64), (8.47, -.03), (2.87, -7.09))):
        index = 3+2*i
        ring = chile_rings.chile_ring(index, food)
        ring.location = x, y-sum(chile_rings.RADII[index:index+2])/2, LEVEL-.15
        ring.rotation_euler.x = -pi/2
    for i, (x, y) in enumerate(((-6.32, -6.45), (-7.68, 4.93), (1.87, -4.43))):
        tomato = plum_tomato.plum_piece(1+i, 1, food)
        tomato.location = x, y, FLOOR+.13
    for x, y, h in ((-3.68, 3.13, 7.72), (1.14, 5.2, 9.18)):
        steam(dish, x, y, LEVEL, h, x)


def _garnish(food):
    board = transfer_board(food.parent)
    poses = {}
    for f in range(1, 81):
        reach, leave = ease(f, 3, 21), ease(f, 61, 80)
        tilt = .42*reach+.21*ease(f, 19, 58)-.6*leave
        lip = Vector((5.15+1.94*(1-reach)+30*leave, 0, 7.93+1.24*leave))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    for i, (x, y, a) in enumerate(((-2.39, -1.73, .37), (-.12, 2.22, -.14), (2.26, -1.67, -.57))):
        sprig = coriander.coriander(i, food, garnish=True)
        sprig.rotation_mode = 'ZYX'
        slide(sprig, poses, 20+19*i, 2.37+i*4.74, y, .01, 0, (x, y, LEVEL-.015), a, 1.98)


def garnish_and_serve(view):
    dish = plate(-3.41)
    food = group('Served curry', parent=dish)
    food['inside'] = dish['wall']
    _portion(dish, food)
    _garnish(food)
    cam = camera((1.85, 0, 3.73), 48, 44 if view == 'main' else 56, 9)
    start = cam.location.copy()
    for f in FRAMES:
        t = ease(f, 73, 101)
        key(dish, f, (-3.41+4.74*t, -3.1*t, 0), (0, 0, -.2*t))
        key(cam, f, start+Vector((-.52*t, -3.1*t, -1.25*t)))
        cam.data.ortho_scale = 48-10.2*t
        cam.data.keyframe_insert('ortho_scale', frame=f)
