"""Transfer the chopped stems, onion and six cut forks, then cook in a half-litre of stock."""

from math import atan, pi

from mathutils import Vector

from assets.appliances.hob import Heat, hob
from assets.containers.measuring_jug import DEPTH, RADIUS, measuring_jug
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients.broccoli import floret
from assets.ingredients.broccoli_stem import BRANCH, FORK, PITCH, TRUNK, stem_piece
from assets.ingredients.dice import onion_dice
from assets.utensils.transfer import transfer_board
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES, LAST
from effects.boil import rolling_boil
from effects.liquids import horizontal_cut, liquid
from effects.simmer import simmer
from effects.steam import steam
from operations.covered_grain import _cover
from operations.pour import flow, tip
from operations.slide import slide

BROTH = '#eabc54'
COOKED = '#b7bd4c'
PUREE = '#90bb42'
LEVEL = 3.68
HOT = 4.12
SMOOTH = 4.63
COIN = .49*PITCH
BED = POT_FLOOR+2*COIN
# The long stems lie crosswise in two rows, buds pointing out. Leave a well
# between the stalks for the blender once the two middle forks are lifted out.
FORKS = ((-4.4, -2.83), (-4.4, 2.83), (0, -2.83), (0, 2.83), (4.4, -2.83), (4.4, 2.83))
RESERVE = (2, 3)


def _board(start, end, *, second=False):
    board = transfer_board()
    poses = {}
    for f in FRAMES:
        advance = ease(f, start-12, start)
        leave = ease(f, end+2, end+14)
        sweep = ease(f, start-4, end+4)
        tilt = (.39+.1*sweep)*advance-.44*leave
        x = (-2 if second else -3.4)+(9.7 if second else 12.9)*sweep
        x += (42 if second else 9)*(1-advance)+34*leave
        y = 18*(1-advance) if second else -18*leave
        lip = Vector((x, y, 10.83))
        key(board, f, lip, (0, -tilt, 0))
        poses[f] = lip, tilt
    return poses


def _bed(pan, poses):
    # Flat cross-sections support the crowns. The thicker trunk pieces have
    # their own wide lane. Each lane is ordered from the working lip inward.
    rows = (
        ((-6.64, -3.3), (-4.4, -4.18), (-2.23, -6.31), (0, -6.38), (2.23, -6.31), (4.4, -4.18), (6.64, -3.3)),
        ((-6.64, -1.6), (-4.4, -1.98), (-2.23, -4.68), (0, -4.18), (2.23, -4.68), (4.4, -1.98), (6.64, -1.6)),
        ((-6.64, .1), (-4.4, .18), (-2.5, -3.14), (2.5, -3.14), (4.4, .18), (6.64, .1)),
        ((-6.64, 1.8), (-4.4, 1.98), (-2.31, 3.14), (2.31, 3.14), (4.4, 1.98), (6.64, 1.8)),
        ((-4.4, 4.36), (0, 4.36), (4.4, 4.36)),
    )
    thin = iter((root, i) for root in (BRANCH, FORK, BRANCH) for i in range(round(root.length/PITCH)))
    pieces = []
    for row, lane in enumerate(rows):
        for col, (x, y) in enumerate(lane):
            bx = 7.35+(col-(len(lane)-1)/2)*(4.15 if row == 4 else 2.04)
            by = (-4.46, -2.46, -.46, 1.46, 3.96)[row]
            cut = group('Prepared vegetable', parent=pan)
            cut['inside'] = pan['wall']
            if row == 4 or abs(x) == 4.4 or x == 0 or (row == 3 and col == 0):
                root, i = (TRUNK, col) if row == 4 else next(thin)
                coin = stem_piece(root, i, cut)
                coin.rotation_euler.x = -pi/2
                coin.location = 0, -root.cross_section(1-(i+.5)*PITCH/root.length)[0], COIN
                radius = root.radius
            else:
                die = onion_dice(cut, pulp='#fff3ce', peel='#efcd83')
                die['role'] = 'rigid'
                die.location.z = .56
                radius = .85
            if poses:
                slide(cut, poses, 12+round(2.5*(bx-1.23)), bx, by, .048, 0, (x, y, POT_FLOOR), 0, radius+.1)
            else:
                cut.location = x, y, POT_FLOOR
            pieces.append(cut)
    return pieces


def crown(i, parent=None, *, cooked=False, cooking=False):
    piece = group('Divided broccoli', parent=parent)
    side = 1 if i%2 else -1
    bud = floret(piece, side, i, cooked=cooked)
    if cooking:
        for index, shade in enumerate(('#8dae4b', '#386d21', '#4b8c2c', '#6ca43a')):
            initial = bud.data.materials[index].name
            bud.data.materials[index] = tint(initial, [(31, initial), (92, shade)])
    # Work in the centre of the cut's footprint, not at the stem origin.
    bud.rotation_euler.z = 0 if side == 1 else pi
    bud.location = -1.29, -side*2.7, -min(v.co.z for v in bud.data.vertices)
    return piece


