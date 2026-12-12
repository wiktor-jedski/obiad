"""Soften a stack of quartered bread, then draw it under the stick blender."""

from math import atan, cos, sin, tau

from assets.cookware.batter_bowl import FILL, FLOOR, INTERIOR, RADIUS, RIM, batter_bowl
from assets.ingredients.bread import THICKNESS, crumb, slice_bread
from assets.utensils.immersion_blender import immersion_blender
from core.camera import camera
from core.materials import tint, translucent
from core.motion import ease, hidden_at, key
from core.primitives import arc, group, tube
from core.timing import FRAMES
from effects.boil import vortex
from effects.liquids import horizontal_cut, liquid, set_level
from operations.cover import jug_pour
from operations.pour import flow, tip
from operations.pull_chicken import STOCK

SOAKED = 4.29
PUREE = '#edc388'
THICKNESS_WET = 1.33


def _soften(piece, wet, *, blending):
    piece.shape_key_add(name='Dry')
    relax = piece.shape_key_add(name='Saturated')
    for vert in relax.data:
        x, y, z = vert.co
        vert.co.z = z*THICKNESS_WET/THICKNESS*(1-.05*(1+sin(x*1.72+y)))
    relax.value = 1
    if not blending:
        for f, fraction in wet:
            relax.value = fraction
            relax.keyframe_insert('value', frame=f)


def _bread(bowl, *, blending=False):
    slices = group('Quarter loaf', parent=bowl)
    slices['inside'] = bowl['wall']
    for tier in range(3):
        for q in range(4):
            sx, sy = 1 if q%2 else -1, 1 if q >= 2 else -1
            x, y = 2.32*sx, 2.57*sy
            offset = 2.25*sx, 2.5*sy
            wet = [(1, 1)] if blending else [(33+tier*9, 0), (74+tier*9, 1)]
            top = crumb(tier, soak=[(f, .52*s) for f, s in wet], offset=offset)
            piece = slice_bread(slices, seed=tier, quarter=q, top=top)
            _soften(piece, wet, blending=blending)
            piece['body'] = piece.name
            if blending:
                # The bell crushes the already saturated crumb. The submerged
                # fragments disappear as they break up inside the blade guard.
                piece['role'] = 'soft'
                for f in (1, 14+q*7, 42+q*7, 56+q*7):
                    draw = ease(f, 14+q*7, 56+q*7)
                    key(piece, f, (x*(1.17-.67*draw), y*(1.17-.67*draw),
                                   FLOOR+.013+tier*THICKNESS_WET*(1-draw)))
                hidden_at(piece, 55+q*7, False)
                hidden_at(piece, 56+q*7, True)
            else:
                for f in FRAMES:
                    soften = ease(f, 33+tier*9, 74+tier*9)
                    height = sum(THICKNESS-(THICKNESS-THICKNESS_WET)*ease(f, 33+j*9, 74+j*9)
                                 for j in range(tier))
                    key(piece, f, (x*(1+.17*soften), y*(1+.17*soften), FLOOR+.013+height))
    return slices


def soak(view):
    bowl = batter_bowl()
    _bread(bowl)
    mask = horizontal_cut('Reserved stock', FILL, translucent('Clear stock', STOCK, .59), bowl)

    def level(f):
        return FLOOR+(SOAKED-FLOOR)*ease(f, 24, 81)

    for f in FRAMES:
        set_level(mask, f, level(f))
    jug_pour((3.54, .12, 18.24), level, start=19, end=76, contact=2.3, color=STOCK, offset=6.8)
    camera((6.2, 0, 9.79), 42, 59 if view == 'main' else 68)


def blend(view):
    bowl = batter_bowl()
    bread = _bread(bowl, blending=True)
    color = tint(STOCK, [(13, STOCK), (43, '#eab363'), (78, PUREE)])
    opacity = color.node_tree.nodes['Principled BSDF'].inputs['Alpha']
    for f, weight in ((14, .59), (38, .95), (62, 1)):
        opacity.default_value = weight
        opacity.keyframe_insert('default_value', frame=f)
    mask = horizontal_cut('Bread purée', FILL, color, bowl)
    set_level(mask, 1, SOAKED)
    surface = group('Stock surface', (0, 0, SOAKED), bowl)
    for i in range(3):
        liquid(tube('Blended highlights', arc(6.89, i*2, i*2+.43, .013), .062, '#fff0bd', surface))
    blender = immersion_blender()

    def centre(f):
        a = tau*ease(f, 23, 91)
        return 2.17*cos(a), 1.96*sin(a)

    vortex(surface, 22, 94, centre)
    for f in FRAMES:
        plunge = ease(f, 3, 32)-ease(f, 85, 104)
        key(blender, f, (*centre(f), 8.53-6.75*plunge), (0, .45-.23*plunge, 0))
        key(bread, f, rot=(0, 0, 4.19*ease(f, 21, 86)))
    camera((2.26, 0, 8.86), 39, 57 if view == 'main' else 69)


def pour_bread(level):
    """Keep the same vessel, low lip and surface as in the blending shot."""
    bowl = batter_bowl()
    mask = horizontal_cut('Bread purée', FILL, PUREE, bowl)
    lip = (-4.65, 0, 14.43)
    contact = atan((RIM-SOAKED)/RADIUS)
    angles = tip(bowl, mask, INTERIOR, lip, contact, 16, 51,
                 approach=1, retreat=(54, 72), offset=-2.7)
    flow('Bread sauce stream', PUREE, lip, 2.31, level, 1.39, angles, 5)
    return bowl
