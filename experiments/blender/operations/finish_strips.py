"""Season and garnish a hot plated portion, then bring it forward to serve."""

from math import cos, pi, sin

from mathutils import Vector

from assets.cookware.plate import FLOOR, plate
from assets.ingredients.gherkin import stick
from assets.ingredients.herbs import parsley
from assets.ingredients.mushroom import slice_mushroom
from assets.ingredients.tenderloin import strip
from assets.utensils.herb_board import herb_board
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.primitives import arc, group, lathe, tube
from effects.liquids import liquid
from effects.steam import steam
from operations.cream_skillet import CREAMY
from operations.pan_drippings import season_strips
from operations.slide import slide

LEVEL = 1.53


def _portion(dish):
    profile = [(0, FLOOR), (10.45, FLOOR), (10.7, .77), (10.48, 1.11),
               (9.31, 1.47), (8.76, LEVEL), (0, LEVEL)]
    sauce = liquid(lathe('Stroganoff sauce', profile, finish('Mustard cream', CREAMY, .25), parent=dish))
    for v in sauce.data.vertices:
        x, y, z = v.co
        r = 1+.028*sin(.73*x+.42*y)+.017*cos(1.38*y-.4*x)
        v.co = x*r, y*r, z
    for a in (.54, 2.56, 4.12, 4.79):
        liquid(tube('Sauce glint', arc(8.43, a, a+.33, LEVEL+.018), .063, '#ffcb79', dish))
    for i, (x, y, yaw) in enumerate(((-5.4, -2.52, -.24), (1.45, -5.23, .42), (5.67, -1.73, 1.03),
                                      (-.45, -.63, -.32), (-4.53, 3.14, -.98), (1.21, 5.12, .17))):
        cut = strip(i, parent=dish)
        cut['body'] = cut.name
        cut['inside'] = dish['wall']
        cut.location = x, y, FLOOR
        cut.rotation_euler.z = yaw
    for i, (x, y) in enumerate(((-3.3, -6.25), (5.76, 3.58), (-.29, 2.19), (-7.22, 1))):
        cap = slice_mushroom(f'Portion mushroom {i}', .84, i*1.71, (x, y, LEVEL-.15), dish)
        cap['role'] = 'soft'
    for i, (x, y, angle) in enumerate(((-3, -.56, 1.76), (3.53, 1.35, 1.42), (-2.64, -4.25, .31))):
        pickle = stick(0, dish)
        pickle['role'] = 'soft'
        pickle.location = (x, y, LEVEL-.087)
        pickle.rotation_euler = (pi/2, 0, angle)
    for x in (-4.12, 2.22):
        steam(dish, x, 2.76, LEVEL, 7.61, x)


def _sprinkle(dish):
    board = herb_board()
    poses = {}
    for f in range(1, 96):
        reach, leave = ease(f, 51, 65), ease(f, 81, 95)
        tilt = .37*reach+.18*ease(f, 65, 81)-.52*leave
        lip = Vector((-33*(1-reach+leave)-.52-.61*max(0, f-65), 0, 9.11))
        key(board, f, lip, (0, tilt, 0))
        poses[f] = Vector((-lip.x, 0, lip.z)), tilt
    # The herb board slopes in from the left: turn the shared right-hand slide through 180°.
    herbs = group('Scattered herbs', parent=dish)
    herbs.rotation_euler.z = pi
    for i in range(12):
        row, col = divmod(i, 3)
        leaf = parsley(herbs, (0, 0, 0), 0)
        leaf['role'] = 'soft'
        x, y = 4.13-2.85*row+.63*sin(i), (col-1)*3.54+.71*cos(i)
        slide(leaf, poses, 64+5*row+col, 1.12+2.01*row, (1-col)*2, .08, 0,
              (-x, -y, LEVEL+.12), 1.62*i, .97)


def season_and_serve(view):
    dish = plate()
    _portion(dish)
    season_strips(dish, LEVEL, firsts=(12, 36), duration=11)
    _sprinkle(dish)
    cam = camera((2.26, 0, 4.38), 47, 42 if view == 'main' else 56)
    start = cam.location.copy()
    for f in range(89, 106):
        t = ease(f, 89, 104)
        key(dish, f, (0, -3.1*t, 0), (0, 0, -.19*t))
        key(cam, f, start+Vector((-2.26*t, -3.1*t, -2.61*t)))
        cam.data.ortho_scale = 47-(12 if view == 'main' else 6.5)*t
        cam.data.keyframe_insert('ortho_scale', frame=f)
