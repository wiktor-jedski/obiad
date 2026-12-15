"""Draw across a pair of potatoes and fan out the thin, starchy discs."""

from math import cos, sin

from assets.cookware.board import board
from assets.ingredients.potato import BOILER
from assets.ingredients.potato_slices import COUNT, THICKNESS, potato_slice
from assets.utensils.knife import knife
from core.camera import camera
from core.motion import ease, key
from core.timing import LAST
from operations.crosscuts import stroke


def slice_potatoes(view):
    board()
    tool = knife()
    camera((0, 0, 3.2), 46, 42 if view == 'main' else 56, 4)
    front = .8
    hits = [7+4*i for i in range(COUNT-1)]
    key(tool, 1, (-3, 5.7, 6.3))
    for i, hit in enumerate(hits):
        stroke(tool, hit, (-.8, front+(i+1)*THICKNESS), 0, 3, 5.38, 4)
    key(tool, LAST, (-3, 9.2, 5.4))
    for side in (-1, 1):
        for i in range(COUNT):
            piece = potato_slice(i)
            row = front+(i+.5)*THICKNESS
            vertices = [v.co for v in piece.data.vertices]
            # Slide the cut stack just clear at each strike. The two heels
            # stay on the uncut portion until the last pass of the edge.
            release = hits[min(i, COUNT-2)]
            for f in range(release, LAST+1):
                shift = sum(ease(f, t, t+4) for t in hits[i:])
                angle = -.84*ease(f, hits[-1]+4, LAST)
                base = -min(v.z*cos(angle)+v.y*sin(angle) for v in vertices)
                z = base+(BOILER.radius-base)*(1-ease(f, release, release+4))
                key(piece, f, (-1.1+side*(2.85+.47*shift), row-.57*shift, z), (angle, 0, 0))
