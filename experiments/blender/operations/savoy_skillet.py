"""Brown a pan of mince in measured butter, then season across its uneven surface."""

import bpy

from assets.appliances.hob import Heat
from assets.cookware.skillet import FLOOR, skillet
from assets.ingredients.butter import GOLD
from core.camera import camera
from core.materials import finish
from core.motion import key
from core.primitives import cyl
from effects.frying import pan_steam
from effects.liquids import liquid
from operations.brown_mince import bed, fry
from operations.melt import melt_butter
from operations.mince_filling import _enter_turner
from operations.preheat import skillet_hob
from operations.seasoning import shake

BATCH = {'count': 144, 'radius': 10.4}


def _station(view):
    pan = skillet()
    skillet_hob(pan, Heat.MEDIUM)
    camera((.5, 5, 4.4), 65 if view == 'main' else 71, 41 if view == 'main' else 53, 26)
    return pan


def brown(view):
    pan = _station(view)
    melt_butter(pan, FLOOR, 11.6, end=28, tbsp=20/14.2)
    fry(pan, **BATCH, start=18, end=97)
    _enter_turner(pan, 60)
    pan_steam(pan, warming=True)


def browned(pan):
    liquid(cyl('Melted butter', (0, 0, FLOOR+.025), 11.6, .05,
               finish('Golden butter', GOLD, .22), .02, pan, n=96))
    return bed(pan, **BATCH)


def season(view):
    pan = _station(view)
    browned(pan)
    graph = bpy.context.evaluated_depsgraph_get()
    scene = bpy.context.scene

    def landing(x, y):
        _, point, *_ = scene.ray_cast(graph, (x, y, 2.4), (0, 0, -1))
        return point.z+.21

    occupied = []
    for pepper in (False, True):
        shake(pan, occupied, pepper=pepper, surface=landing)
        jar = bpy.data.objects['Pepper shaker' if pepper else 'Salt shaker']
        key(jar, 37 if pepper else 66, (52, jar.location.y, jar.location.z))
    pan_steam(pan, warming=False)
