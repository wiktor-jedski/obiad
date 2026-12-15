"""Short seasoning passes with separate retreat lanes for a following spoon."""

from core.motion import key
from core.primitives import group
from operations.seasoning import shake


def pinch_pair(pan, level, *, surface=None):
    occupied = []
    for first, pepper in ((15, False), (42, True)):
        mount = group('Shaker pass', parent=pan)
        mount['wall'] = pan['wall']
        shake(mount, occupied, pepper=pepper, level=level, first=first, duration=11, surface=surface)
        jar = next(obj for obj in mount.children if obj.type == 'EMPTY')
        for f in (first-23, first+38):
            key(jar, f, (64, -11 if pepper else 11, 13.32))
