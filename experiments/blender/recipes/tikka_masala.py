"""Chicken tikka masala: cooked tikka warmed in a single skillet of tomato curry."""

from functools import partial

from operations.curry import heat_tikka, loosen_pastes
from operations.curry_prep import chop_chiles, chop_tomatoes, reserve_and_chop
from operations.cut import chop
from operations.preheat import heat_skillet
from operations.serve_curry import garnish_and_serve
from operations.stir_fry import brown_aromatics
from operations.tomato_curry import cream_curry, simmer_tomatoes
from recipes.step import Step

STEPS = {
    1: Step(partial(chop, cloves=4), (
        (1, 'Aromatic*'), (34, 'Blade'), (34, 'Edge'), (105, 'Aromatic*'),
    )),
    2: Step(chop_chiles, (
        (1, 'Jalapeño skin*'), (33, 'Edge'), (55, 'Blade'), (105, 'Jalapeño skin*'),
    )),
    3: Step(chop_tomatoes, (
        (1, 'Reserved juice'), (37, 'Blade'), (58, 'Edge'), (105, 'Peeled tomato*'),
    )),
    4: Step(reserve_and_chop, (
        (15, 'Coriander leaf*'), (34, 'Blade'), (58, 'Edge'), (105, 'Coriander leaf*'),
    )),
    5: Step(heat_skillet, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    6: Step(brown_aromatics, (
        (1, 'Onion flesh*'), (25, 'Minced garlic*'), (67, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    7: Step(loosen_pastes, (
        (11, 'Curry paste*'), (36, 'Tandoori paste*'), (56, 'Water stream'),
        (77, 'Turner blade'), (105, 'Blended paste'),
    ), half_frames=True),
    8: Step(heat_tikka, (
        (1, 'Grilled chicken tikka*'), (33, 'Grilled chicken tikka*'), (72, 'Turner blade'),
        (105, 'Grilled chicken tikka*'),
    ), half_frames=True),
    9: Step(simmer_tomatoes, (
        (18, 'Peeled tomato*'), (34, 'Tomato juice stream'), (58, 'Malt vinegar stream'),
        (73, 'Tomato paste'), (99, 'Bubble*'),
    ), half_frames=True),
    10: Step(cream_curry, (
        (23, 'Single cream stream'), (32, 'Garam masala'), (56, 'Coriander leaf*'),
        (76, 'Cream swirl*'), (87, 'Turner blade'),
    ), half_frames=True),
    11: Step(garnish_and_serve, (
        (1, 'Grilled chicken tikka*'), (24, 'Coriander leaf*'), (61, 'Leaf stalk*'),
        (105, 'Creamy tomato gravy'), (105, 'Coriander leaf*'),
    ), half_frames=True),
}
