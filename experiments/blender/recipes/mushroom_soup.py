"""Mushroom soup with buckwheat. Keep the pan contents continuous through serving."""

from functools import partial

from assets.ingredients.mushroom import slice_mushroom
from core.palette import CREAM
from operations.cover import pour_water
from operations.cut import chop, mushrooms
from operations.pan_ingredients import COOKED, COVERED, aromatics, toppings
from operations.rinse import rinse
from operations.saute import add_grains, cook_mushrooms, heat_oil, season, soften_onion
from operations.serve import serve
from operations.simmer import (
    add_parsley,
    add_vinegar,
    discard_bay,
    mix_cream,
    simmer_grains,
    warm_gently,
)
from operations.whisk import whisk_cream
from recipes.step import Step


def cover(view):
    pour_water(view, prepare=partial(aromatics, seasoned=True), final_level=COVERED)


def serve_hot(view):
    mushroom = partial(slice_mushroom, 'Served slice', .83, -.35, (0, 0, 0))
    serve(view, color=CREAM, initial_level=COOKED, garnish=toppings, portion=mushroom)


STEPS = {
    1: Step(chop, (
        (34, 'Blade'), (34, 'Edge'), (34, 'Walnut handle'), (105, 'Aromatic.013'),
    )),
    2: Step(mushrooms, (
        (32, 'Blade'), (32, 'Edge'), (32, 'Walnut handle'), (52, 'Chestnut cap.002'),
    )),
    3: Step(rinse, (
        (1, 'Hulled buckwheat'), (28, 'Running water'), (52, 'Draining water*'), (105, 'Wire mesh'),
    )),
    4: Step(heat_oil, (
        (1, 'Heat indicator'), (28, 'Oil stream'), (52, 'Oil stream'), (79, 'Heat indicator'),
        (79, 'Heating element'), (105, 'Oil in pan'),
    )),
    5: Step(soften_onion, (
        (28, 'Onion flesh*'), (63, 'Turner blade'), (79, 'Turner blade'), (105, 'Onion flesh*'),
    )),
    6: Step(cook_mushrooms, (
        (1, 'Pan slice 0 flesh'), (28, 'Diced aromatics*'), (79, 'Soft onion and pan juices'),
        (87, 'Juice glint*'), (105, 'Pan slice 0 flesh'),
    )),
    7: Step(season, (
        (28, 'Salt jar'), (28, 'Salt crystal*'), (79, 'Pepper jar'), (79, 'Peppercorn*'),
    )),
    8: Step(add_grains, (
        (17, 'Buckwheat*'), (28, 'Buckwheat*'), (52, 'Bay blade'), (66, 'Bay blade'), (79, 'Seasoning mound'),
        (91, 'Seasoning flake*'), (105, 'Buckwheat*'),
    ), half_frames=True),
    9: Step(cover, (
        (26, 'Water jet'), (54, 'Water jet'), (87, 'Rising stock'),
    )),
    10: Step(simmer_grains, (
        (20, 'Sample cup'), (45, 'Bubble'), (77, 'Heat indicator'), (89, 'Tender buckwheat*'),
    ), half_frames=True),
    11: Step(whisk_cream, (
        (1, 'Flour mound'), (28, 'Whisk loop*'), (52, 'Flour clump*'), (105, 'Sour cream'),
    )),
    12: Step(mix_cream, (
        (35, 'Sour cream stream'), (48, 'Sour cream stream'), (74, 'Cream swirl*'), (94, 'Beech paddle'),
    ), half_frames=True),
    13: Step(add_parsley, (
        (1, 'Chopped parsley*'), (32, 'Chopped parsley*'), (74, 'Beech handle'), (105, 'Chopped parsley*'),
    ), half_frames=True),
    14: Step(add_vinegar, (
        (1, 'Parchment label'), (35, 'Golden dash'), (49, 'Sample cup'), (105, 'Tasting sample'),
    ), half_frames=True),
    15: Step(warm_gently, (
        (1, 'Heat indicator'), (45, 'Heat indicator'), (87, 'Bubble'), (105, 'Rising steam*'),
    )),
    16: Step(discard_bay, (
        (1, 'Bay blade'), (35, 'Gripping pad*'), (56, 'Bay blade'), (69, 'Steel arm*'), (105, 'Bay blade'),
    ), half_frames=True),
    17: Step(serve_hot, (
        (34, 'Ladle cup'), (61, 'Served slice flesh'), (69, 'Soup stream'),
    ), half_frames=True),
}
