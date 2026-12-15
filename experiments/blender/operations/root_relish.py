"""Sweat slivers, stir-fry coarse roots, then reduce their spiced tomato liquor."""

from math import atan2, cos, hypot, pi, sin
from random import Random

from assets.appliances.hob import DIAL_INCREMENT, Heat, _temperature_control
from assets.cookware.skillet import FLOOR, hot_oil, skillet
from assets.ingredients.allspice import berry
from assets.ingredients.herbs import bay_leaf
from assets.ingredients.root_shreds import COLORS, shreds
from assets.ingredients.seasoning import peppercorn
from core.camera import camera
from core.materials import mat, tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.liquids import liquid
from effects.simmer import simmer
from operations.citrus import squeeze_lemon
from operations.cover import jug_pour
from operations.dry_teaspoon import season_by_spoon
from operations.oil import GOLD, drizzle
from operations.preheat import skillet_hob
from operations.saute_slices import _onions, _spots
from operations.seasoning import shake
from operations.slide import slide
from operations.spice_mix import add_spoonful, pour_tablespoon, small_pour
from operations.spoon_work import taste
from operations.stir_fry import feed_board, stir_layer, sweep
from operations.sweat_onion import _sweat
from operations.vegetable_soup import _piece

RED = '#ba411b'
SAUCE = 2.67
TURN = 4.12


def _station(view, stage):
    pan = skillet()
    pan.rotation_euler.z = 1.24
    heater = skillet_hob(pan, Heat.HIGH if stage==8 else Heat.MEDIUM)
    if stage in (8,9):
        knob = _temperature_control(heater)
        knob.parent.location.x += 5
        knob.parent.location.y -= 7
        key(knob, 1, rot=(0,0,0 if stage==8 else -2*DIAL_INCREMENT))
        key(knob, 18, rot=(0,0,-2*DIAL_INCREMENT if stage==8 else 0))
    layer = group('Skillet contents')
    layer['wall'] = pan['wall']
    pan_steam(layer, warming=stage==7)
    if stage==12:
        camera((-4.8,0,4.52),55,36 if view=='main' else 46)
    else:
        camera((-.9,0,4.52), 65 if stage in (8,9) else 62, 47 if view=='main' else 57)
    return layer


def onions(view):
    layer = _station(view,7)
    pool, glints = hot_oil(layer)
    pool.active_material = translucent('Rapeseed oil', GOLD, .54)
    cruet = drizzle((3,-.4,14), lambda f: FLOOR+.105*ease(f,10,27), start=5, end=22, width=.82, ripples=True)
    # Withdraw the cruet before the board enters its lane.
    for f in range(23,106):
        t = ease(f,22,34)
        key(cruet,f,(3+40*t,-.4+19*t,14+18*t),(0,-1.92*(1-t),0))
    for f in range(10,38):
        r = ease(f,10,37)**.5
        scale_at(pool,f,(r,r,1.5))
        key(pool,f,(0,0,FLOOR+.0525))
        for glint in glints:
            scale_at(glint,f,(r,r,r))
            glint.location.z = .04
    load = group('Onion load')
    _onions(load,False)
    poses = feed_board(None,36,68,travel=13.16,height=8.1,approach=26)
    pulp = _sweat('#fff8db','#f9e3a8')
    for piece,(row,col,x,y,yaw) in zip(load.children,_spots(3,7)):
        piece.data.materials[0] = pulp
        release = 36+row*14+col%4
        slide(piece,poses,release,2.42+row*4.85,(col-3)*1.42,.24,0,(x,y,FLOOR+.24),yaw,2.39)
        scale_at(piece,release+10,(1,)*3)
        key(piece,102,(x,y,FLOOR+.18))
    stir_layer(load,81,99,TURN)
    sweep(layer,81,99,TURN)
    sizzle(layer,49,106,.63)


def _turns(stage):
    return {8: ((62,96,TURN),),10: ((82,99,3.54),),11: ((12,33,2.1),(74,97,2.93)),
            13: ((43,69,3.96),)}.get(stage,())


def _angle(f, stage):
    return sum(a*ease(f,start,end) for start,end,a in _turns(stage))


def _colors(stage):
    palette = {}
    for i, (kind, shades) in enumerate(COLORS.items()):
        if kind=='potato':
            continue
        coated = (('#df5717','#f2892e'),('#dc7027','#ef9734'),('#d26b28','#e38536'))[min(i,2)]
        palette[kind] = [mat(a) if stage<10 else tint(a,[(73,a),(101,b)]) if stage==10 else mat(b)
                         for a,b in zip(shades,coated)]
    return palette


