"""Glazed serving bowl with a measured inner profile."""

from math import cos, sin, tau

from core.materials import mat
from core.primitives import group, lathe, tube

FLOOR = .92
RIM = 6.65


def bowl():
    body = group('Serving bowl')
    cavity = [(10.05, FLOOR), (10.45, 1.05), (10.98, 1.59), (11.4, 2.5), (11.93, 4.8), (12.23, RIM)]
    profile = [(0, 0), (8.85, 0), (9.1, .05), (9.25, .26), (10, .36), (10.76, .64),
               (11.48, 1.28), (11.98, 2.4), (12.6, 4.8), (12.92, 6.42),
               (12.87, 6.71), (12.63, 6.9), (12.42, 6.88), *reversed(cavity), (0, FLOOR)]
    shell = lathe('Glazed stoneware', profile, '#276875', parent=body, n=96)
    shell['cavity'] = cavity
    shell.data.materials.append(mat('#e2eade'))
    shell.data.materials.append(mat('#70c9be'))
    for face in shell.data.polygons:
        if face.index >= 11*96:
            face.material_index = 1
        elif 9*96 <= face.index < 11*96:
            face.material_index = 2
    for z, r in [(5.64, 12.77), (5.98, 12.84)]:
        tube('Slip band', [(r*cos(i*tau/96), r*sin(i*tau/96), z) for i in range(97)], .064, '#90dbca', body)
    return shell
