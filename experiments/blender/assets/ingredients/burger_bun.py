"""Split bakery roll with a flat heel, open crumb and domed glazed crown."""

from assets.ingredients.bread import crumb, crust
from core.primitives import lathe

HEEL = 1.86


def bun(seed):
    golden, interior = crust(seed), crumb(seed)
    lower = lathe('Bun heel', [(0, 0), (3.85, 0), (4.38, .11), (4.67, .37),
                               (4.74, .82), (4.82, 1.66), (4.76, HEEL), (4.58, HEEL), (0, HEEL)], golden)
    upper = lathe('Bun crown', [(0, 0), (4.58, 0), (4.76, 0), (4.85, .12), (4.91, .56),
                                (4.75, 1.34), (4.42, 1.95), (3.89, 2.45), (3.03, 2.86),
                                (1.79, 3.13), (.76, 3.22), (0, 3.25)], golden)
    for half, cut in ((upper, slice(0, 80)), (lower, slice(-80, None))):
        half.data.materials.append(interior)
        for face in half.data.polygons[cut]:
            face.material_index = 1
            face.use_smooth = False
    return lower, upper
