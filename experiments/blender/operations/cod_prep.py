"""Thaw two loins on a draining grid; blot, portion and season both fillets."""

from math import pi, sin

import bpy
from mathutils import Vector

from assets.appliances.refrigerator import refrigerator
from assets.cookware.board import board
from assets.cookware.drain_insert import SEAT, insert
from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.cod import FROZEN, HALF, LENGTH, RAW, cod
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import translucent
from core.motion import ease, key, scale_at
from core.primitives import ball, cyl
from core.timing import FRAMES
from effects.liquids import liquid
from operations.crostini import frame_camera
from operations.pat_dry import pat_dry
from operations.prep_sequence import _retime
from operations.rack_prep import _shake, _sprinkle


def loins(parent=None, *, thawing=False):
    for i in range(4):
        stages = [[(40,FROZEN),(98,RAW)]]*2 if thawing else None
        fish = cod(i,parent,transitions=stages)
        fish.location = ((i%2-.5)*LENGTH, (i//2-.5)*7.42, HALF)
        yield fish


def thaw(view):
    fridge = refrigerator()
    dish = bowl().parent
    grid = insert(dish)
    list(loins(grid,thawing=True))
    for f in FRAMES:
        set_down = ease(f,3,21)
        enter = ease(f,25,55)
        key(grid,f,(0,0,SEAT+4.2*(1-set_down)))
        key(dish,f,(-6+6*enter,-23+39*enter,1.58*(1-ease(f,51,59))))
    water = translucent('Melt water','#94d5e4',.68)
    pool = liquid(cyl('Thaw liquid',(0,0,FLOOR+.09),9.88,.18,water,parent=dish))
    for f in FRAMES:
        amount = ease(f,53,102)**.5
        scale_at(pool,f,(amount,amount,amount))
        key(pool,f,(0,0,FLOOR+.09*amount))
    for i in range(14):
        bead = liquid(ball('Drip',(0,0,0),(.154,.15,.25),water,dish))
        start = 52+3*i
        for k in range(10):
            t = k/9
            key(bead,start+k,(5.22*sin(i*2),-4.1+.75*sin(i),SEAT-.3-(SEAT-.3-FLOOR)*t*t))
            scale_at(bead,start+k,(sin(pi*t)**.4,)*3)
    lamp = next(o for o in fridge.children if o.type=='LIGHT')
    for f, energy in ((53,4300),(69,500),(79,500),(99,4300)):
        lamp.data.energy = energy
        lamp.data.keyframe_insert('energy', frame=f)
    cam = camera((0,0,0),55)
    for f in FRAMES:
        t = ease(f,19,59)
        frame_camera(cam,f,(-6+6*t,-23+39*t,9-3*t),52+14*sin(pi*t),
                     (33 if view=='main' else 41)*(1-t)+16*t,-7)


def dry(view):
    board()
    for fish in loins():
        for i in range(5):
            bead = liquid(ball('Moisture',((i-2)*1.44,.95*sin(3*i+.71),HALF),(.32,.23,.09),'#94d4d8',fish))
            x = fish.location.x+(i-2)*1.44
            col = min(range(3),key=lambda j: abs(x-(j-1)*5))
            wipe = 7+16*(col if fish.location.y<0 else 5-col)
            scale_at(bead,wipe-2,(1,)*3)
            scale_at(bead,wipe+2,(0,)*3)
    pat_dry((0,0,2*HALF-.04),16,14,water=True)
    camera((0,.6,3.8),39,49 if view=='main' else 63,6)


def cut(view):
    board()
    knife_body = knife()
    fish = list(loins())
    for row, hit in enumerate((30,77)):
        side = 2*row-1
        for f, offset, z in ((hit-25,-2.6,6),(hit-17,-2.3,3.8),(hit,1.16,.006),
                             (hit+2,1.46,.09),(hit+11,.26,6.6)):
            key(knife_body,f,(0,side*(3.71+offset),z),(0,0,side*pi/2))
        for k in range(2):
            part = fish[2*row+k]
            for f in range(hit,hit+16):
                t = ease(f,hit,hit+15)
                key(part,f,((2*k-1)*(LENGTH/2+2.65*t),side*(3.71+2.26*t),HALF))
    key(knife_body,105,(8,-2,6.2),(0,0,pi/2))
    camera((0,0,4.2),62,43 if view=='main' else 54,45)


def season(view):
    board()
    before = set(bpy.data.actions)
    jars = [_shake(pepper,(10,)) for pepper in (False,True)]
    for index in range(4):
        piece = cod(index,seasoned=True)
        pos = Vector(((index%2-.5)*13.1,(index//2-.5)*11.94,HALF))
        piece.location = pos
        _sprinkle(piece,pos,jars,(10,10))
    for action in set(bpy.data.actions)-before:
        _retime(action,1,206)
    camera((0,0,8.5),53,46 if view=='main' else 60,6)
