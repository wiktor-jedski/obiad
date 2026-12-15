"""Press the bases of overlapping pieces into the tin, then turn the hems under."""

from assets.ingredients.phyllo import RAW, SHEETS, pastry_pose, pastry_sheet
from core.camera import camera
from core.motion import ease, key
from operations.grease_tin import buttered_tin
from operations.pastry import shape_poses


def shell(colors=RAW, *, line=False):
    pan = buttered_tin()
    for i in range(SHEETS):
        start = 1+14*i

        def pose(f, i=i, start=start):
            press = ease(f, start+3, start+17)
            tuck = ease(f, start+14, start+29)
            return pastry_pose(i, press, tuck, 7.25*(1-press))

        points = pose(start) if line else pastry_pose(i, 1, 1, 0)
        sheet = pastry_sheet(pan, points, colors[i%len(colors)])
        if line:
            if i:
                key(sheet, start-10, (41, 0, 7))
                key(sheet, start+3, (0, 0, 0))
            shape_poses(sheet, range(start, start+30), pose, 'Drape and tuck')
    return pan


def line_pan(view):
    shell(line=True)
    camera((0, 0, 3.8), 47, 42 if view == 'main' else 57, 6)
