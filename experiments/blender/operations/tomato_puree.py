"""Blend canned whole fruit and its packing juice in the litre bowl."""

from math import cos, sin, tau

from assets.cookware.batter_bowl import FILL, batter_bowl
from assets.ingredients.canned_plum import peeled_plum
from assets.ingredients.plum_tomato import JUICE
from assets.utensils.immersion_blender import immersion_blender
from core.camera import camera
from core.materials import tint
from core.motion import ease, hidden_at, key
from core.primitives import group
from core.timing import FRAMES
from effects.boil import vortex
from effects.liquids import horizontal_cut, set_level

PUREE = '#ed4a25'
LEVEL = 5.53


def blend(view):
    bowl = batter_bowl()
    color = tint(JUICE, [(18, JUICE), (80, PUREE)])
    level = horizontal_cut('Tomato purée', FILL, color, bowl)
    surface = group('Juice surface', parent=bowl)
    blender = immersion_blender()

    def centre(f):
        angle = tau*ease(f, 24, 94)
        return 2.3*cos(angle), 2.3*sin(angle)

    vortex(surface, 22, 94, centre)
    for f in FRAMES:
        z = LEVEL-.84*(1-ease(f, 21, 79))
        key(surface, f, (0, 0, z))
        set_level(level, f, z)
        plunge = ease(f, 4, 33)-ease(f, 85, 104)
        key(blender, f, (*centre(f), 8.53-6.75*plunge), (0, .45-.23*plunge, 0))
    # Each plum softens under the bell, then breaks up below the juice surface.
    for i, hit in enumerate((21, 48, 65)):
        angle = i*tau/3
        fruit = peeled_plum(bowl, (0, 0, 0), angle)
        fruit['inside'] = bowl['wall']
        fruit.shape_key_add(name='Intact')
        pulp = fruit.shape_key_add(name='Crushed')
        for pt in pulp.data:
            x, y, z = pt.co
            pt.co = x*.58, y*.6, z*.36
        for f in range(1, hit+17):
            draw = ease(f, hit-6, hit+14)
            r = 4.12-2.04*draw
            a = angle+.17*ease(f, 22, 67)+.49*draw
            key(fruit, f, (r*cos(a), r*sin(a), 4.15-1.92*draw), (0, 0, a))
            pulp.value = draw
            pulp.keyframe_insert('value', frame=f)
        hidden_at(fruit, hit+15, False)
        hidden_at(fruit, hit+16, True)
    camera((2.26, 0, 8.86), 39, 57 if view == 'main' else 69)
