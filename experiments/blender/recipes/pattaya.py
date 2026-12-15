"""Pattaya fried rice and a four-sided omelette parcel."""

from functools import partial

from operations.beat_eggs import beat_pair
from operations.cook_omelette import pour_and_tilt, toss_omelette
from operations.fry_chicken import fry_chicken, fry_shallots
from operations.grid_dice import dice_in_strips
from operations.omelette_parcel import centre_rice, enclose_rice, invert_parcel
from operations.preheat import heat_skillet
from operations.season_fried_rice import finish_fried_rice
from operations.stir_fry_prep import (
    cut_chilli_and_scallion,
    mince_peppers_and_garlic,
    slice_shallots,
)
from recipes.step import Step

STEPS = {
    1: Step(mince_peppers_and_garlic, (
        (1, 'Garlic flesh*'), (33, 'Blade'), (55, 'Edge'), (105, 'Jalapeño skin*'),
    )),
    2: Step(slice_shallots, (
        (1, 'Shallot skin*'), (29, 'Blade'), (50, 'Edge'), (105, 'Shallot ring*'),
    )),
    3: Step(dice_in_strips, (
        (1, 'Carrot dice*'), (14, 'Blade'), (60, 'Edge'), (105, 'Carrot dice*'),
    )),
    4: Step(cut_chilli_and_scallion, (
        (1, 'Red chilli*'), (33, 'Blade'), (57, 'Edge'), (105, 'Green onion*'),
    )),
    5: Step(partial(dice_in_strips, chicken=True), (
        (1, 'Chicken fillet*'), (20, 'Blade'), (68, 'Edge'), (105, 'Chicken fillet*'),
    )),
    6: Step(heat_skillet, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    7: Step(fry_shallots, (
        (1, 'Shallot flesh*'), (29, 'Minced garlic*'), (67, 'Turner blade'), (105, 'Shallot flesh*'),
    ), half_frames=True),
    8: Step(fry_chicken, (
        (1, 'Chicken fillet*'), (42, 'Green pea*'), (59, 'Carrot cube*'), (84, 'Turner blade'),
        (105, 'Chicken fillet*'),
    ), half_frames=True),
    9: Step(finish_fried_rice, (
        (10, 'Cooked grain*'), (24, 'Cooked grain*'), (39, 'Long grains'),
        (43, 'Tomato sauce stream'), (55, 'Fish sauce stream'),
        (52, 'Pepper'), (81, 'Turner blade'),
    ), half_frames=True),
    10: Step(partial(heat_skillet, dose=.5), (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    11: Step(beat_pair, (
        (1, 'Raw yolk*'), (25, 'Whisk loop*'), (47, 'Custard streak*'), (105, 'Beaten eggs'),
    )),
    12: Step(pour_and_tilt, (
        (11, 'Dipping dish wall'), (25, 'Egg stream'), (39, 'Egg stream'), (105, 'Omelette'),
    ), half_frames=True),
    13: Step(toss_omelette, (
        (1, 'Omelette'), (30, 'Skillet'), (45, 'Omelette'), (105, 'Omelette'),
    ), half_frames=True),
    14: Step(centre_rice, (
        (1, 'Rice mound'), (32, 'Long grains'), (58, 'Omelette'), (73, 'Draining rib*'), (105, 'Long grains'),
    ), half_frames=True),
    15: Step(enclose_rice, (
        (1, 'Long grains'), (21, 'Omelette'), (45, 'Omelette'), (67, 'Omelette'), (105, 'Omelette'),
    )),
    16: Step(invert_parcel, (
        (1, 'Omelette'), (27, 'Porcelain well'), (51, 'Skillet'), (87, 'Porcelain well'), (105, 'Omelette'),
    ), half_frames=True),
}
