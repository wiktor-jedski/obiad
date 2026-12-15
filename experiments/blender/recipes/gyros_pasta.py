"""Gyros chicken with short pasta, broccoli and carrots."""

from functools import partial

from operations.broccoli_prep import divide, wash
from operations.gyros_bowl import add_garlic, add_strips, marinade
from operations.gyros_finish import combine, serve, warm
from operations.gyros_prep import (
    dry_carrots,
    peel_carrots,
    rinse_carrots,
    sticks,
    strips,
)
from operations.gyros_skillet import (
    braise,
    fry_meat,
    fry_vegetables,
    pour_stock,
    season_meat,
)
from operations.peel import peel_aromatics
from operations.peel_and_dice import peel_and_slice
from operations.penne import cook_tubes, drain_tubes
from operations.preheat import heat_skillet
from operations.prep_sequence import sequence
from operations.skimmer_portions import pour_off, reserve
from recipes.step import Step

STEPS = {
    1: Step(lambda view: sequence(view, (71, strips), (105, add_strips)), (
        (1, 'Breast trimming'), (9, 'Blade'), (44, 'Chicken fillet*'),
        (64, 'Blade'), (87, 'Chicken strip*'), (105, 'Glazed stoneware'),
    ), half_frames=True),
    2: Step(lambda view: sequence(view, (73, peel_and_slice), (105, partial(add_strips, onion=True))), (
        (1, 'Onion skin*'), (28, 'Blade'), (55, 'Growth ring*'),
        (82, 'Onion strip*'), (105, 'Chicken strip*'),
    ), half_frames=True),
    3: Step(lambda view: sequence(view, (29, partial(peel_aromatics, bulbs=0, cloves=1)), (105, add_garlic)), (
        (1, 'Garlic paper*'), (27, 'Peeled garlic'), (50, 'Press basket'),
        (71, 'Garlic strands*'), (105, 'Crushed garlic*'),
    ), half_frames=True),
    4: Step(marinade, (
        (9, 'Gyros seasoning'), (32, 'Sample cup.001'), (53, 'Oil stream'),
        (82, 'Beech handle'), (105, 'Chicken strip*'),
    ), half_frames=True),
    5: Step(lambda view: sequence(view, (32, wash), (105, divide)), (
        (12, 'Running water'), (38, 'Floret branch*'), (43, 'Blade'), (84, 'Blade'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    6: Step(lambda view: sequence(view, (29, peel_carrots), (48, rinse_carrots),
                                  (64, dry_carrots), (105, sticks)), (
        (6, 'Vegetable peel*'), (38, 'Running water'), (55, 'Paper towel*'),
        (79, 'Blade'), (105, 'Carrot stick*'),
    ), half_frames=True),
    7: Step(cook_tubes, (
        (14, 'Salt jar'), (40, 'Penne rigate*'), (61, 'Maple'), (97, 'Penne rigate*'),
    ), half_frames=True),
    8: Step(drain_tubes, (
        (1, 'Penne rigate*'), (54, 'Insulated grip*'), (91, 'Basket grid*'), (105, 'Penne rigate*'),
    ), half_frames=True),
    9: Step(fry_meat, (
        (1, 'Heat indicator'), (25, 'Glazed stoneware'), (42, 'Chicken strip*'),
        (73, 'Turner blade'), (105, 'Chicken strip*'),
    ), half_frames=True),
    10: Step(lambda view: sequence(view, (34, season_meat), (105, reserve)), (
        (6, 'Salt jar'), (23, 'Pepper jar'), (43, 'Skimmer grip'),
        (78, 'Chicken strip*'), (105, 'Porcelain well'), (105, 'Hot oil.001'),
    ), half_frames=True),
    11: Step(fry_vegetables, (
        (1, 'Hot oil'), (19, 'Carrot stick*'), (38, 'Broccoli floret*'),
        (72, 'Turner blade'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    12: Step(pour_stock, (
        (1, 'Jug wall'), (37, 'Water jet'), (73, 'Water jet'),
        (105, 'Shallow broth'), (105, 'Broccoli floret*'),
    )),
    13: Step(braise, (
        (1, 'Shallow broth'), (38, 'Turner blade'), (76, 'Carrot stick*'), (105, 'Broccoli floret*'),
    )),
    14: Step(lambda view: sequence(view, (68, partial(reserve, veg=True)), (105, pour_off)), (
        (1, 'Shallow broth'), (29, 'Skimmer grip'), (65, 'Broccoli floret*'),
        (86, 'Remaining broth stream'), (105, 'Reserved stock'),
    ), half_frames=True),
    15: Step(lambda view: sequence(view, (33, heat_skillet), (105, warm)), (
        (11, 'Oil stream'), (31, 'Hot oil'), (42, 'Insulated grip*'),
        (62, 'Penne rigate*'), (88, 'Turner blade'), (105, 'Penne rigate*'),
    ), half_frames=True),
    16: Step(lambda view: sequence(view, (68, combine), (105, serve)), (
        (11, 'Porcelain well'), (39, 'Porcelain well.001'), (60, 'Turner blade'),
        (79, 'Skimmer grip'), (105, 'Porcelain well.002'), (105, 'Broccoli floret*'),
    ), half_frames=True),
}
