"""Transfer spoonfuls, pour a small measure and loosen thick pastes on contact."""

from math import atan, cos, pi, sin

from assets.cookware.mixing_bowl import BOWL_INNER, mixing_bowl
from assets.ingredients.pastes import spoonful
from assets.utensils.tablespoon import ASPECT, INTERIOR, tablespoon
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import box, cyl, group
from effects.liquids import horizontal_cut, liquid, set_level
from operations.pour import flow, tip, tip_angles


def _sprinkle(parent, color, x, y, z, release, hit_z, mix):
    """Dry masala breaks up at the spoon lip, rather than landing as a wet dollop."""
    for row in range(6):
        begin = release-3+row
        for col in range(4):
            grain = box('Ground spice', (0, 0, 0), (.28, .25, .23),
                        color if (row+col)%3 else '#b37231', .064, parent)
            grain['body'], grain['role'] = grain.name, 'particle'
            hidden_at(grain, begin-1, True)
            hidden_at(grain, begin, False)
            angle = .76*row+.42*col
            for dt in range(10):
                t = dt/9
                dx = (col-1.5)*(.61-.17*t)+.06*cos(angle)
                dy = 1.03-t*(2.15-.38*row)+.025*sin(angle*3)
                key(grain, begin+dt, (x+dx, y+dy, z+(hit_z-z)*(.31*t+.69*t*t)), (0, 0, angle))
            scale_at(grain, mix-14, (1,)*3)
            scale_at(grain, mix, (0,)*3)


def add_spoonful(parent, label, color, x, y, release, hit_z, mix, *, powder=False):
    """Turn an oval spoon toward the cook; the mound falls clear before it spreads."""
    spoon = tablespoon()
    mound = spoonful(label, color, powder=powder)
    mound.parent = parent
    start = max(1, release-18)
    for f in range(start, release+17):
        reach, leave = ease(f, start, release-6), ease(f, release+2, release+16)
        tilt = 2.43*(ease(f, release-7, release+1)-ease(f, release+4, release+14))
        offset = 52*leave+(9 if start == 1 else 52)*(1-reach)
        pos = x+offset, y+1.94, 10.77+.73*leave
        key(spoon, f, pos, (tilt, 0, 0))
        if f <= release:
            key(mound, f, pos, (tilt, 0, 0))
    if powder:
        scale_at(mound, release-3, (1,)*3)
        scale_at(mound, release+2, (0,)*3)
        _sprinkle(parent, color, x, y, 9.77, release, hit_z, mix)
        return mound
    for dt in range(1, 10):
        t = dt/9
        z = 10.77+(hit_z+.58-10.77)*(.3*t+.7*t*t)
        key(mound, release+dt, (x, y+1.94*(1-t), z), (2.33+.81*t, 0, 0))
    # Squash the paste on landing, then stretch it in the stir direction as it dissolves.
    for f in range(release+9, mix+1):
        hit = ease(f, release+9, release+13)
        blend = ease(f, max(release+13, mix-18), mix)
        key(mound, f, (x, y, hit_z+.58-.43*hit-.2*blend), (pi, 0, blend*.9))
        scale_at(mound, f, (1+.16*hit+1.31*blend, 1+.17*hit-.69*blend, (1-.57*hit)*(1-blend)))
    hidden_at(mound, mix-1, False)
    hidden_at(mound, mix, True)
    return mound


def small_pour(label, color, lip, level, start, end, *, height=2.06, width=.86, offset=-43):
    """Pour from the shared prep bowl, keeping its visible free surface level."""
    bowl = mixing_bowl()
    r, z = BOWL_INNER[-1]
    plane = horizontal_cut(label, [(0, BOWL_INNER[0][1]), *BOWL_INNER, (0, z)], color, bowl)
    angles = tip(bowl, plane, BOWL_INNER, lip, atan((z-height)/r), start, end,
                 approach=max(1, start-16), retreat=(end+1, end+16), offset=offset)
    flow(label+' stream', color, lip, 2.42, level, width, angles, 5)
    return bowl


def sauce_pool(parent, color, level, radius, start, end):
    """A low, gently rounded pool spreading under the stirrer, never through the rim."""
    depth = level-.56
    pool = liquid(cyl('Blended paste', (0, 0, .56+depth/2), radius, depth, color, .11, parent, n=96))
    for f in range(start, end+1):
        amount = ease(f, start, end)
        scale_at(pool, f, (amount**.5, amount**.5, amount))
        key(pool, f, (0, 0, .56+depth*amount/2))
    return pool


def pour_tablespoon(label, color, lip, level, start, end):
    """Empty a level oval tablespoon over its near edge into the sauce."""
    spoon = tablespoon()
    inside = [(max(.01, radius-.01), min(0, height+.01)) for radius, height in INTERIOR]
    plane = horizontal_cut(label, [(0, inside[0][1]), *inside, (0, 0)], color, spoon)
    next(o for o in spoon.children if o.type == 'MESH' and o.modifiers.get(plane.name)).scale.x = ASPECT
    r = inside[-1][0]
    contact = .046
    angles = tip_angles(inside, start, end, contact)
    x, y, z = lip
    for f in range(start-14, end+16):
        reach, leave = ease(f, start-14, start), ease(f, end+1, end+15)
        tilt = angles.get(f, contact*reach if f < start else pi/2*(1-leave))
        key(spoon, f, (x+45*(1-reach+leave), y+r*cos(tilt), z+r*sin(tilt)), (tilt, 0, 0))
        head = r*sin(contact-tilt)/cos(contact) if f < start else 0
        set_level(plane, f, z-head if f < end else -2)
    # Flow uses local X as the pour axis, while the spoon rolls toward the camera.
    direction = group(label+' path')
    direction.rotation_euler.z = -pi/2
    flow(label+' stream', color, (-y, x, z), 2.35, level, .55, angles, 5, parent=direction)
