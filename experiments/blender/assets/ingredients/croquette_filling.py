"""One moist portion in a crêpe's local coordinates, with embedded mince or egg and Gouda."""

from dataclasses import dataclass
from math import cos, sin, tau
from random import Random

import numpy as np

from assets.ingredients.crepe import THICKNESS
from core.materials import finish, mat
from core.primitives import mesh


@dataclass(frozen=True)
class Portion:
    radius: float
    centre: float
    depth: float
    height: float
    palette: tuple[str, ...]

    def dome(self, y):
        return self.height*np.sqrt(np.maximum(0, 1-((y-self.centre)/self.depth)**2))


MEAT = Portion(11.5, -2.52, 4.12, 1.21,
               ('#a45b33', '#824729', '#bf7a46', '#eb7825', '#efbf67', '#5a301e'))
MUSHROOM = Portion(12, -5.17, 2.15, 2.26,
                   ('#b58b63', '#855538', '#fff2d6', '#f6bd35', '#ffdb74', '#387237'))


def filling(spec):
    rng = Random(134)
    vertices, faces, shades = [], [], []

    def connect(first, count, rows, color):
        for i in range(rows-1):
            for j in range(count):
                k = first+i*count+j
                m = first+i*count+(j+1)%count
                faces.append((k, m, m+count, k+count))
        faces.extend((tuple(range(first, first+count)), tuple(range(len(vertices)-count, len(vertices)))))
        shades.extend([color]*((rows-1)*count+2))

    def crown(x, y):
        return spec.dome(y)*(1-.26*(abs(x)/4.86)**8)+.055*cos(3*x+2*y)+.037*sin(5*y-2*x)

    # The flat underside bears on the full width of the sheet. The lower edge
    # turns in slightly so the two side creases can close around the ends.
    for i in range(45):
        x = (i-22)*.219
        for j in range(44):
            a = tau*j/44
            y = spec.centre+spec.depth*cos(a)*(.99-.07*(x/4.86)**8)
            z = max(.064, crown(x, y)+rng.uniform(-.041, .041)) if j <= 22 else 0
            vertices.append((x, y, THICKNESS+z))
    connect(0, 44, 45, 0)

    # All the small pieces are joined into this same deforming mesh. Caps,
    # chopped whites, yolk, fine cheese strips and parsley each keep their cut.
    for i in range(176 if spec is MUSHROOM else 384):
        if spec is MUSHROOM:
            index = rng.choice((1, 1, 1, 2, 2, 3, 4, 4, 4, 5))
            dx, dy, dz = ((.56, .34, .21), (.33, .29, .21), (.24, .24, .18),
                          (.57, .086, .09), (.2, .119, .061))[index-1]
        else:
            index = rng.choice((1, 1, 1, 2, 2, 2, 2, 3, 4, 5))
            dx, dy, dz = (.09, .069, .05) if index == 5 else (.23, .171, .126)
        size = rng.uniform(.72, 1.12)
        x = rng.uniform(-4.33, 4.33)
        y = spec.centre+spec.depth*rng.uniform(-.89, .89)
        z = THICKNESS+crown(x, y)-.036
        yaw = rng.random()*tau
        first = len(vertices)
        for height, width in ((-.86, .68), (.14, 1), (.91, .72)):
            for j in range(6):
                a = tau*j/6
                u, v = size*width*dx*cos(a), size*width*dy*sin(a)
                vertices.append((x+u*cos(yaw)-v*sin(yaw), y+u*sin(yaw)+v*cos(yaw),
                                 z+size*height*dz+.13*u))
        connect(first, 6, 3, index)
    # Round off the shoulders and break the perimeter into little ridges of
    # mince. Warp inclusions with the paste, keeping the bearing face at z=.16.
    x, y, z = np.asarray(vertices).T
    u, v = x/4.86, (y-spec.centre)/spec.depth
    ripple = .093*np.sin(3*x+4*y)+.053*np.cos(7*x-y)+.054*np.cos(8*y+x)
    shoulder = np.clip(1-.72*u**8, .18, 1)
    vertices = np.column_stack((
        x*(1-.28*v**2)+ripple*u,
        spec.centre+(y-spec.centre)*(1-.26*u**2)+ripple*v,
        THICKNESS+(z-THICKNESS)*shoulder*(1+.73*ripple),
    ))
    body = mesh('Savoury filling', vertices, faces, finish('Moist stuffing', spec.palette[0], .51), smooth=True)
    for color in spec.palette[1:]:
        body.data.materials.append(mat(color))
    body.data.polygons.foreach_set('material_index', np.asarray(shades, dtype='i'))
    return body, vertices
