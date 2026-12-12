"""Whisk flour into sour cream until the folds settle."""

from math import atan2, cos, exp, hypot, pi, sin, tau
from random import Random

from assets.cookware.mixing_bowl import CREAM_LEVEL, mixing_bowl, sour_cream
from assets.ingredients.flour import flour_clumps, flour_mound
from assets.utensils.whisk import whisk
from core.camera import camera
from core.motion import ease, hidden_at, key, scale_at
from core.timing import FRAMES, LAST


def stir_phase(f):
    # Short acceleration and deceleration; keep the middle strokes brisk and even.
    t = max(0, min(1, (f-14)/80))
    return .28 + 3.13*tau*(t-.023*sin(tau*t))


def fold_strength(f):
    return ease(f, 13, 31)*(1-ease(f, 82, 102))


def churn(cream):
    # The cream peaks slump on the first pass. Two quadrature pairs displace the
    # actual free surface into rolling spiral folds, then relax back to level.
    cream.shape_key_add(name='Smooth')
    for harmonic in range(5):
        shape = cream.shape_key_add(name='Dollop' if not harmonic else 'Fold')
        shape.slider_min = -1
        for point in shape.data:
            x, y, z = point.co
            if abs(z-CREAM_LEVEL) > .001:
                continue
            r = hypot(x, y)
            a = atan2(y, x)
            if not harmonic:
                d = hypot(x+1.86, y-.25)
                roll = atan2(y-.25, x+1.86)
                dz = (1.22*exp(-.51*d*d) + .38*exp(-1.9*((x+2.55)**2 + (y-.75)**2))
                      + .18*d*exp(-.44*d*d)*sin(6*d+roll))
            else:
                h = 2 if harmonic <= 2 else 4
                phase = h*(a + .41*r) + (harmonic % 2)*pi/2
                dz = (.39 if h == 2 else .13)*sin(pi*r/4.76)*cos(phase)
            point.co.z += dz
        for f in FRAMES:
            if not harmonic:
                shape.value = 1-ease(f, 18, 46)
            else:
                phase = (1.18 if harmonic <= 2 else 2.36)*stir_phase(f)
                shape.value = fold_strength(f)*cos(phase + (harmonic % 2)*pi/2)
            shape.keyframe_insert(data_path='value', frame=f)


def dissolved(obj, frame):
    hidden_at(obj, frame-1, False)
    hidden_at(obj, frame, True)


def fold_flour(bowl):
    rng = Random(2811)
    mound = flour_mound(bowl, rng)
    for f in range(1, 54):
        t = ease(f, 18, 53)
        key(mound, f, (1.76-.86*t, -.43+1.43*t, CREAM_LEVEL-1.11*t), (0, 0, t))
        scale_at(mound, f, (1-.3*t, 1-.64*t, 1-.76*t))
    dissolved(mound, 53)
    for crumb, x, y, size in flour_clumps(bowl, mound.active_material, rng):
        radius = min(3.96, hypot(x, y))
        angle = atan2(y, x)
        start = rng.randint(18, 32)
        end = rng.randint(53, 83)
        for f in range(13, end+1):
            t = ease(f, start, end)
            theta = angle + (stir_phase(max(start, f))-stir_phase(start))*(.71-.049*radius)
            dist = radius*(1-.28*t) + .52*t
            # Follow the same two folds as the insert, even before a clump is entrained.
            phase = 2*(theta+.41*dist)-1.18*stir_phase(f)
            wave = fold_strength(f)*sin(pi*dist/4.76)*(.39*cos(phase)+.13*cos(2*phase))
            z = CREAM_LEVEL+wave-size*t-.53*t**6
            key(crumb, f, (dist*cos(theta), dist*sin(theta), z), (0, 0, theta))
            scale_at(crumb, f, (crumb.scale.x, 1+2.6*sin(pi*t), crumb.scale.z))
        dissolved(crumb, end)


def whisk_cream(view):
    bowl = mixing_bowl()
    cream = sour_cream(bowl)
    churn(cream)
    fold_flour(bowl)
    tool = whisk()
    for f in FRAMES:
        a = stir_phase(f)
        dip = ease(f, 4, 20)
        lift = ease(f, 89, LAST)
        x = -1.33 + dip*(1.56*cos(a)+.72)
        y = .63*(1-dip) + 1.56*sin(a)*dip
        z = 5.09-3.13*dip + .14*sin(2*a)*dip + 2.63*lift
        tilt = .78-.11*cos(a)+.21*(1-dip+lift)
        key(tool, f, (x, y, z), (.19+.068*sin(a), tilt, .027*sin(a)))
    camera((1.87, 0, 4.7), 19.25, 44 if view == 'main' else 56)
