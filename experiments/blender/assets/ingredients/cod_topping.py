"""An oblong spoonful of tomato-braised roots spreading across the cod."""

from math import cos, sin
from random import Random

from assets.ingredients.root_shreds import shreds
from core.materials import finish, mat
from core.primitives import group, lathe


def coated(parent, seed):
    tuft = shreds(parent,seed=seed)
    tuft.data.materials[0] = mat(('#de5719','#cd4d14','#e8761f','#b64113')[seed%4])
    tuft.data.materials[1] = mat(('#fa8a26','#ec782c','#ec9b35','#e3541c')[seed%4])
    return tuft


def spoonful(parent, side, color):
    serving = group('Vegetable topping',parent=parent)
    serving['role'] = 'soft'
    sauce = lathe('Tomato relish',[(0,-.18),(.81,-.22),(.97,-.33),(1,-.13),(.96,.41),
                                   (.74,.78),(.48,.97),(0,1.04)],finish('Sauce',color,.31),parent=serving)
    for p in sauce.data.vertices:
        x,y,z = p.co
        p.co = 5.34*x+.19*sin(7*y),6.16*y+.27*sin(6*x),z+.057*sin(12*x+3*y)
    rng = Random(538+side)
    for i in range(34):
        a,r = 2.39996*i,.84*(i/34)**.5
        piece = coated(serving,i)
        piece.location = (4.8*r*cos(a),5.87*r*sin(a),.97-.85*r*r)
        piece.rotation_euler = (-.11*sin(a),.13*cos(a),rng.uniform(-1.8,1.8))
    return serving
