"""Transfer fillets in pairs, ladle two portions of relish, chill and reheat."""

from math import cos, pi, sin

from assets.appliances.hob import Heat
from assets.appliances.refrigerator import refrigerator
from assets.cookware.pot import POT_FLOOR, pot
from assets.cookware.roaster import SEAT, lid, roaster
from assets.cookware.skillet import hot_oil, skillet
from assets.cookware.trivet import trivet
from assets.ingredients.cod import GOLDEN, HALF, cod
from assets.ingredients.cod_topping import coated, spoonful
from assets.utensils.grill_tongs import grill_tongs
from assets.utensils.sauce_ladle import EXTERIOR, INTERIOR, LIP_RADIUS, RADIUS, ladle
from core.camera import camera
from core.motion import ease, key, scale_at
from core.primitives import cyl, group, lathe
from core.timing import FRAMES
from effects.liquids import cut_liquid, horizontal_cut, liquid, set_level
from effects.steam import steam
from operations.bake_dish import bake, heat_curls
from operations.cod_fry import LANE, ROW, grip
from operations.crostini import frame_camera
from operations.pour import flow, tip_angles
from operations.preheat import skillet_hob
from operations.prep_sequence import sequence
from operations.root_relish import RED
from operations.stock_ladle import AREA, CONTACT, DOSE
from operations.tong_carry import carry

BASE = .65
TOP = BASE+2*HALF
X = 5.29
Y = 3.52


def _arrange(view):
    pan = skillet()
    pan.rotation_euler.z = pi/2
    pan.location.x = -16
    skillet_hob(pan,Heat.MEDIUM)
    hot_oil(pan)
    heat_curls(pan,3.54,end=88)
    dish = roaster()
    dish.location.x = 21
    for row,side in enumerate((-1,1)):
        tongs = grill_tongs('for serving')
        for col in range(2):
            index = 2*row+col
            fish = cod(index,colors=GOLDEN)
            sign = 2*col-1
            start = 6+54*col
            src = (pan.location.x+sign*LANE,.5+HALF)
            dst = (dish.location.x+sign*X,BASE+HALF)
            for f in FRAMES:
                t = f-start
                x,z = carry(t,34,src,dst,14.2)
                y = side*(ROW+(Y-ROW)*ease(t,10,26))
                key(fish,f,(x,y,z))
                if bool(col)!=(f>=51):
                    continue
                if 40<=f<=60:
                    x,z = carry(f-42,16,(dish.location.x-X,BASE+HALF),
                                (pan.location.x+LANE,.5+HALF),15)
                    y = side*(Y+(ROW-Y)*ease(f,46,54))
                opening = 1-ease(t,-2,0)+ease(t,34,36)
                z += 7*(1-ease(f,1,4))+13*ease(f,96,105)
                grip(tongs,f,side,(x,y,z),incline=1.37,open_by=.72*opening)
    camera((-4,0,9),94,53 if view=='main' else 64,3)


def _filled(*, adding=False):
    dish = roaster()
    for i in range(4):
        piece = cod(i,dish,colors=GOLDEN)
        piece.location = ((i%2*2-1)*X,(i//2*2-1)*Y,BASE+HALF)
    for i, side in enumerate((-1,1)):
        topping = spoonful(dish,side,RED)
        topping.location = (X*side,0,TOP)
        if adding:
            for f in FRAMES:
                t = ease(f,28+50*i,43+50*i)
                scale_at(topping,f,(t**.4,t**.4,t**.2))
    return dish


def _sauce(view):
    left, right = -16,15
    pan = pot(left)
    dish = _filled(adding=True)
    dish.location.x = right
    heat_curls(dish,TOP,start=26)
    broth = liquid(cyl('Hot relish',(0,0,0),8.83,1,RED,parent=pan,n=96))
    spoon = ladle()
    displaced = lathe('Cup displacement',[*EXTERIOR,(3.92,LIP_RADIUS),(0,LIP_RADIUS)],RED,parent=spoon)
    cut_liquid(broth,displaced,'DIFFERENCE')
    fill = horizontal_cut('Carried sauce',[(0,INTERIOR[0][1]),*INTERIOR,(0,0)],RED,spoon)
    layer = group('Loose vegetable shreds',parent=pan)
    for i in range(31):
        a,r = 2.4*i,5.67+.78*(i%3)
        tuft = coated(layer,i)
        tuft.location = (r*cos(a),r*sin(a),-.17)
        tuft.rotation_euler.z = a+1.23
    steam(layer,-4,4,.1,8,.1)
    steam(layer,3,5,.1,7,.6)
    for f in FRAMES:
        h = 5.72-DOSE/AREA*(ease(f,11,17)+ease(f,61,67))
        key(broth,f,(0,0,(POT_FLOOR+h)/2))
        scale_at(broth,f,(1,1,h-POT_FLOOR))
        key(layer,f,(0,0,h))
    for i,side in enumerate((-1,1)):
        start = 1+50*i
        angles = tip_angles(INTERIOR,start+23,start+36,CONTACT)
        lip = right+X*side-2.67,0,14.25
        flow('Relish stream',RED,lip,2.67,lambda f,s=start: TOP+ease(f,s+27,s+42),1.18,angles,4,
             highlight='#f58139',ripples=False)
        for f in range(start,51 if not i else 106):
            t = f-start
            dip = ease(t,0,7)-ease(t,11,16)
            travel = ease(t,16,23)-ease(t,38,49)
            tilt = angles.get(f,CONTACT*ease(t,20,23) if t<23 else pi/2*(1-ease(t,36,44)))
            x = left+RADIUS+(lip[0]-left-RADIUS)*travel
            z = lip[2]+(5.31-i*DOSE/AREA-lip[2])*dip
            key(spoon,f,(x-RADIUS*cos(tilt),0,z+RADIUS*sin(tilt)),(0,tilt,0))
            head = RADIUS*sin(CONTACT-tilt)/cos(CONTACT) if t<23 else 0
            height = z-head+INTERIOR[0][1]*(1-ease(t,7,10)) if t<36 else -2
            set_level(fill,f,height)
    camera((.5,0,7),69,56 if view=='main' else 67,3)


def arrange(view):
    sequence(view,(39,_arrange),(105,_sauce))


def chill(view):
    refrigerator()
    dish = _filled()
    mat = trivet()
    mat.location.y = -31
    cover = lid(dish)
    heat_curls(dish,TOP+1,end=26)
    cam = camera((0,0,0),60)
    for f in FRAMES:
        enter = ease(f,57,96)
        lift = ease(f,50,59)-ease(f,95,101)
        shut = ease(f,25,48)
        key(dish,f,(0,-31+48*enter,1.52*lift))
        key(cover,f,(-47*(1-shut),0,SEAT+11*(1-shut)))
        wide = ease(f,45,68)
        frame_camera(cam,f,(0,-31+48*enter,7),50+22*wide-13*enter,
                     (55 if view=='main' else 64)*(1-wide)+17*wide,-7)


def reheat(view):
    dish = _filled()
    cover = lid(dish)
    dish['seated'] = (29,42,58,74)
    for f in FRAMES:
        t = ease(f,94,105)
        key(cover,f,(-29*t,0,SEAT+17*t))
    heat_curls(dish,TOP+1,start=94)
    bake(view,dish,size=57)
