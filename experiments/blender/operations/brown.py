"""Sear both faces in two batches and transfer them to a clean platter."""
from math import pi, radians

from assets.cookware.platter import platter
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.ribs import HALF, portion
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.materials import tint
from core.motion import ease, key
from core.timing import LAST

BATCHES = ((3, 'AB'), (57, 'CD'))
RESTS = ((13, 16), (29, 32))
PLATTER_X = 33
LANE = 6.55


def _sear(name, start, end):
    material = tint('#ed8878', [(start, '#ed8878'), (end, '#a5461e')])
    material.name = name
    return material


def _handle(tongs, rib, lane, batch, start, stop):
    handle, roll, jaws = tongs
    sign = (-1, 1)[lane]
    for frame in range(start-2, stop):
        t = frame-start
        load = ease(t,2,11)
        take = ease(t,34,41)
        turn = ease(t,19,26)
        flip_back = ease(t,35,40) if lane==0 else 0
        rot = pi*(turn-flip_back)
        level = ease(t,16,19)-ease(t,26,29)
        if lane==0:
            level += ease(t,33,35)-ease(t,40,42)
        lift = ease(t,0,3)-ease(t,10,13) + ease(t,16,20)-ease(t,25,29)
        lift += ease(t,32,35)-ease(t,40,43)
        pos = (sign*LANE+PLATTER_X*(load+take-1), (2*batch-1)*7.35*(1-load-take)-3*(1-load+take), FLOOR+HALF+7.6*lift)
        key(rib,frame,pos,(0,rot,0))
        # Open, lift clear, and cross back empty to collect the next pair.
        release = ease(t,43,44)
        empty = release+1-ease(t,-1,0)
        up = 7*(ease(t,44,46)+1-ease(t,-2,-1))
        back = ease(t,46,52) if not batch else 0
        leave = 42*ease(t,45,48) if batch else 0
        key(handle,frame,(pos[0]-2*PLATTER_X*back,pos[1]-leave,pos[2]+up),(-radians(17)*(1-level),0,0))
        key(roll,frame,rot=(0,rot*(1-back),0))
        for jaw,s in zip(jaws,(-1,1)):
            key(jaw,frame,rot=(0,0,-s*.032*empty))


def brown(view):
    hot_oil(skillet())
    platter('Raw platter', (-PLATTER_X, -3, 0))
    platter('Seared platter', (PLATTER_X, -3, 0))
    camera((0,5,4.75),100,65 if view=='high' else 43)
    # Level the shafts above the skillet so the food and jaws roll together.
    for lane, side in enumerate('LR'):
        tongs = grill_tongs(side)
        for batch, (start, labels) in enumerate(BATCHES):
            name = labels[lane]
            meat, bone = RESTS
            sides = (_sear('Bone side '+name, start+bone[0], start+bone[1]),
                     _sear('Meaty side '+name, start+meat[0], start+meat[1]))
            rib, _ = portion(name, sides=sides)
            stop = BATCHES[batch+1][0]-2 if batch+1 < len(BATCHES) else LAST+1
            _handle(tongs, rib, lane, batch, start, stop)
