"""A low advancing liquid front, with dry grains reappearing from the outside in."""

from core.materials import translucent
from core.motion import key, scale_at
from core.primitives import arc, cyl, group, tube
from core.timing import FRAMES
from effects.liquids import liquid


def wash(pan, name, color, surface, extent):
    fluid = translucent(name, color, .67)
    fluid.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .14
    meniscus = liquid(group(name+' meniscus', parent=pan))
    cyl(name, (0, 0, -.22), 8.86, .44, fluid, .05, meniscus, n=96)
    for r, a in ((8.1, .41), (7.77, 1.53), (7.92, 3.28), (6.2, 5.2)):
        tube(name+' gleam', arc(r, a, a+.61, .016), .076, '#fff3bb', meniscus)
    for f in FRAMES:
        scale = extent(f)**.5
        key(meniscus, f, (0, 0, surface(f)))
        scale_at(meniscus, f, (scale, scale, 1 if scale else 0))
    return meniscus
