"""Rub a cut face down the coarse panel, lifting clear on each return."""

from math import atan, pi, sin

from assets.utensils.box_grater import LIP, SLOPE
from core.motion import ease, key


def stroke(food, root, start, end, cycles=4, *, bottom=5, top=13):
    """Food extends along local -Y from the cut face. Return (frame, consumed) pairs."""
    food.parent = root
    progress = []
    for frame in range(start, end+1):
        phase = (2*cycles-1)*(frame-start)/(end-start)
        i = int(phase/2)
        down = ease(phase, 2*i, 2*i+1)
        up = ease(phase, 2*i+1, 2*i+2)
        z = top+(bottom-top)*(down-up)
        y = -4+SLOPE*z-LIP-.64*sin(pi*up)
        key(food, frame, (0, y, z), (-atan(SLOPE), 0, 0))
        progress.append((frame, (i+down)/cycles))
    return progress
