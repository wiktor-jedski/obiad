"""Draw a gathered tea towel from the back and let the loose hem settle last."""

import numpy as np

from assets.utensils.tea_towel import U, V, tea_towel
from core.motion import ease
from operations.pastry import shape_poses


def _drape(rest, start, end, clearance, x_offset=0):
    x, y, z = rest
    wave = .27*np.sin(10*U+V) + .17*np.cos(18*U-2*V)
    back = y[:, -1:]

    def pose(frame):
        reach = ease(frame, start, end-6)
        tuck = ease(frame, start+(end-start)*.46, end)
        billow = 1-tuck
        # Open the accordion pleats while drawing out the leading selvedge;
        # the edges remain suspended until the entire cloth clears the food.
        edge = (1-V)/2
        depth = back + (y-back)*(.117+.883*reach)
        depth += (1-reach)*wave
        ripple = 1.03*np.sin(14.5*V+.42*U)*(1-reach)**2
        high = clearance + ripple + wave + (1.35+edge)*np.sin(np.pi*reach)
        return np.dstack((x+x_offset, depth, z*tuck + high*billow))

    cloth = tea_towel(pose(start))
    shape_poses(cloth, range(start, end+1), pose, 'Unfurl')
    return cloth


def cover_board(centres, start, end):
    x = 14.6*U+.14*np.sin(7*V+1.23*U)
    y = 9.7*V+.2*np.sin(7*U-1.6*V)
    bumps = np.maximum.reduce([2.06*np.exp(-.046*(x-u)**2-.106*(y-v-.65)**2)
                               for u, v in centres])
    # Slack bridges adjacent dumplings rather than hugging each crescent.
    wrinkles = .056*np.cos(24*U+6*V)+.06*np.sin(16*V+7*U)
    z = np.maximum(.11, bumps+.07+wrinkles)
    return _drape((x, y, z), start, end, 3.68)


def cover_bowl(x_offset, start, end):
    x, y = 15.58*U, 15.25*V
    r = np.hypot(x, y)
    phase = 13*np.arctan2(y, x)+.22*r
    # Let corners hang down, limiting the horizontal reach beyond the rolled rim.
    excess = np.maximum(0, r-13.25)
    fold = .19*np.sin(phase)+.092*np.sin(2*phase+.3)
    factor = 1-excess*(.61+fold)/np.maximum(1, r)
    z = 7.09 - np.minimum(6.4, .76*excess) - .38*np.maximum(0, 1-(r/12.5)**2)
    z += .064*np.sin(11*U+3*V)+.042*np.cos(17*V+U)
    return _drape((x*factor, y*factor, z), start, end, 9.54, x_offset)
