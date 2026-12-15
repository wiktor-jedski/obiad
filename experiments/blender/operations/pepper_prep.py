"""Split peppers with a drawing stroke, roll open and lift out the seeded ribs."""

from math import cos, pi, sin

from assets.cookware.board import board
from assets.ingredients.pepper_halves import HEIGHT, half, pith
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.primitives import group
from operations.cut import draw


def halve(view, *, count=1):
    board()
    tool = knife()
    hits = [(18+21*i, (i-(count-1)/2)*8.12, 16) for i in range(count)]
    draw(tool, hits, 8.22)
    for i, (hit, lane, period) in enumerate(hits):
        # Clear the still-whole peppers before advancing to the next lane.
        key(tool, hit+6, (-2.6, lane, 8.1))
        if i:
            key(tool, hit-6, (-5.8, lane, 8.1))
        for side in (-1, 1):
            pivot = group('Pepper shoulder')
            shell = half('Bell pepper half', (0, 0, -HEIGHT))
            shell.parent = pivot
            shell.rotation_euler.z = -pi/2
            core = pith(shell)
            # The round side yields under the load, then springs back as the
            # halves roll free. Keep the low points continuously supported.
            shell.shape_key_add(name='Open')
            flex = shell.shape_key_add(name='Rest on flank')
            for point in flex.data:
                point.co.x *= .934
            for f, amount in ((hit+5, 1), (hit+12, 0)):
                flex.value = amount
                flex.keyframe_insert('value', frame=f)
            # Split the lanes along X first so that the shells open side by side.
            points = [(p.co.x, p.co.z-HEIGHT) for p in shell.data.vertices]
            for tick in range(39):
                f = hit+tick/2
                slide = ease(f, hit+2, hit+12)
                roll = ease(f, hit+12, hit+19)
                angle = side*pi/2*(1-roll)
                width = .934+.066*ease(f, hit+5, hit+12)
                z = -min(-x*width*sin(angle)+h*cos(angle) for x, h in points)
                key(pivot, f, (-3.76+side*5.42*slide, lane+side*.18*(slide-roll), z),
                    (angle, 0, 0))
            start = (78+2*i if count > 1 else 46)+(3 if side < 0 else 0)
            x = 9.12 if side < 0 else 14.56
            span = 17 if count > 1 else 33
            for f in range(start, start+span+1):
                lift = ease(f, start, start+.31*span)
                carry = ease(f, start+.24*span, start+.78*span)
                land = ease(f, start+.76*span, start+span)
                key(core, f, (0, (x+3.76-side*5.42)*carry, HEIGHT+5*lift-(HEIGHT+5-1.935)*land),
                    (0, 0, carry*pi/2))
    key(tool, hits[-1][0]+11, (1, hits[-1][1], 8.2))
    key(tool, hits[-1][0]+21, (36, hits[-1][1], 8.2))
    key(tool, 105, tool.location)
    camera((.5, 0, 3.4), 49, 40 if view == 'main' else 59, 5)
