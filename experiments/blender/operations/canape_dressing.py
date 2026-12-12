"""Dress each toast from the low rim, interrupting the flow between pieces."""

from bisect import bisect_right
from math import cos, pi, sin

from assets.cookware.mixing_bowl import BOWL_INNER, mixing_bowl
from assets.ingredients.baguette import COUNT
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.primitives import tube
from core.timing import FRAMES
from effects.liquids import liquid, set_level
from operations.canape_garnish import sprinkle
from operations.canapes import TOP, cheese_centre
from operations.crostini import frame_camera
from operations.pour import flow, volume
from operations.vinaigrette import LEVEL, MIXED, dressing

FLIGHT = 3
THROW = 2.85
LIP = 10.83


def _spots():
    """Follow each column, reversing at its end. Slow down for the first four."""
    start = 8
    for col in range(6):
        for row in range(4):
            i = col+6*(3-row if col%2 else row)
            x, y = cheese_centre(i)
            direction = 1 if col%2 == 0 else -1
            end = start+((6, 6, 3, 3)[row] if not col else 2)
            reach = 1.47 if i%8 in (0, 7) else 2.19
            yield i, start, end, (x-.82, y-reach*direction), (x+.82, y+reach*direction)
            start = end+(2 if row == 3 else 1)+(2 if row == 3 and col == 2 else 0)


def _surface(supports, x, y):
    height = TOP
    for surface in supports:
        hit = surface.tree.ray_cast((x, y, 6), (0, 0, -1))[0]
        if hit:
            height = max(height, hit.z)
    return height


def _trail(run, start, end, a, b, supports, moving):
    path = []
    for i in range(17):
        x, y = (u+(v-u)*i/16 for u, v in zip(a, b))
        path.append((x, y, _surface(supports, x, y)+.026))
    line = liquid(tube('Vinaigrette trail', path, .234, run))
    if moving:
        for f, amount in ((start+FLIGHT, 0), (end+FLIGHT, 1)):
            line.data.bevel_factor_end = amount
            line.data.keyframe_insert('bevel_factor_end', frame=f)
    return line, path


def _pour(material, spots, trails):
    bowl = mixing_bowl()
    plane = dressing(bowl, material)
    radius, height = BOWL_INNER[-1]
    profile = [(r, z-height) for r, z in BOWL_INNER]
    full = volume(profile, 0, height-LEVEL)
    first, last = spots[0][1], spots[-1][2]
    tips, route = {}, {}
    for j, (_, start, end, a, b) in enumerate(spots):
        route[start], route[end] = a, b
        for f in range(start, end+1):
            target = full*(1-(j+(f-start)/(end-start))/COUNT)
            lo, hi = 0, pi/2
            for _ in range(12):
                theta = (lo+hi)/2
                if volume(profile, theta, 0) > target:
                    lo = theta
                else:
                    hi = theta
            tips[f] = theta
    frames = sorted(route)

    def lip(f):
        k = max(1, min(len(frames)-1, bisect_right(frames, f)))
        before, after = frames[k-1:k+1]
        t = min(1., max(0., (f-before)/(after-before)))
        x, y = (a+(b-a)*t for a, b in zip(route[before], route[after]))
        return x+THROW, y, LIP

    for f in FRAMES:
        reach, leave = ease(f, 1, first), ease(f, last, 105)
        if f in tips:
            angle, head = tips[f], 0
        elif f < first:
            angle, head = tips[first]*reach, (height-LEVEL)*(1-reach)
        elif f > last:
            angle, head = pi/2*(1-leave), 12
        else:
            angle, head = angle-.033, head+.15
        x, y, z = lip(f)
        key(bowl, f, (x+radius*cos(angle)+height*sin(angle)+35*leave, y,
                      z+radius*sin(angle)-height*cos(angle)), (0, -angle, 0))
        set_level(plane, f, z-head)
    for (_, start, end, _, _), path in zip(spots, trails):
        def level(f, start=start, end=end, path=path):
            t = min(1., max(0., (f-FLIGHT-start)/(end-start)))
            return path[round(t*16)][2]

        flow('Balsamic drizzle', material, lip, -THROW, level, .43,
             {f: tips[f] for f in range(start, end+1)}, FLIGHT, highlight='#dfa347', ripples=False)


def dressed(*, moving=False):
    plates, garnish, supports = sprinkle()
    run = finish('Balsamic and oil', MIXED, .19)
    spots = list(_spots())
    paths = []
    for i, start, end, a, b in spots:
        line, path = _trail(run, start, end, a, b, supports[i], moving)
        if moving:
            paths.append(path)
        else:
            garnish[i].append((line, end+FLIGHT))
    if moving:
        _pour(run, spots, paths)
    return plates, garnish, supports


def dress(view):
    dressed(moving=True)
    cam = camera((0, 0, 3.8), 72)
    for f in FRAMES:
        cross = ease(f, 30, 70)
        detail = ease(f, 96, 105)
        target = ((-14+20*cross)*(1-detail), 0, 6.3-4.3*detail)
        width = 59+14*cross-6*detail
        if view == 'high':
            width += 7*(1-cross)
        frame_camera(cam, f, target, width, 50 if view == 'high' else 38, 1)
