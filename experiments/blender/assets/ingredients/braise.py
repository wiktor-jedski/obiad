"""Layered ribs, onions and cooking juices for the enamel dish."""
from math import cos, pi, sin

from assets.cookware.vessel import vessel
from assets.ingredients.ribs import HALF, LABELS, portion
from core.palette import VANILLA
from core.primitives import tube


def braise(dish, *, roasted):
    bite = None
    vessel('Jus',[(12.02,7.07,2.02,.67),(12.8,7.85,2.8,2.3)],'#8d411b' if roasted else '#d79a4c',dish)['role']='liquid'
    # Swap the upper and lower pairs without turning the portions over.
    for i, label in enumerate(LABELS):
        bone_up = i%2==0
        rib,morsel = portion(label,dish,roasted=roasted,tear=roasted and i==2)
        rib.location = (-5.85 if i<2 else 5.85,-.54,.65+HALF+(4.65 if bone_up==roasted else 0))
        rib.rotation_euler.y = 0 if bone_up else pi
        if morsel:
            bite = morsel
    for j in range(12):
        x,y = (j%4-1.5)*5.43,(j//4-1)*4.5
        for radius in (1.72,2.74,3.76):
            points = [(x+radius*cos(a),y+radius*.76*sin(a),4.825)
                      for a in [k*pi/17+1.75*j for k in range(18)]]
            tube('Onion',points,.475,'#edb75c' if roasted else VANILLA,dish)['role']='soft'
    return bite
