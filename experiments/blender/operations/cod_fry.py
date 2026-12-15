"""Clamp the cut ends, coat both faces and turn each loin in shallow oil."""

from math import pi
from random import Random

from assets.appliances.hob import Heat
from assets.cookware.platter import FLOOR, platter
from assets.cookware.skillet import hot_oil, skillet
from assets.ingredients.cod import FLOUR, GOLDEN, HALF, RAW, cod
from assets.utensils.grill_tongs import grill_tongs
from core.camera import camera
from core.motion import ease, hidden_at, key
from core.primitives import ball, box
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from operations.preheat import skillet_hob
from operations.tong_carry import turn

LANE = 5.82
ROW = 4.12


def grip(tool, f, side, pos, *, roll=0, incline=.45, open_by=0):
    handle, wrist, jaws = tool
    x,y,z = pos
    key(handle,f,(x,y,z+.39*incline),(-incline,0,0 if side<0 else pi))
    key(wrist,f,rot=(0,roll,0))
    for jaw,sign in zip(jaws,(-1,1)):
        key(jaw,f,rot=(0,0,sign*.06125*(1-open_by)))


def _coat_bed():
    tray = platter('Flour tray',(0,0,0))
    bed = box('Flour bed',(0,0,FLOOR+.31),(24,24,.62),'#e9d8b8',.29,tray)
    bed['role'] = 'soft'
    rng = Random(623)
    for _ in range(72):
        r = rng.uniform(.14,.37)
        loc = (rng.uniform(-11.56,11.56),rng.uniform(-11.6,11.6),FLOOR+.57)
        ball('Flour crumbs',loc,(1.6*r,r,.62*r),'#fff4d9',tray)['role'] = 'soft'


def frying_pan():
    pan = skillet()
    pan.rotation_euler.z = pi/2
    skillet_hob(pan,Heat.MEDIUM_HIGH)
    hot_oil(pan)
    pan_steam(pan,warming=False)
    sizzle(pan,4,106,.62)
    return pan


def coat_or_fry(view, *, frying=False):
    if frying:
        pan = frying_pan()
    else:
        _coat_bed()
    rest = FLOOR+HALF+(0 if frying else .36)
    before, after = (FLOUR,GOLDEN) if frying else (RAW,FLOUR)
    for row, side in enumerate((-1,1)):
        tool = grill_tongs('for cod')
        for col in range(2):
            index = 2*row+col
            start = 10+46*col+3*row
            stages = [[(start-6,before),(start+5,after)],[(start+22,before),(start+36,after)]]
            fish = cod(index,colors=before,transitions=stages,seasoned=not frying)
            if frying:
                fish['inside'] = pan['wall']
            else:
                for grain in fish.children:
                    if grain.name.startswith(('Salt chip','Pepper flake')):
                        hidden_at(grain,start+20,False)
                        hidden_at(grain,start+21,True)
            for f in FRAMES:
                t = f-start
                x = (2*col-1)*LANE
                z, flip, level = turn(t,23,rest,lift=6.9)
                key(fish,f,(x,side*ROW,z),(0,-side*pi*flip,0))
                if bool(col) != (f>=45+3*row):
                    continue
                approach = 1-ease(t,-8,-3)
                retreat = ease(t,26,34)
                jaw = 1-ease(t,-3,0)+ease(t,23,26)
                reach = ease(f,39+3*row,50+3*row)
                exit_side = ease(f,89,105)
                pos = (LANE*(2*reach-1)+13*exit_side,side*ROW,z+7*(approach+retreat))
                grip(tool,f,side,pos,roll=pi*(col+flip),incline=.52*(1-level),open_by=jaw)
    camera((-1,0,8.5),72 if view=='main' else 82,40 if view=='main' else 53,12)
