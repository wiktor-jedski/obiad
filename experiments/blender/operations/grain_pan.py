"""One pan of rice or whole lentils, from toasting through absorption."""

from math import cos
from random import Random

from assets.appliances.hob import Heat, hob
from assets.cookware.pot import POT_FLOOR, pot
from assets.ingredients import lentils
from assets.ingredients.rice import WHITE, rice_surface
from core.camera import camera
from core.materials import finish, tint
from core.motion import ease, hidden_at, key, scale_at
from core.primitives import ball, cyl, group
from core.timing import FRAMES
from effects.frying import pan_steam, sizzle
from effects.grain_motion import stir_grains
from operations.butter_onion import onion
from operations.oil import oil
from operations.seasoning import shake
from operations.slide import pour_grains
from operations.spoon_work import stirring_spoon

RAW = (WHITE, '#fffaf0', '#eddaa9', '#f7e8c1')
TOAST = ('#f4cc83', '#ffedb9', '#dfae53', '#f4d595')
CREAMY = ('#ffefbb', '#ffffe6', '#efd099', '#ffdeb0')
DRY = 2.52
THIN = .97


def grain_pot(x=0, heat=Heat.MEDIUM, *, pulses=False):
    pan = pot(x)
    if pulses:
        # Distinguish the two otherwise identical enamel pans by their glaze.
        glaze = finish('Juniper enamel', '#38837d', .28)
        for part in pan.children:
            if part.name.startswith(('Pot wall', 'Ear handle')):
                part.data.materials[0] = glaze
    if heat:
        hob(pan, heat)
    return pan


def _paint(color, initial, *, glassy=False):
    surface = tint(color, [(12, initial), (95, color)]) if initial else finish('Glazed grain', color, .28)
    sockets = surface.node_tree.nodes['Principled BSDF'].inputs
    if initial:
        for f, gloss in ((12, .57), (95, .19)):
            sockets['Roughness'].default_value = gloss
            sockets['Roughness'].keyframe_insert(data_path='default_value', frame=f)
    if glassy:
        for f, alpha in ((12, 1 if initial else .73), (95, .73)):
            sockets['Alpha'].default_value = alpha
            sockets['Alpha'].keyframe_insert(data_path='default_value', frame=f)
    return surface


def bed(pan, level, palette, *, pulses=False, initial=None, radius=8.54, glassy=False, adding=False):
    """The packed layer and its loose top course rise together, not the individual grains."""
    top = group('Grain bed', parent=pan)
    top['role'] = 'soft'
    colors = [_paint(color, initial[i] if initial else None, glassy=glassy)
              for i, color in enumerate(palette)]
    core = cyl('Packed grain', (0, 0, 0), radius, 1, palette[2], .085, pan, n=96)
    core['role'] = 'soft'
    if initial:
        core.data.materials[0] = tint(palette[2], [(17, initial[2]), (94, palette[2])])

    def height(r):
        return .035+.061*cos(2.44*r)

    if pulses:
        grains = lentils.lentils(top, radius-.32, 492, height, colors)
    else:
        grains = rice_surface(top, radius-.34, 1008, height)
        for i, color in enumerate(colors):
            grains.data.materials[i] = color
    for f in FRAMES if callable(level) else (1,):
        z = level(f) if callable(level) else level
        depth = z-POT_FLOOR
        key(top, f, (0, 0, z))
        key(core, f, (0, 0, POT_FLOOR+depth/2))
        spread = ease(f, 21, 44)**.5 if adding else 1
        if adding:
            scale_at(top, f, (spread, spread, 1))
        scale_at(core, f, (spread, spread, depth))
    return grains, core


def add_rice(view):
    pan = grain_pot(-5.3)
    onion(pan)
    pan_steam(pan, warming=False)

    def level(f):
        return 1.07+(DRY-1.07)*ease(f, 21, 44)

    grains, _ = bed(pan, level, RAW, adding=True)
    rng = Random(53)
    kernels = []
    for i in range(77):
        row, col = divmod(i, 11)
        # A leading course lands on the onions, then disappears beneath
        # the rest of the packed bed as the scoop continues to empty.
        x = (col-5)*.92+rng.uniform(-.11, .11)
        y = (row-3)*1.21+rng.uniform(-.16, .16)
        grain = ball('Dry rice', (x, y, 1.16), (.309, .14, .106), WHITE, pan)
        grain['body'], grain['inside'] = grain.name, pan['wall']
        hidden_at(grain, 44, False)
        hidden_at(grain, 45, True)
        kernels.append(grain)
    pour_grains(pan, kernels)
    scoop = next(part for part in pan.children if part.name == 'Grain scoop')
    key(scoop, 54, (40, -11, 13.48))
    spoon = stirring_spoon(62, 96, height=2.86, path=(3.62, 3.26))
    mount = group('Level rice', parent=pan)
    spoon.parent = mount
    key(mount, 39, (41, 0, 0))
    key(mount, 49, (0, 0, 0))
    stir_grains(grains, 62, 96)
    camera((.93, 0, 6.95), 47, 52 if view == 'main' else 68)


def toast(view, *, pulses=False, risotto=False):
    pan = grain_pot(pulses=pulses)
    if risotto:
        onion(pan)
    else:
        oil(pan)
    palette, initial = (lentils.TOASTED, lentils.DRY) if pulses else (TOAST, RAW)
    height = DRY if risotto else THIN
    grains, _ = bed(pan, height, palette, initial=initial, pulses=pulses, glassy=risotto,
                    radius=8.54 if risotto else 7.61)
    stir_grains(grains, 10, 98, turns=2, vertices=40 if pulses else 24)
    stirring_spoon(10, 98, height=2.84, path=(4.31, 3.6), turns=2)
    sizzle(pan, 2, 108, height+.07)
    pan_steam(pan, warming=True)
    camera((0, 0, 3.78), 39, 54 if view == 'main' else 69)


def spice(pan, level, *, pepper=True, duration=23):
    occupied = []
    for black in ((False, True) if pepper else (False,)):
        shake(pan, occupied, pepper=black, level=level, duration=duration,
              surface=lambda x, y: level+.16)


def season_risotto(view, *, level=DRY):
    dry = level == DRY
    pan = grain_pot(-4.3, Heat.MEDIUM if dry else None)
    if dry:
        onion(pan)
    bed(pan, level, TOAST if dry else CREAMY, glassy=dry)
    pan_steam(pan, warming=False)
    spice(pan, level)
    camera((.22, 0, 6.24), 44, 51 if view == 'main' else 67)
