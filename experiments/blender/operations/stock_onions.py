"""Save the paper for the stock, char the cut faces and fry the filling onions."""

from math import cos, pi, sin

import bpy

from assets.appliances.hob import Heat
from assets.cookware.board import board
from assets.cookware.skillet import FLOOR, skillet
from assets.cookware.strainer import strainer, wire_height
from assets.ingredients.board_cuts import DICE_PITCH, aromatic_die
from assets.ingredients.bouquet import bulb_half
from assets.ingredients.peels import COPPER, ONION_R, onion, skin
from assets.utensils.fork import fork
from assets.utensils.knife import knife
from core.camera import camera
from core.materials import linear
from core.motion import ease, hidden_at, key, scale_at
from core.palette import STEEL
from core.primitives import group
from core.timing import FRAMES
from effects.rinse_water import rinse_water
from effects.steam import steam
from operations.crosscuts import stroke
from operations.peel import peel_onion_skin
from operations.peel_and_dice import CENTER, HALVE, LANE, _peel, _roll
from operations.preheat import skillet_hob
from operations.prep_sequence import sequence
from operations.sweat_onion import sweat_onion


def _halve(view):
    board()
    _peel(False)
    tool = knife()
    key(tool, 26, (38, LANE, 10.1))
    stroke(tool, HALVE, (CENTER, LANE), 0, 3.38, 9.91, 14)
    key(tool, 61, (38, LANE, 8))
    for side in (-1, 1):
        half = bulb_half()
        for item in half.children_recursive:
            if item.type != 'EMPTY':
                hidden_at(item, HALVE-1, True)
                hidden_at(item, HALVE, False)
        _roll(half, side, CENTER+3.68*side)
    camera((0, 1, 3), 46, 44 if view == 'main' else 59)


def _wash_paper(view):
    from assets.fixtures.faucet import faucet

    _, lever = faucet(STEEL)
    for f, angle in ((1, .31), (11, .99), (74, .99), (83, .31)):
        key(lever, f, rot=(0, angle, 0))
    sieve = strainer(STEEL)
    for i in range(8):
        def surface(t, s, i=i):
            x, y = 4.2*(1-t), 2*s*(.42+.85*sin(pi*t))
            return x, y, .16+.109*i+wire_height((x*x+y*y)**.5)+.73*s*s
        flap, _ = skin('Saved onion skin', sieve, COPPER, surface)
        flap.rotation_euler.z = i*pi/4
    def position(f):
        return 1.26*sin(f*.14), .36+.85*cos(f*.17), .58
    for f in FRAMES:
        key(sieve, f, position(f))
    rinse_water(sieve, position, surface=1.94)
    camera((1.5, 0, 4), 33, 39 if view == 'main' else 60, 10)


def save_paper(view):
    sequence(view, (68, _halve), (105, _wash_paper))


def char(view):
    pan = skillet()
    pan.rotation_euler.z = 1.37
    skillet_hob(pan, Heat.MEDIUM_HIGH)
    for index, x in enumerate((-5.1, 4.15)):
        half = bulb_half(browning=True)
        half['inside'] = pan['wall']
        for f in FRAMES:
            down = ease(f, 5+index*9, 22+index*9)
            up = ease(f, 74, 91) if index else 0
            angle = 2.12*ease(f, 80, 102) if index else 0
            key(half, f, (x, 0, FLOOR+7.5*(1-down)+15.6*up), (0, angle, 0))
        wisp = steam(None, x, 1.93, 1.22, 6.46, x)
        for f in (20, 54, 74, 94):
            scale_at(wisp, f, (.68*(ease(f, 20, 54)-ease(f, 74, 94)),)*3)
    # Lift the second half on the inserted fork to show the blackened rings.
    tool = fork()
    for part in tool.children:
        if part.name.startswith('Tine'):
            part['insert_into'] = half.name
            part['insertion'] = [60, 105]
    for f in FRAMES:
        angle = 2.12*ease(f, 80, 102)
        height = 1.74+7*(1-ease(f, 48, 73))
        key(tool, f, (x+sin(angle)*height+36*(1-ease(f, 39, 56)), 0,
                      FLOOR+15.6*ease(f, 74, 91)+cos(angle)*height),
            (0, angle-1.42, 0))
    camera((-1.5, 0, 4.4), 62, 46 if view == 'main' else 59, -4)


def dice_pair(view):
    board()
    tool = knife()
    key(tool, 20, (39, -4, 9.5))
    for batch, lane in enumerate((-3.83, 4.23)):
        first = 32+batch*11
        onion_x = -2.52
        root = onion(onion_x, lane)
        paper = group('Paper', root.location)
        peel_onion_skin(paper, 1+batch*4, stagger=1, duration=12)
        key(paper, 23, paper.location)
        key(paper, 31, (-32, lane, 0))
        for part in root.children:
            hidden_at(part, first-1, False)
            hidden_at(part, first, True)
        stroke(tool, first, (onion_x, lane), 0, 3.4, 7.6, 11)
        hits = [55+batch*24+5*i for i in range(5)]
        for i, hit in enumerate(hits):
            stroke(tool, hit, (onion_x, lane+(i-2)*DICE_PITCH), 0, 0, 4.1, 5)
        for side in (-1, 1):
            half = group('Bulb half')
            for f in range(first, first+13):
                spread = ease(f, first, first+6)
                a = -side*pi/2*(1-ease(f, first+6, first+12))
                key(half, f, (onion_x+3.66*side*spread, lane, ONION_R*abs(sin(a))), (a, 0, 0))
            for row in range(6):
                hit = hits[min(row, 4)]
                y = DICE_PITCH*(row-2.5)
                for col in range(5):
                    piece = aromatic_die((0, y, 0), row, col, 6, 5, ONION_R, '#fff3cd', onion=True)
                    piece.parent = half
                    for obj in piece.children:
                        hidden_at(obj, first-1, True)
                        hidden_at(obj, first, False)
                    key(piece, hit, piece.location)
                    key(piece, hit+6, (side*2.7+.61*(2-col), y-.31*(5-row), 0),
                        (0, 0, .057*sin(col+row)))
    key(tool, 105, (1, 7, 5.9))
    camera((0, 0, 3), 49, 45 if view == 'main' else 61, 4)


def golden(view):
    sweat_onion(view, tablespoons=2)
    # Retain the shared transfer and softening, but continue past translucent.
    for name, shade in (('Onion flesh', '#f7be59'), ('Onion layers', '#be6823')):
        shader = bpy.context.scene.objects[name].active_material.node_tree.nodes['Principled BSDF']
        for channel, value in (('Base Color', linear(shade)), ('Alpha', .91)):
            shader.inputs[channel].default_value = value
            shader.inputs[channel].keyframe_insert('default_value', frame=101)
