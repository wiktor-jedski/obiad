"""Paired tongs lower cross-cuts without stacking; level the shafts to turn them."""

from math import pi

from assets.ingredients.shank import BRAISED, DUSTED, HALF, LANES, SEARED, shank
from assets.utensils.grill_tongs import grill_tongs
from core.motion import ease, key
from core.timing import FRAMES
from operations.tong_carry import carry, turn


def carry_shanks(source, target, *, searing=False, service=False, check=False):
    """Source and target are (centre X, resting surface Z) of two vessels."""
    span = 29 if service or check else 50
    duration = 15 if service else 21 if searing else 32
    held = 17 if check else 42 if searing else duration
    height = 13 if searing else 16.8
    sx, sz = source
    tx, tz = target
    sz += HALF
    tz += HALF
    cuts = []
    for lane in range(2):
        handle, wrist, jaws = grill_tongs('for cross-cuts')
        for pair in range(2):
            index = pair*2+lane
            start = 5+pair*span
            x, y = LANES[index]
            color = BRAISED if service or check else DUSTED if searing else SEARED
            stages = None
            if searing:
                stages = [[(start+41, DUSTED), (start+49, SEARED)],
                          [(start+20, DUSTED), (start+29, SEARED)]]
            untie = (54+pair*5, 76+pair*5) if service else None
            cut = shank(index, (x+sx, y, sz), color, transitions=stages, untie=untie)
            cuts.append(cut)
            for f in FRAMES:
                t = f-start
                if check or (searing and t > duration):
                    z, flip, level = turn(t if check else t-26, 17 if check else 16, tz, height-tz)
                    px = x+tx
                else:
                    cx, z = carry(t, duration, (sx, sz), (tx, tz), height)
                    px = x+cx
                    flip = level = 0
                angle = pi*(flip-int(searing)-int(service))
                key(cut, f, (px, y, z), (0, angle, 0))
                if (f >= span+3) != bool(pair):
                    continue
                if t < 0:
                    z += (height-sz)*(1-ease(t, -3, -1))
                    opening = 1-ease(t, -1, 0)
                else:
                    release = ease(t, held, held+1)
                    z += (height-tz)*ease(t, held+1, held+3)
                    if not pair:
                        back = ease(t, held+3, span-3)
                        px -= back*(tx-sx)
                        y_now = y-2*y*back
                    else:
                        y_now = y+65*ease(t, held+3, held+(8 if searing else 12))
                    opening = release
                key(wrist, f, rot=(0, -angle-pair*pi*(searing or check), 0))
                key(handle, f, (px, y if t < 0 else y_now, z), (-1.28*(1-level), 0, pi))
                for jaw, side in zip(jaws, (-1, 1)):
                    key(jaw, f, rot=(0, 0, -side*.013*opening))
    return cuts
