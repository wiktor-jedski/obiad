"""Draw a spoon through thick batter, roll the spoon over and press with its back."""

from math import cos, exp, pi, sin

from assets.cookware import salad_bowl, skillet
from assets.ingredients.fritter import CHEESE, ZUCCHINI, fritter, reshape
from assets.ingredients.fritter_batter import batter
from assets.utensils.tablespoon import ASPECT, tablespoon
from core.camera import camera
from core.motion import ease, hidden_at, key
from operations.french_toast import COUNTER
from operations.fritter_fry import (
    BOARD_TOP,
    PAN,
    ROWS,
    contact_heat,
    oiled_pan,
    shaping_board,
)

# Lowest point on the outside of the inclined bowl, measured from the spoon's lip.
TILT = .235
OFFSET = .91*ASPECT*cos(TILT)-1.3*sin(TILT)
BACK = 1.3*cos(TILT)+.91*ASPECT*sin(TILT)


def _take(bed, mix, row, start):
    """The flecks and the binder sink together into each scoop mark."""
    if not bed.data.shape_keys:
        bed.shape_key_add(name='Rested mixture')
    mark = bed.shape_key_add(name='Spoon track', from_mix=False)
    portion = mix.radius**2*mix.thickness
    for p in mark.data:
        x, y, z = p.co
        if mix is CHEESE:
            # Nine cutlets are already on the board. The three overlapping
            # spoon tracks together remove the remaining portion.
            weight = exp(-((y-row)/2.45)**2)
            total = sum(exp(-((y-r)/2.45)**2) for r in (4.12, 0, -4.12))
            removing = .96*weight/total
        else:
            furrow = exp(-((x+.85)/3.35)**2-((y-row)/1.98)**2)
            removing = portion*(.003+.026*furrow)
        p.co.z -= (z-salad_bowl.FLOOR)*removing
    for frame, value in ((start+4, 0), (start+10, 1)):
        mark.value = value
        mark.keyframe_insert('value', frame=frame)


def _press(tool, cake, mix, i, start, duration, target):
    x, y, z = target
    pressed = reshape(cake, mix, i, 'cake', start, start+duration)
    for n in range(duration*2+1):
        u = ease(n*.5, 0, duration)
        top = z+mix.mound+(mix.thickness-mix.mound)*u
        pressed.value = u
        pressed.keyframe_insert('value', frame=start+n*.5)
        key(tool, start+n*.5, (x+OFFSET, y, top+BACK+.01), (0, -TILT, 0))


def _spoonful(tool, cake, mix, i, start, bowl_x, row, target):
    x, y, z = target
    # Food enters at the submerged leading edge. Until the spoon rises the
    # bottom follows the cup and the top pulls away from the sticky mixture.
    hidden_at(cake, start+3.5, True)
    hidden_at(cake, start+4, False)
    cake.shape_key_add(name='Heaping spoon')
    loading = cake.shape_key_add(name='Fill spoon')
    for p in loading.data:
        if p.co.z < 0:
            p.co.z *= .02
    for t, amount in ((4, 1), (7.5, 0)):
        loading.value = amount
        loading.keyframe_insert('value', frame=start+t)
    for n in range(37):
        t = n/2
        scoop = ease(t, 2, 6)
        dip = ease(t, 0, 4)-ease(t, 6, 10)
        travel = ease(t, 9, 16)
        roll = ease(t, 14, 18)
        pos = (bowl_x+1.54-3.63*scoop+(x-bowl_x+2.09)*travel,
               row+(y-row)*travel,
               10.1-(10.1-COUNTER-2.85)*dip+(z+6.05-10.1)*roll)
        tilt = -.49*(1-ease(t, 6.5, 10))
        key(tool, start+t, pos, (pi*roll, tilt, 0))
        if t >= 4:
            key(cake, start+t, pos, (pi*(roll-1), tilt, 0))
    # Fall vertically from the upturned spoon, then soften on contact. Anchor
    # the lowest ring right on the work surface as the mixture spreads.
    for n in range(1, 6):
        t = n/5
        key(cake, start+18+n*.5, (x, y, z+6.05+(mix.heap-6.05)*t*t))
    settle = reshape(cake, mix, i, 'mound', start+20.5, start+23)
    settle.relative_key = cake.data.shape_keys.key_blocks[0]
    for n in range(6):
        t = ease(n, 0, 5)
        settle.value = t
        settle.keyframe_insert('value', frame=start+20.5+n*.5)
        key(cake, start+20.5+n*.5, (x, y, z+mix.heap+(mix.thickness/2-mix.heap)*t))
    key(tool, start+21, (x, y, z+7.4), (pi, 0, 0))
    key(tool, start+24, (x+OFFSET, y, z+6.78), (0, -TILT, 0))
    if mix in (CHEESE, ZUCCHINI):
        _press(tool, cake, mix, i, start+25, 4, target)
    key(tool, start+31, (x+OFFSET, y, 10.1), (0, -.38, 0))


def portion(view, *, mix):
    board = mix is CHEESE
    if board:
        last = shaping_board(0, BOARD_TOP)
        places = [(last, y, BOARD_TOP) for y in ROWS]
        bowl_x = -33.2
    else:
        pan = oiled_pan()
        places = [(*point, skillet.FLOOR) for point in PAN]
        bowl_x = -31.5
    bowl = salad_bowl.bowl().parent
    bowl.location = bowl_x, 0, COUNTER
    bed = batter(mix.meal, bowl)
    if board:
        for vertex in bed.data.vertices:
            vertex.co.x *= .48
            vertex.co.y *= .77
            vertex.co.z = salad_bowl.FLOOR+.88*(vertex.co.z-salad_bowl.FLOOR)
    tool = tablespoon()
    for i, target in enumerate(places):
        start = 1+35*i
        row = 4.12*(1-i)
        _take(bed, mix, row, start)
        cake = fritter(mix, i, initial='spoon')
        _spoonful(tool, cake, mix, i, start, bowl_x, row, target)
        if not board:
            contact_heat(pan, mix, i, start+21)
    key(tool, 105, (5 if board else -10, -5, 11), (0, -.6, 0))
    camera((-8 if board else -12, 1.65 if board else 4.85, 3.4), 81 if board else 70,
           46 if view == 'main' else 55)


def flatten(view, *, mix):
    pan = oiled_pan()
    tool = tablespoon()
    for i, (x, y) in enumerate(PAN):
        start = 9+33*i
        cake = fritter(mix, i, initial='mound', wall=pan['wall'])
        cake.location = x, y, skillet.FLOOR+mix.thickness/2
        contact_heat(pan, mix, i, start+7)
        key(tool, start-8, (x+OFFSET+1.8, y, 7.9), (0, -.66, 0))
        _press(tool, cake, mix, i, start, 13, (x, y, skillet.FLOOR))
        key(tool, start+23, (x+OFFSET, y, 6.45), (0, -.46, 0))
    key(tool, 105, (7, -5, 8.4), (0, -.81, 0))
    camera((.7, 5.4, 3.55), 55 if view == 'main' else 67, 38 if view == 'main' else 54)
