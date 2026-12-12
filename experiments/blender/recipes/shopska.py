"""Shopska salad: slice, combine and dress the vegetables without tossing the feta."""

from functools import partial

from assets.ingredients.salad_cuts import cucumber, onion, pepper, tomato
from operations.combine import combine
from operations.garnish import crumble, dress, olive_oil, salt, scatter
from operations.salad_prep import chop_parsley, cut_bites, slice_salad
from recipes.step import Step

LAYERS = (
    (tomato, pepper, tomato),
    (cucumber, tomato, pepper, cucumber),
    (onion, cucumber, tomato, pepper, cucumber, tomato, onion),
)

SALTED = (salt,)
DRESSED = (*SALTED, olive_oil)
WITH_FETA = (*DRESSED, crumble)


STEPS = {
    1: Step(slice_salad, (
        (25, 'Blade'), (25, 'Walnut handle'), (105, 'Seed centre*'), (105, 'Onion layer*'),
    )),
    2: Step(cut_bites, (
        (16, 'Edge'), (61, 'Blade'), (105, 'Tomato peel*'), (105, 'Pepper skin*'),
    )),
    3: Step(partial(combine, layers=LAYERS), (
        (70, 'Cucumber rind.005'), (105, 'Red onion.002'), (105, 'Tomato.021'), (105, 'Bell pepper.011'),
    ), half_frames=True, high_view=True),
    4: Step(partial(dress, layers=LAYERS, toppings=SALTED), (
        (28, 'Salt jar'), (55, 'Salt cap'), (75, 'Salt crystal*'), (105, 'Salt crystal*'),
    ), half_frames=True),
    5: Step(partial(dress, layers=LAYERS, toppings=DRESSED), (
        (25, 'Olive glass'), (46, 'Oil stream'), (105, 'Oil dressing*'),
    )),
    6: Step(partial(dress, layers=LAYERS, toppings=WITH_FETA), (
        (1, 'Crumbled feta*'), (52, 'Crumbled feta*'), (105, 'Crumbled feta*'),
    ), half_frames=True),
    7: Step(chop_parsley, (
        (25, 'Blade'), (25, 'Edge'), (105, 'Parsley leaflet*'),
    )),
    8: Step(partial(dress, layers=LAYERS, toppings=(*WITH_FETA, scatter), serve=True), (
        (1, 'Chopped parsley*'), (48, 'Maple paddle'), (105, 'Chopped parsley*'),
    ), half_frames=True),
}
