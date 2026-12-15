"""Load, season and toss vegetables in the uncovered copper roaster."""

from math import cos, pi, sin, tau

from mathutils import Euler, Vector

from assets.cookware.roaster import roaster
from assets.ingredients.garlic import clove
from assets.ingredients.hokkaido import DIE, FLESH, SKIN, squash_cube
from assets.ingredients.onion_wedge import wedge
from assets.ingredients.seasoning import peppercorn, salt_crystal
from assets.utensils.shaker import shaker
from assets.utensils.tablespoon import tablespoon
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, box
from core.timing import FRAMES
from effects.liquids import liquid
from operations.oil import GOLD, drizzle

FLOOR = .65
TOP = FLOOR+2*DIE
PITCH = 2.53


def _load(piece, release, offset):
    """Set down each handful before another enters the same space."""
    end = piece.location.copy()
    begin = end+Vector((offset, 0, 15.4+5*(release//40)-end.z))
    high = Vector((end.x, end.y, 13.45))
    key(piece, release-14, begin)
    key(piece, release, high)
    for dt in range(1, 11):
        t = dt/10
        key(piece, release+dt, high.lerp(end, t*(.21+.79*t)))


def vegetable_bed(*, load=False, roasted=False, bake=False):
    dish = roaster()
    upper = {}

    def shade(raw, hot):
        return tint(raw, [(40, raw), (70, hot)]) if bake else finish('Roasted', hot, .29) if roasted else raw

    orange = [shade(raw, hot) for raw, hot in ((FLESH, '#db6f15'), ('#ff9925', '#cc5d0c'),
                                               ('#ffa529', '#e77b17'))]
    skin = shade(SKIN, '#a93014')
    for layer, nx, ny in ((0, 4, 2), (1, 2, 1)):
        for i in range(-nx, nx+1):
            for j in range(-ny, ny+1):
                index = 11*i+5*j+layer
                cube = squash_cube(index, orange[index%3], skin, skin_face=index%5)
                cube.parent = dish
                cube.rotation_euler.z = .056*sin(index*4.31)
                cube.location = (PITCH*i+.027*cos(j*4), PITCH*j+.038*sin(i*3), FLOOR+DIE*layer)
                if layer:
                    upper[i, j] = cube
                if load:
                    _load(cube, 15+layer*29+2*(i+nx), 49)

    onion = shade('#fbefca', '#e9ba72')
    inner = shade('#fffceb', '#ffd793')
    garlic = shade('#ffe4ac', '#d5a25c')
    aromatics = []
    for side in (-1, 1):
        for lane in (-1, 1):
            for outer in (False, True):
                pos = (7.12*side, 3.48*lane, FLOOR+DIE) if outer else (3.49*lane, 3.88*side, FLOOR+DIE)
                item = wedge(dish, pos)
                item.rotation_euler.z = -side*pi/2 if outer else pi/2*(1-side)
                obj = next(c for c in item.children if c.name.startswith('Onion segment'))
                obj.data.materials[0] = finish('Onion', onion, .37)
                obj.data.materials[1] = finish('Cut onion', inner, .37)
                aromatics.append(item)
    for side in (-1, 1):
        for lane in (-1, 0, 1):
            item = clove(dish, (10.72*side, 4.1*lane, FLOOR+DIE-.029), side=side)
            item.rotation_euler.z = -pi/2
            item.data.materials[0] = finish('Split garlic', garlic, .42)
            aromatics.append(item)
    for i, item in enumerate(aromatics):
        item['body'] = item.name
        if load:
            _load(item, 69 if i < 8 else 91, -48 if i < 8 else 48)
    return dish, upper, aromatics


def place_vegetables(view):
    vegetable_bed(load=True)
    camera((0, 0, 8.44), 45, 50 if view == 'main' else 64, 5)


def sprinkle(items, pitch, *, cheese, animate):
    """Carry grains from a moving cap or low spoon lip to the face they will cling to."""
    names = ('Thyme', 'Chilli flake') if cheese else ('Salt', 'Pepper', 'Paprika', 'Italian herb')
    shades = ('#426d28', '#cb3017') if cheese else ('#fffef3', '#36251e', '#c43d0b', '#4d732a')
    for n, (name, shade) in enumerate(zip(names, shades, strict=True)):
        jar = not cheese and n < 2
        start = (14+n*44) if cheese else (7+24*n)
        duration = 24 if cheese else 13
        first, last = start, start+duration
        y = (-.69 if n%2 else .69) if cheese else (-2.28, 2.28, -.51, .51)[n]
        if animate:
            if jar:
                tool, holes = shaker(pepper=bool(n))
            else:
                tool = tablespoon()
                heap = ball(name+' measure', (0, 0, -.38), (1.96, 1.26, .79), shade, tool)
                heap['role'] = 'soft'
            for child in tool.children_recursive:
                hidden_at(child, first-6, True)
                hidden_at(child, first-5, False)
                hidden_at(child, last+4, False)
                hidden_at(child, last+5, True)
        for f in range(first-9, last+12):
            t = (f-first)/duration
            travel = ease(f, first-2, last+2)
            reach = ease(f, first-5, first)-ease(f, last, last+5)
            x = (travel-.5)*8.91
            pulse = sin(t*tau*2)
            if jar:
                rot = Euler((.51, (-2.34+.16*pulse)*reach, 0))
                pos = Vector((x+.69, y, 14.54+.34*pulse))
            else:
                rot = Euler(((1.46+.28*t+.17*pulse)*reach, 0, 0))
                pos = Vector((x, y+.29, 15.19+.45*pulse))
                if animate:
                    remaining = (1-ease(f, first-1, last+1))**.45
                    scale_at(heap, f, (remaining,)*3)
                    key(heap, f, (0, -1.53*(1-remaining), -.38*remaining))
            if animate:
                pos.x += 39*(1-reach)
                key(tool, f, pos, rot)
            if not first <= f <= last:
                continue
            for lane in range(1 if cheese or jar else 2):
                dx = x+(.31 if lane else -.26)+.17*pulse
                dy = y+.33*cos(5*f)+.17*lane
                i, j = round(dx/pitch), round(dy/pitch)
                owner = items[i, j]
                local = owner.matrix_basis.inverted() @ Vector((dx, dy, owner.location.z))
                local.x, local.y = (max(-.86, min(.86, v)) for v in local.xy)
                local.z = (2.6 if cheese else DIE)+(.16 if jar else .042)
                if jar:
                    grain = peppercorn(owner, local) if n else salt_crystal(owner, local, f)
                else:
                    grain = box(name, local, (.42, .17, .104), shade, .047, owner, (0, 0, f*1.72))
                grain['role'] = 'particle'
                if not animate:
                    continue
                if jar:
                    source = holes[2+f%2]+Vector((0, 0, .34))
                else:
                    source = Vector((dx-x, -2.12, .29))
                release = owner.matrix_basis.inverted() @ (pos+rot.to_matrix() @ source)
                hidden_at(grain, f-1, True)
                hidden_at(grain, f, False)
                for dt in range(9):
                    u = dt/8
                    p = release.lerp(local, u)
                    p.z = release.z+(local.z-release.z)*u*(.29+.71*u)
                    key(grain, f+dt, p)


def season_vegetables(view):
    _, upper, _ = vegetable_bed()
    sprinkle(upper, PITCH, cheese=False, animate=True)
    camera((2.91, 0, 9.18), 47, 47 if view == 'main' else 61, 7)


def oil_pass(items, pitch, *, cheese, animate):
    level = (TOP+2.6 if cheese else TOP)
    finish_frame = 69 if cheese else 43
    if animate:
        drizzle((3, 0, 19.16), lambda f: level, start=13, end=finish_frame, flight=5,
                travel_x=8.92, travel=3.64, width=.33 if cheese else .49)
    gloss = finish('Olive oil', GOLD, .18)
    for f in range(13, finish_frame, 2):
        t = ease(f, 13, finish_frame)-.5
        x, y = 8.92*t, 3.64*t
        owner = items[round(x/pitch), round(y/pitch)]
        pos = owner.matrix_basis.inverted() @ Vector((x, y, owner.location.z))
        pos.z = (2.6 if cheese else DIE)+.018
        size = .32+.084*sin(f*2)
        oil = liquid(ball('Oil dressing', pos, (size, size, .079), gloss, owner))
        if animate:
            scale_at(oil, f+4, (0,)*3)
            scale_at(oil, f+9, (1,)*3)


def toss(view):
    dish, upper, aromatics = vegetable_bed()
    sprinkle(upper, PITCH, cheese=False, animate=False)
    oil_pass(upper, PITCH, cheese=False, animate=True)
    # Two short upward flicks. The centre turns through a quarter turn while
    # the alternating rows are at different heights over their neighbours.
    for f in FRAMES:
        pulse = sum(ease(f, t, t+6)-ease(f, t+6, t+19) for t in (52, 77))
        key(dish, f, (0, -1.22*pulse, 2.59*pulse), (.12*pulse, 0, 0))
    for (i, j), item in upper.items():
        end = item.location.copy()
        angle = item.rotation_euler.z
        for f in range(57, 105):
            flight = 0
            turn = 0
            for t in (58, 83):
                u = max(0, min(1, (f-t)/19))
                flight += 4*u*(1-u)
                turn += ease(f, t+5, t+14)
            rise = 4.35+3.26*((i+j)%2)
            key(item, f, end+Vector((0, .37*flight, rise*flight)), (0, 0, angle+pi/2*turn))
    for i, item in enumerate(aromatics):
        end = item.location.copy()
        for f in range(57, 105):
            flight = sum(ease(f, t, t+8)-ease(f, t+8, t+17) for t in (59, 84))
            key(item, f, end+Vector((0, 0, (1.76+.38*sin(i))*flight)))
    camera((4.58, 0, 9.12), 51, 45 if view == 'main' else 59, 6)
