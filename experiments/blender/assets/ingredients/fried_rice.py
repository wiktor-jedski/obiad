"""Cooked grains, crisp diced vegetables and chicken in tomato-seasoned rice."""

from math import cos, sin
from random import Random

from assets.ingredients.dicing_grid import CARROT, COOKED
from assets.ingredients.rice import cooked_rice, mound_height
from core.materials import mat
from core.primitives import ball, box, lathe

GRAINS = ('#ee943e', '#fbbb58', '#d46925', '#ffa758')
PEAS = ('#7fba27', '#85cb36', '#53a139')


def pea(parent, loc, i):
    return ball('Green pea', loc, (.45, .43, .43), PEAS[i%len(PEAS)], parent)


def vegetable(parent, loc, i):
    if i%4 == 0:
        return box('Carrot cube', loc, (.94, .91, .86), CARROT, .11, parent, (.08, .03, i))
    if i%4 == 1:
        return pea(parent, loc, i)
    red = i%4 == 2
    r = .69 if red else .45
    profile = [(r, -.42), (r, .34), (r-.05, .41), (r-.19, .41), (r-.22, -.42), (r, -.42)]
    part = lathe('Chilli ring' if red else 'Scallion ring', profile, '#db2811' if red else '#549d31',
                 loc, parent, n=20)
    part.data.materials.append(mat('#ff8c56' if red else '#c2ee75'))
    for face in part.data.polygons:
        if 20 <= face.index < 80:
            face.material_index = 1
    return part


def rice_ball(parent):
    """Use the same rounded mould and whole grains as the plain rice portion."""
    serving = cooked_rice(parent)
    serving.name = 'Fried rice ball'
    serving['role'] = 'soft'
    for obj in serving.children:
        for i in range(len(obj.data.materials)):
            obj.data.materials[i] = mat(GRAINS[i])
    rng = Random(186)
    for i in range(24):
        a = i*2.39996
        r = 3.68*((i+.6)/24)**.5
        pos = r*cos(a), r*sin(a), mound_height(r)+rng.uniform(-.26, -.12)
        if i%7 == 4:
            box('Fried chicken', pos, (1.33, 1.46, 1.01), COOKED, .24, serving, (.08, .16, a))
        else:
            vegetable(serving, pos, i)
    return serving
