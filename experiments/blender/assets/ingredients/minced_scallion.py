"""Thin crosscuts of trimmed scallion shanks and hollow green tops."""

from core.materials import mat
from core.primitives import lathe

PITCH = .34
COLORS = ('#faf6ce', '#b3de64', '#68ad36', '#298140')


def ring(lane, parent=None):
    radius = (.63, .56, .48, .43)[lane]
    hollow = (0, .15, .31, .29)[lane]
    half = .5*PITCH-.003
    profile = [(hollow, -half), (radius-.013, -half), (radius, -.14),
               (radius, .14), (radius-.013, half), (hollow, half)]
    if hollow:
        profile.append(profile[0])
    piece = lathe('Scallion ring', profile, COLORS[lane], parent=parent, n=24)
    piece.data.materials.append(mat('#cef186' if lane else '#fffde4'))
    for face in piece.data.polygons:
        if abs(face.normal.z) > .91:
            face.material_index = 1
    return piece, radius
