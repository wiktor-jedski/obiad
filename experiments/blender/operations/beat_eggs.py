"""Break the yolks in turn and whisk to a uniform golden liquid."""

from math import cos, sin, tau

from assets.cookware.dipping_dish import dipping_dish
from assets.ingredients.custard import DEPTH, LEVEL, custard, raw_egg, streak
from assets.utensils.whisk import whisk
from core.camera import camera
from core.materials import tint
from core.motion import ease, key, scale_at
from core.timing import FRAMES
from operations.whisk import dissolved, fold_strength, stir_phase

BEATEN = '#ffbd27'


def beat_pair(view, *, eggs=2):
    """Whisk two or three eggs in the shallow dipping dish."""
    if eggs not in (2, 3):
        raise ValueError('The dipping dish fits two or three eggs')
    level = LEVEL + (.24 if eggs == 3 else 0)
    dish = dipping_dish()
    albumen = custard(dish, '#fff3ca')
    albumen.name = 'Beaten eggs'
    albumen.scale.z = 1+(level-LEVEL)/DEPTH
    albumen.active_material = tint(BEATEN, [(17, '#fff3ca'), (45, '#ffdc6b'), (81, BEATEN)])
    tool = whisk()
    for f in FRAMES:
        a = stir_phase(f)
        raise_tool = 1-ease(f, 2, 16)+ease(f, 88, 104)
        r = 2.49+.93*fold_strength(f)
        key(tool, f, (-.38+r*cos(a), .86*r*sin(a), 1.02+3.46*raise_tool+.09*sin(3*a)),
            (.14+.12*sin(a), .61-.15*cos(a)+.21*raise_tool, .065*sin(a)))
    for j in range(eggs):
        start = 14+round(24*j/eggs)
        sign = -1 if j == 1 and eggs == 2 else 1
        offset = tau*j/eggs if eggs == 3 else 0
        white, yolk = raw_egg(dish)
        if eggs == 3:
            white.location = (2.31*cos(offset+.28), 2.31*sin(offset+.28), level-.15)
            white.rotation_euler.z += offset
        else:
            white.location.x *= sign
            white.location.y *= sign
        for f in range(start, start+22):
            t = ease(f, start, start+21)
            scale_at(white, f, (1+.16*t, .99-.23*t, 1-t))
            a = .28+offset+2.17*t
            key(yolk, f, (sign*2.52*cos(a), sign*2.31*sin(a), level+.08-.4*t), (0, 0, a))
            scale_at(yolk, f, (1-.76*t, 1+.69*t, 1-t))
        dissolved(white, start+21)
        dissolved(yolk, start+21)
        for i in range(4 if eggs == 2 else 3):
            shade = '#ff9708' if i%2 == 0 else '#fff4bd'
            band = streak(dish, (eggs*i+j)%8, tint(shade, [(start+18, shade), (79, BEATEN)]))
            for f in range(start, 85):
                phase = (stir_phase(f)-stir_phase(start))*(.84-.087*i)
                grow = ease(f, start+i, start+19+i)
                key(band, f, (sign*2.35*cos(offset+.28)*(1-grow) if eggs == 3 else sign*2.35*(1-grow),
                              sign*2.35*sin(offset+.28)*(1-grow) if eggs == 3 else sign*.68*(1-grow),
                              level+.02+.004*i+.001*sign),
                    (0, 0, phase+stir_phase(start)-.37*i))
                scale_at(band, f, (grow, grow, 1))
            dissolved(band, 84)
    camera((1.56, 0, 2.43), 26.1 if view == 'main' else 27.1, 49 if view == 'main' else 64)
