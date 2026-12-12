"""Combine the seasonings, then sweep the vegetables through the hydrated chile."""

from math import atan2, cos, hypot, pi, sin, tau

from assets.cookware.salad_bowl import FLOOR, bowl
from assets.ingredients.chile import (
    CURRENTS,
    DRESSED,
    RAW,
    fish_sauce,
    paste,
    seasonings,
    vegetables,
)
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import group
from core.timing import FRAMES
from operations.spoon_work import stirring_spoon


def _mix(start, finish):
    shell = bowl()
    camera((.15, 0, 5.64), 38.8, 54, 7)
    contents = group('Seasoning mixture', (0, 0, FLOOR), shell)
    contents['inside'] = shell.name
    body = paste(contents)
    turns = CURRENTS[1][2]
    stirring_spoon(start, finish, height=FLOOR+2.28, path=(4.55, 4.55), turns=turns, retreat=(6.75, 6.95))
    # The paddle pushes up a curved ridge and leaves a trough in its wake.
    body.shape_key_add(name='Rest')
    wave = body.shape_key_add(name='Paddle ridge')
    for v in wave.data:
        x, y, z = v.co
        r = hypot(x, y)
        a = atan2(y, x)+.2+.22*(r-4.55)
        v.co.z += z*.58*sin(pi*r/9)**2*sin(3*a)*(.5+.5*cos(a))**4
    for f in FRAMES:
        key(body, f, rot=(0, 0, tau*turns*ease(f, start, finish)))
        wave.value = ease(f, start-2, start+7)*(1-ease(f, finish-4, finish+6))
        wave.keyframe_insert(data_path='value', frame=f)
    return contents, body


def stir_paste(view):
    start, finish = 18, 94
    ingredients, body = _mix(start, finish)
    fish_sauce(ingredients)
    for f in FRAMES:
        hydrate = ease(f, start, 81)
        # Hydrated flakes emerge through the amber pool, then spread to its edge.
        radius = .36+.64*ease(f, start+6, 63)
        scale_at(body, f, (radius, radius, .06+.94*hydrate))
    for index, mound in enumerate(seasonings(ingredients)):
        x, y, _ = mound.location
        angle, radius = atan2(y, x), hypot(x, y)
        begin = start+index*2
        end = begin+53
        for f in range(begin, end+1):
            t = ease(f, begin, end)
            # Flatten and pull the wet heap along the arc, below the rising paste.
            a = angle+tau*t*(1.15-.078*radius)
            r = radius*(1-.39*t)
            key(mound, f, (r*cos(a), r*sin(a), 0), (0, 0, a))
            scale_at(mound, f, (1-.52*t, 1+.43*sin(pi*t), 1-.93*t))
        hidden_at(mound, end-1, False)
        hidden_at(mound, end, True)


def dress_vegetables(view):
    start, finish = 48, 96
    contents, _ = _mix(start, finish)
    shades = {kind: tint(color, ((start, color), (88, DRESSED[kind]))) for kind, color in RAW.items()}
    for i, (cut, kind, band) in enumerate(vegetables(contents, shades)):
        x, y, z = cut.location
        yaw = cut.rotation_euler.z
        land = {'onion': 14, 'carrot': 19, 'radish': 23, 'scallion': 27}[kind]+i%6
        # Fall vertically in successive handfuls. Only the spoon moves them sideways.
        for f in range(1, land+1):
            fall = max(0, 1-(land-f)/15)
            key(cut, f, (x, y, z+.15+36*(1-fall*fall)))
        for f in range(start, finish+1):
            t = ease(f, start, finish)
            a = tau*CURRENTS[band][2]*t
            key(cut, f, (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a), z+.15*(1-t)), (0, 0, yaw+a))
