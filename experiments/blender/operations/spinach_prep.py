"""Wash a basket of baby leaves and chop pressed stacks across the midribs."""

from math import cos, sin, tau

from assets.cookware.basket import basket
from assets.cookware.plate import FLOOR, plate
from assets.fixtures.faucet import faucet
from assets.ingredients.baby_spinach import PITCH, ROWS, leaf
from core.camera import camera
from core.materials import finish
from core.motion import ease, key, scale_at
from core.primitives import ball, group
from core.timing import FRAMES
from effects.leaf_water import leaf_spray, runoff
from effects.liquids import liquid
from operations.cut import draw, station
from operations.pat_dry import pat_dry
from operations.rinse import basket_position


def dry_spinach(view):
    plate().location.z = -FLOOR
    bed = group('Wet spinach')
    pat_dry((0, 0, 1.99), length=16.8, width=13, water=True)
    for i in range(6):
        x = (i%3-1)*5.4*(1 if i < 3 else -1)
        y = -3 if i < 3 else 3
        pile = group('Nest of leaves', (x, y, 0), bed)
        pile['role'] = 'soft'
        start = 1+16*i
        for j in range(8):
            blade = leaf(pile, (1.42*cos(2.4*j+i), 1.04*sin(2.4*j+i), .26*j), i+j)
            blade.rotation_euler.z = i*.38+2.42*j
            if j >= 6:
                _dew(blade, i+j, start+8, start+5)
        for press in range(6):
            dx = (press%3-1)*5.4*(1 if press < 3 else -1)
            if abs(dx-x) > 6:
                continue
            low = .85 if press == i else .88
            for dt, h in ((0, 1), (6, low), (9, low), (14, .94)):
                scale_at(pile, 1+16*press+dt, (1, 1, h))
    camera((0, 1.64, 2.67), 43 if view == 'main' else 46, 39 if view == 'main' else 54, 7)


def _dew(blade, i, start, end):
    drop = liquid(ball('Dew', (.58*cos(i), .85*sin(5*i), .15), (.184, .21, .132), '#a4eaf3', blade))
    for f, size in ((start, 0), (end, 1)):
        scale_at(drop, f, (size,)*3)


def rinse_spinach(view):
    _, lever = faucet(finish('Satin stainless', '#bdd4da', .31, .44))
    for f, angle in ((1, .31), (7, .99), (76, .99), (84, .31)):
        key(lever, f, rot=(0, angle, 0))
    tub = basket()
    layers = 7
    for n in range(layers):
        for k in range(7):
            i = n*7+k
            a = tau*k/6+n*.51
            r = 4.65 if k else .44
            blade = leaf(tub, (r*cos(a), r*sin(a), n*.54+.12*(k % 3)), i)
            blade.rotation_euler.z = a+.21*sin(i)
            if n == layers-1:
                _dew(blade, i, 10+7*k, 21+7*k)
    heights, tracks = {}, [{}, {}, {}]
    for f in FRAMES:
        x, y, z = basket_position(f)
        x, y = x+2.64, y-1.1
        key(tub, f, (x, y, z), (0, 0, 1.83*ease(f, 9, 79)))
        heights[f] = z+3.45
        for i, track in enumerate(tracks):
            track[f] = x+2.6*(i-1), y+.85*sin(4*i), z
    leaf_spray(heights)
    for i, track in enumerate(tracks):
        runoff(track, 16+4*i, 92+3*i)
    camera((0, -1.2, 4.5), 36 if view == 'main' else 39, 27 if view == 'main' else 42, 4)


def chop_spinach(view):
    tool = station()
    strikes = [(11+11*j, -1.9+(j+1)*PITCH, 11) for j in range(ROWS-1)]
    draw(tool, strikes, 4.3, initial_chops=len(strikes))
    for lane, x in enumerate((-6.18, -1.48, 3.22)):
        for j in range(ROWS):
            y = -1.9+(j+.5)*PITCH
            stack = group('Leaf stack', (x, y, 0))
            hit = strikes[min(j, ROWS-2)][0]
            for i in range(7):
                blade = leaf(stack, (.11*sin(i), 0, i*.186), 7*lane+i, row=j)
                key(blade, hit, blade.location, (0, 0, 0))
                key(blade, hit+6, (.083*i*sin(4*i+lane+j), -.019*i, i*.116),
                    (0, 0, .008*i*cos(1.7*i+j)))
            count = ROWS-1-j
            key(stack, hit, stack.location, (0, 0, 0))
            key(stack, hit+7, (x+.41*(lane-1)*count+.35*cos(3*j+lane), y-.98*count, 0),
                (0, 0, .093*sin(lane+4*j)))
