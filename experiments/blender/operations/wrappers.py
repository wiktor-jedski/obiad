"""Keep the rounds damp, draw one out and deposit a single spoonful."""

import bpy
import numpy as np

from assets.ingredients.pierogi import RADIUS, THICKNESS, wrapper
from assets.ingredients.pork_filling import season
from assets.utensils.tea_towel import U, V, tea_towel
from core.camera import camera
from core.materials import mat
from core.motion import ease, key
from core.timing import FRAMES
from operations.dumplings import fill_round
from operations.pastry import flour_board, shape_poses

STACK_X = -5.3
LAYERS = 19
HEIGHT = LAYERS*THICKNESS


def _towel(f):
    cover = ease(f, 2, 34)
    settle = ease(f, 18, 45)
    lift = ease(f, 49, 62)-ease(f, 83, 101)
    edge = np.clip((U+.5)/1.5, 0, 1)
    radius = np.hypot(U, V)*7.5
    drop = np.clip((radius-RADIUS-.31)/3.1, 0, 1)
    wrinkles = .15*np.sin(18*U+3*V)+.08*np.cos(15*V+6*U)
    top = HEIGHT+.09-THICKNESS*ease(f, 71, 95)
    rest = top*(1-drop)+drop*(.24+wrinkles)+.038*np.cos(12*U-2*V)
    folded = 6.35+np.cos(14*V+U)*(1-cover)+wrinkles
    x = STACK_X+7.5*U-1.6*edge*edge*lift
    y = 7.5*(1+(V-1)*(.13+.87*cover))
    z = folded*(1-settle)+rest*settle+7.7*edge**1.7*lift
    return np.dstack((x, y, z))


def draw_wrapper(view):
    flour_board()
    for i in range(LAYERS-1):
        layer = wrapper('Wrapper stack', (STACK_X+.1*np.sin(i*3), .13*np.cos(i*2), THICKNESS*i))
        layer.data.materials.append(mat('#db9b4e'))
        for face in layer.data.polygons[:192]:
            face.material_index = 1
    cloth = tea_towel(_towel(2))
    shape_poses(cloth, range(2, 102, 3), _towel, 'Drape and lift')
    sheet = wrapper('Single wrapper')
    for f in FRAMES:
        move = ease(f, 59, 92)
        z = (HEIGHT-THICKNESS)*(1-ease(f, 82, 101))+.37*np.sin(np.pi*move)
        key(sheet, f, (STACK_X+12.6*move, -1.32*move, z))
    camera((-1.4, 1.7, 3.55), 30.5 if view == 'main' else 34, 32 if view == 'main' else 54, 15)


def fill_pork(view):
    fill_round(view)
    season(bpy.context.scene.objects['Twaróg filling'])