def vegetables(pan, *, adding=False, cooked=False, cooking=False, reserved=False):
    pieces = _bed(pan, _board(12, 43) if adding else None)
    bunches = {}
    if adding:
        poses = _board(61, 85, second=True)
    for i, (x, y) in enumerate(FORKS):
        if reserved and i in RESERVE:
            continue
        fork = crown(i, pan, cooked=cooked, cooking=cooking)
        if i not in RESERVE or not cooked:
            fork['inside'] = pan['wall']
        if adding:
            slide(fork, poses, 61+12*(i//2), 3+4.34*(i//2), y, .018, 0, (x, y, BED), 0, 1.46)
        else:
            fork.location = x, y, BED
        bunches[i] = fork
    return pieces, bunches


def broth(pan, color, level, *, heat=None, warming=False, covering=False, pouring=False):
    if heat:
        hob(pan, heat)
    floor = POT_FLOOR+.025
    stock = liquid(cyl('Vegetable soup', (0, 0, 0), 8.96, 1, color, parent=pan, n=96))
    top = group('Soup surface', parent=pan)
    for r, a in ((7.73, 1.97), (8.22, 3.7), (7.54, 4.75), (8.35, .39)):
        liquid(tube('Soup gleam', arc(r, a, a+.52, .015), .056, '#fff0ac', top))
    for f in FRAMES:
        h = level(f) if callable(level) else level
        key(stock, f, (0, 0, (h+floor)/2))
        scale_at(stock, f, (1, 1, h-floor))
        key(top, f, (0, 0, h))
    if pouring:
        scale_at(top, 25, (0,)*3)
        scale_at(top, 34, (1,)*3)
    else:
        for i, x in enumerate((-4.33, .6, 4.16)):
            wisp = steam(top, x, 4.93, .12, 7.24+i*.83, i*2.33)
            if warming or covering:
                start, end = (29, 68) if warming else (66, 79)
                scale_at(wisp, start, (0 if warming else 1,)*3)
                scale_at(wisp, end, (1 if warming else 0,)*3)
    return top, stock


def add(view):
    vegetables(pot(0), adding=True)
    camera((9, 0, 7.44), 47, 49 if view == 'main' else 64)


def stock(view):
    pan = pot(-5.4)
    vegetables(pan)
    start, end, flight = 20, 84, 5

    def level(f):
        floor = POT_FLOOR+.025
        return floor+(LEVEL-floor)*ease(f, start+flight, end+flight)

    color = translucent('Clear vegetable broth', BROTH, .66)
    broth(pan, color, level, pouring=True)
    jug = measuring_jug()
    # Use the same larger graduated jug as the half-litre grain dose.
    size = 1.05
    jug.scale = (size,)*3
    radius, depth = RADIUS*size, DEPTH*size
    inside = [(radius, -depth), (radius, 0)]
    plane = horizontal_cut('Measured broth', [(0, -DEPTH), (RADIUS, -DEPTH), (RADIUS, 0), (0, 0)], color, jug)
    contact = atan((depth-500/(pi*radius**2))/radius)
    lip = (-.1, 0, 16.91)
    angles = tip(jug, plane, inside, lip, contact, start, end, approach=1, retreat=(end+flight, LAST), offset=8.1)
    flow('Broth stream', BROTH, lip, -3.1, level, 1.03, angles, flight)
    camera((.21, 0, 9.18), 46, 53 if view == 'main' else 60)


def boil(view):
    pan = pot(0)
    vegetables(pan)
    surface, _ = broth(pan, translucent('Clear vegetable broth', BROTH, .66), LEVEL,
                       heat=Heat.TO_MEDIUM, warming=True)
    rolling_boil(surface, 46, LAST, color='#f3bf43')
    camera((4.59, -.35, 3.34), 39, 50 if view == 'main' else 65)


def cover(view):
    pan = pot(0)
    vegetables(pan, cooking=True)
    color = tint(BROTH, [(35, BROTH), (94, COOKED)])
    opacity = color.node_tree.nodes['Principled BSDF'].inputs['Alpha']
    for f, alpha in ((35, .66), (94, .94)):
        opacity.default_value = alpha
        opacity.keyframe_insert(data_path='default_value', frame=f)
    top, _ = broth(pan, color, lambda f: LEVEL+(HOT-LEVEL)*ease(f, 35, 94), heat=Heat.TO_LOW, covering=True)
    rolling_boil(top, -10, 28, color='#f3bf43')
    simmer(top, gentle=True)
    _cover(pan, placing=True)
    camera((4.38, -.43, 4.62), 39, 53 if view == 'main' else 67)
