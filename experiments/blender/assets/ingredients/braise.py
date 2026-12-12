"""Layered ribs, onions and cooking juices for the enamel dish."""
from math import cos, pi, sin

from assets.cookware.vessel import vessel
from assets.ingredients.ribs import HALF, LABELS, portion
from core.palette import VANILLA
from core.primitives import tube

STEP_UP = 4.65
BOTTOM = .65+HALF
TOP = BOTTOM+STEP_UP
LEVEL = 2.3


def jus(dish, *, roasted=False):
    pool = vessel('Jus', [(12.02,7.07,2.02,.67),(12.8,7.85,2.8,LEVEL)],
                  '#8d411b' if roasted else '#d79a4c',dish)
    pool['role'] = 'liquid'
    return pool


def seat(label, *, swapped=False):
    i = LABELS.index(label)
    return (-5.85 if i<2 else 5.85, -.54, TOP if (i%2==0)==swapped else BOTTOM)


def layers(dish, *, roasted=False):
    racks = {}
    bite = None
    for i, label in enumerate(LABELS):
        rib,morsel = portion(label,dish,roasted=roasted,tear=roasted and i==2)
        racks[label] = rib
        rib.location = seat(label, swapped=roasted)
        rib.rotation_euler.y = 0 if i%2==0 else pi
        if morsel:
            bite = morsel
    return racks, bite


def onion_bed(dish, *, roasted=False):
    pieces = []
    for j in range(12):
        x,y = (j%4-1.5)*5.43,(j//4-1)*4.5
        for radius in (1.72,2.74,3.76):
            points = [(x+radius*cos(a),y+radius*.76*sin(a),4.825)
                      for a in [k*pi/17+1.75*j for k in range(18)]]
            arc = tube('Onion',points,.475,'#edb75c' if roasted else VANILLA,dish)
            arc['role'] = 'soft'
            pieces.append(arc)
    return pieces


def braise(dish, *, roasted):
    jus(dish, roasted=roasted)
    _, bite = layers(dish, roasted=roasted)
    onion_bed(dish, roasted=roasted)
    return bite