def _vegetables(layer, stage, level):
    adding = stage==8
    poses = feed_board(layer,16,50,travel=13.2,height=8.5) if adding else None
    palette = _colors(stage)
    rng = Random(397)
    for i in range(105):
        row, lane = divmod(i,15)
        col = lane%5
        leek = lane==12 and row%2==0
        x = (row-3)*2.87+rng.uniform(-1,1)
        y = (col-2)*3.94+rng.uniform(-1.6,1.6)
        radius = min(12.88,hypot(x,y))
        phi = atan2(y,x)
        yaw = rng.uniform(-pi,pi)
        if leek:
            item, clearance, _ = _piece(layer,'leek',1)
            item['role'] = 'soft'
            dz, angle = .76, 0
        else:
            kind = ('carrot','carrot','carrot','parsley root','celeriac')[(row+lane//5+col)%5]
            item = shreds(layer,kind,i)
            for j,color in enumerate(palette[kind]):
                item.data.materials[j] = color
            clearance, dz, angle = 1.1, .34*(lane//5), pi/2
        item['inside'] = layer['wall']
        depth = .17+.34*(lane//5)+rng.uniform(-.09,.09)
        if adding:
            release = 16+5*row+lane//5
            slide(item, poses, release, 1.22+row*2, (col-2)*2.1, dz, angle,
                  (radius*cos(phi),radius*sin(phi),.69+depth),yaw,clearance)
        for f in range(60,106,2) if adding else FRAMES:
            a = _angle(f,stage)
            theta = phi+a*(1.17-.039*radius)
            r = radius
            if stage==12:
                # Clear the tasting cup and the low end of its stem.
                r += max(0,5.9-r)*(ease(f,2,13)-ease(f,31,53))
            z = max(.65,level(f)-.72)+depth
            key(item,f,(r*cos(theta),r*sin(theta),z),(0,0,yaw+a))


def _aromatics(layer,stage,level):
    adding = stage==9
    poses = feed_board(layer,60,90,travel=12.7,height=8.5,approach=48) if adding else None
    for i in range(22):
        if i<4:
            piece = bay_leaf(layer)
            x, y = 3.1, (i-1.5)*2.54
            clearance, dz, release = 2.85,.1,60+i
            radius, theta = 9.91, .54+i*pi/2
            piece['role'] = 'soft'
        else:
            row, col = divmod(i-4,6)
            piece = berry(layer) if i<12 else peppercorn(layer,(0,0,0))
            x,y = 7+2.74*row,(col-2.5)*1.61
            clearance,dz,release = .44,0 if i<12 else .22,72+7*row+col%3
            # Keep each row in lane order through release and landing.
            tx = (row-1)*7.83+.43*sin(i)
            ty = (col-2.5)*3.2 if row!=1 else (-10.9,-8.7,-6.54,6.54,8.7,10.9)[col]
            radius, theta = hypot(tx,ty),atan2(ty,tx)
        piece['inside'] = layer['wall']
        yaw = theta+.24
        z = level(105)+dz-.04
        if adding:
            slide(piece,poses,release,x,y,dz,0,(radius*cos(theta),radius*sin(theta),z),yaw,clearance)
        else:
            for f in FRAMES:
                a = _angle(f,stage)*.61
                # The moving paddle pushes whole berries outside its sweep.
                clear = sum(ease(f,s-11,s-4)-ease(f,e+3,e+8) for s,e,_ in _turns(stage))
                r = radius+max(0,7.88-radius)*clear
                key(piece,f,(r*cos(theta+a),r*sin(theta+a),level(f)+dz-.04),(0,0,yaw+a))


def _level(stage,f):
    if stage==8:
        return .63
    if stage==9:
        return .63+(SAUCE-.63)*ease(f,21,49)
    if stage==11:
        return SAUCE-.39*ease(f,1,39)+.39*ease(f,47,68)
    return SAUCE


def _liquor(layer,stage,level):
    color = '#eca443' if stage<10 else tint(RED,[(39,'#eca443'),(82,'#e76824'),(103,RED)]) if stage==10 else RED
    broth = liquid(cyl('Vegetable sauce',(0,0,0),14.7,1,color,.034,layer,n=96))
    surface = group('Hot surface',parent=layer)
    for f in FRAMES:
        h = level(f)
        key(broth,f,(0,0,(h+.55)/2))
        scale_at(broth,f,(1,1,h-.55))
        key(surface,f,(0,0,h))
    simmer(surface,True)
    return broth


def _season(layer):
    add_spoonful(layer,'Sugar','#fffbe2',-3,-4,9,SAUCE,66,powder=True)
    small_pour('Tomato paste','#ad2314',(-6,2,13),lambda f: SAUCE,24,39,height=1.65,width=1.08)
    spots = [(1.37*(i%3-1),.98*(i//3-1.5),SAUCE+.12) for i in range(12)]
    season_by_spoon(layer,spots,49,dissolve=77)
    add_spoonful(layer,'Mustard','#d9a41c',2,1.9,71,SAUCE,100)


def cook(view, *, stage):
    layer = _station(view,stage)
    def level(f):
        return _level(stage,f)
    if stage==8:
        hot_oil(layer)
        onions = group('Translucent strips')
        _onions(onions,False)
        for f in FRAMES:
            key(onions,f,rot=(0,0,TURN+_angle(f,stage)))
        sizzle(layer,1,106,.71)
    else:
        broth = _liquor(layer,stage,level)
        _aromatics(layer,stage,level)
    _vegetables(layer,stage,level)
    if stage==9:
        jug = jug_pour((2.1,-.65,16),level,start=16,end=44,contact=26)
        jug.parent = group('Clear the transfer board')
        for f in range(49,62):
            t = ease(f,49,61)
            key(jug.parent,f,(19*t,25*t,14*t))
    elif stage==10:
        _season(layer)
    elif stage==11:
        jug = jug_pour((3,-6,16),level,start=42,end=63,approach=36,contact=57,width=.57)
        jug.parent = group('Bring water between stirs')
        for f in FRAMES:
            t = 1-ease(f,31,42)+ease(f,68,80)
            key(jug.parent,f,(24*t,0,0))
    elif stage==12:
        taste(broth,level,RED,start=2)
        spoon = broth.modifiers['Spoon displacement'].object.parent
        for f in range(46,106):
            t = ease(f,46,59)
            key(spoon,f,(4.15+24*t,.1-14*t,SAUCE+5.75+5*t))
        squeeze_lemon((-9.5,-4,SAUCE),62,94)
    elif stage==13:
        pour_tablespoon('Olive oil',GOLD,(1.5,1.92,12.7),level,12,30)
        shake(layer,[],pepper=True,level=SAUCE,first=78,duration=15)
    for start,end,angle in _turns(stage):
        sweep(layer,start,end,angle,depth=.82)
