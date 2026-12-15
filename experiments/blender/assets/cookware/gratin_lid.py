"""Domed stoneware cover bearing on the flat 22 × 17 cm lip of the gratin dish."""

from assets.cookware.glass_lid import _hardware
from assets.cookware.vessel import vessel
from core.materials import finish
from core.primitives import group


def gratin_lid(dish):
    lid = group('Gratin lid', parent=dish)
    lid['body'] = lid.name
    cover = vessel('Stoneware dome', [
        (11.24, 8.74, 2.64, 0), (11.41, 8.91, 2.81, .14), (11.41, 8.91, 2.81, .36),
        (11.29, 8.79, 2.69, .52), (11.07, 8.57, 2.47, .6), (10.53, 8.03, 2.39, .62),
        (10.08, 7.58, 2.38, .94), (8.8, 6.3, 2.31, 1.48), (6.6, 4.1, 2.06, 1.94),
        (4.39, 2.76, 1.96, 2.16), (2.24, 2.09, 1.73, 2.23),
    ], finish('Lagoon lid glaze', '#438684', .22), lid)
    cover.data.materials.append(finish('Celadon piping', '#ade1c9', .28))
    for face in cover.data.polygons:
        if .14 < face.center.z < .36 or .52 < face.center.z < .6:
            face.material_index = 1
    return _hardware(lid, -6.94, 2.25)
