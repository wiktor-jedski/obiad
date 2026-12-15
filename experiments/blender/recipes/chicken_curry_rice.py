"""Golden long-grain rice with chicken and sautéed vegetables."""

from functools import partial

from operations.carrot_wash import peel_rinse
from operations.chicken_bowl import prepare, season
from operations.curry_pot import reheat, transfer
from operations.curry_skillet import fry_chicken, fry_vegetables, more_oil
from operations.dice_peppers import dice
from operations.grate_roots import grate_carrot
from operations.pepper_onion import blot
from operations.pepper_prep import halve
from operations.preheat import heat_skillet
from operations.sieve_rice import cook, drain
from recipes.preparations import PEEL_AND_DICE
from recipes.step import Step

STEPS = {
    1: Step(cook, (
        (10, 'Salt'), (31, 'Turmeric'), (54, 'Curry'), (81, 'Stock bubble*'), (105, 'Long grains'),
    )),
    2: Step(drain, (
        (22, 'Draining water*'), (38, 'Insert grip*'), (68, 'Long grains'), (105, 'Long grains'),
    ), half_frames=True),
    3: Step(prepare, (
        (4, 'Breast trimming'), (19, 'Blade'), (53, 'Edge'), (85, 'Chicken fillet*'), (105, 'Blending vessel'),
    ), half_frames=True),
    4: PEEL_AND_DICE,
    5: Step(season, (
        (11, 'Onion flesh*'), (28, 'Salt'), (47, 'Curry'), (64, 'Pepper'), (93, 'Beech paddle'),
        (105, 'Chicken fillet*'),
    ), half_frames=True),
    6: Step(heat_skillet, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    7: Step(fry_chicken, (
        (1, 'Blending vessel'), (33, 'Chicken fillet*'), (74, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    8: Step(transfer, (
        (1, 'Chicken fillet*'), (36, 'Turner blade'), (55, 'Spiced oil stream'), (75, 'Turner blade'),
        (105, 'Chicken fillet*'),
    ), half_frames=True),
    9: Step(halve, (
        (1, 'Bell pepper half*'), (18, 'Blade'), (62, 'Pepper core*'), (105, 'Bell pepper half*'),
    ), half_frames=True),
    10: Step(blot, (
        (1, 'Clean pepper*'), (13, 'Running water'), (74, 'Paper towel*'), (105, 'Clean pepper*'),
    )),
    11: Step(dice, (
        (1, 'Sweet pepper dice*'), (15, 'Blade'), (75, 'Edge'), (105, 'Sweet pepper dice*'),
    ), half_frames=True),
    12: Step(peel_rinse, (
        (18, 'Peeler blade'), (43, 'Vegetable peel*'), (83, 'Running water'), (105, 'Peeled carrot'),
    ), half_frames=True),
    13: Step(grate_carrot, ((24, 'Root feed'), (104, 'Coarse shreds')), half_frames=True),
    14: Step(more_oil, (
        (1, 'Browned traces*'), (31, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    15: Step(fry_vegetables, (
        (8, 'Sweet pepper dice*'), (31, 'Coarse shreds*'), (70, 'Turner blade'), (105, 'Coarse shreds*'),
    ), half_frames=True),
    16: Step(partial(fry_vegetables, frozen=True), (
        (1, 'Green peas*'), (34, 'Green peas*'), (77, 'Turner blade'), (105, 'Green peas*'),
    ), half_frames=True),
    17: Step(partial(transfer, greens=True), (
        (1, 'Coarse shreds*'), (33, 'Green peas*'), (46, 'Spiced oil stream'), (83, 'Turner blade'),
        (105, 'Chicken fillet*'),
    ), half_frames=True),
    18: Step(reheat, (
        (1, 'Heat indicator'), (41, 'Turner blade'), (73, 'Long grains'), (99, 'Rising steam*'),
        (105, 'Green peas*'),
    )),
}
