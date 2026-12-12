"""Lit oven with a rack and a bottom-hinged glass door."""
from math import cos, pi, sin

import bpy

from core.materials import mat
from core.palette import BRUSHED_STEEL as STEEL
from core.palette import INK
from core.primitives import box, cyl, group, link, tube

# Front plane (Y), rack top and underside of the roof (Z).
OPENING = 0
RACK = 11
ROOF = 32.25


def window():
    # A thin smoked pane that does not obscure the lid behind the door.
    glass = mat('#556477').copy()
    glass.name = 'Smoked glass'
    nodes = glass.node_tree.nodes
    mix = nodes.new('ShaderNodeMixShader')
    mix.inputs[0].default_value = .93
    connect = glass.node_tree.links.new
    connect(nodes.get('Principled BSDF').outputs[0],mix.inputs[1])
    connect(nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[2])
    connect(mix.outputs[0],nodes.get('Material Output').inputs[0])
    return glass


def oven():
    body = group('Oven')
    case = '#718696'
    wall = '#3a414c'
    panel = '#26323e'
    box('Floor',(0,19,1.4),(55,38,2.8),case,.6,body)
    box('Rear lining',(0,37,17.5),(52,2,31),wall,.5,body)
    box('Roof',(0,19,ROOF+4.75),(55,38,9.5),case,.6,body)
    box('Control panel',(0,-1.45,37),(54.9,3,9.4),panel,.55,body)
    for s in (-1,1):
        box('Pillar',(s*25.75,19,17.5),(3.5,38,30.5),case,.65,body)
        box('Side lining',(s*23.95,19,17.5),(.45,34,29.8),wall,.18,body)
        for z in (5,10,15,20,25):
            box('Shelf guide',(s*23.12,19,z),(1.6,33,.6),'#81919e',.28,body)
        x = 19*s
        cyl('Dial bezel',(x,-3,37),3.49,.6,INK,.25,body,(pi/2,0,0))
        cyl('Selector',(x,-3.85,37),2.72,1.8,STEEL,.39,body,(pi/2,0,0))
        box('Dial mark',(x+.63,-4.76,38.46),(.47,.13,1.5),INK,.06,body,(0,.38,0))
        for j in range(-4,5):
            a = j*.45
            box('Tick',(x+3.99*sin(a),-2.99,37+3.99*cos(a)),(.22,.15,.57),STEEL,.065,body,(0,a,0))
        cyl('Pilot light',(s*12.7,-3.05,37),.68,.4,'#ff9348',.15,body,(pi/2,0,0))
        box('Heating element',(0,17,17.5+s*13.9),(41,1.6,.7),'#f46b32',.32,body)
        box('Rack rail',(0,19+s*16.3,RACK-.35),(46,.78,.7),STEEL,.3,body)
    for x in range(-22,23,2):
        cyl('Rack bar',(x,19,RACK-.35),.35,32.6,STEEL,.14,body,(pi/2,0,0),n=12)
    cyl('Vent',(0,35.86,17.5),10,.5,panel,.2,body,(pi/2,0,0))
    for r in (3,5,7,9):
        tube('Grille',[(r*cos(j*pi/30),35.45,17.5+r*sin(j*pi/30)) for j in range(61)],.22,'#697580',body)
    for a in range(4):
        box('Vent rib',(0,35.5,17.5),(.5,.4,20),wall,.18,body,(0,a*pi/4,0))
    data = bpy.data.lights.new('Oven lamp','POINT')
    data.energy = 5600
    data.color = (1,.57,.29)
    data.shadow_soft_size = 6
    link('Oven light',data,(-5,4,27),body)

    door = group('Door', (0, OPENING-.35, 2.8), body)
    door['body'] = door.name
    # Frame and glass rotate about the same lower edge, not the door centre.
    for s in (-1,1):
        box('Stile',(s*24,-1.4,14.55),(6.75,2.8,29.1),panel,.56,door)
        box('Door crossbar',(0,-1.4,14.55+s*12.6),(43,2.8,3.9),panel,.45,door)
        box('Handle post',(s*18,-4,26.8),(2.6,3,2.6),case,.53,door)
    box('Window',(0,-1.45,14.55),(42,.6,21.5),window(),.28,door)
    box('Door handle',(0,-5.7,26.8),(42,2.6,2.6),STEEL,.85,door)
    return body, door
