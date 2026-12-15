"""Zucchini and chickpea curry: return both batches to the mushroom pan."""

from functools import partial

from operations.clean_mushrooms import clean
from operations.coconut_skillet import (
    add_batches,
    bring_to_boil,
    milk_and_broth,
    red_curry,
    season_curry,
)
from operations.drain_pulses import drain_chickpeas
from operations.half_rounds import mushroom_halves, peel_and_chop, wash_trim_and_slice
from operations.prep_sequence import sequence
from operations.scallion_prep import wash_and_slice
from operations.tip_skillet import transfer
from operations.vegetable_skillets import (
    fry_batch,
    mushrooms,
    onions,
    scallions,
    zucchini,
)
from recipes.step import Step


def clean_and_slice(view):
    sequence(view, (32, clean), (105, mushroom_halves))


STEPS = {
    1: Step(clean_and_slice, (
        (11, 'Mushroom brush'), (32, 'Chestnut cap*'), (44, 'Blade'),
        (70, 'Edge'), (105, 'Chestnut cap*'),
    ), half_frames=True),
    2: Step(peel_and_chop, (
        (7, 'Onion skin*'), (24, 'Garlic paper*'), (39, 'Peeled garlic'),
        (54, 'Blade'), (77, 'Walnut handle'), (105, 'Aromatic*'),
    ), half_frames=True),
    3: Step(drain_chickpeas, (
        (1, 'Can wall'), (33, 'Brine stream'), (65, 'Chickpea*'),
        (74, 'Draining water*'), (105, 'Wire mesh'), (105, 'Chickpea*'),
    ), half_frames=True),
    4: Step(partial(fry_batch, ingredient=onions), (
        (11, 'Oil stream'), (24, 'Heat indicator'), (48, 'Onion flesh*'),
        (79, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    5: Step(partial(fry_batch, ingredient=mushrooms), (
        (16, 'Chestnut cap*'), (38, 'Minced garlic*'), (55, 'Mushroom juices'),
        (73, 'Turner blade'), (105, 'Chestnut cap*'),
    ), half_frames=True),
    6: Step(wash_trim_and_slice, (
        (9, 'Running water'), (27, 'Blade'), (36, 'Stem collar'), (48, 'Edge'),
        (78, 'Walnut handle'), (105, 'Zucchini half-moon*'),
    ), half_frames=True),
    7: Step(partial(fry_batch, ingredient=zucchini), (
        (12, 'Oil stream'), (25, 'Skillet grip'), (49, 'Zucchini half-moon*'),
        (81, 'Turner blade'), (105, 'Zucchini half-moon*'),
    ), half_frames=True),
    8: Step(partial(transfer, ingredient=zucchini), (
        (1, 'Skillet grip.001'), (18, 'Chestnut cap*'), (38, 'Zucchini half-moon*'),
        (55, 'Rolled rim.001'), (105, 'Zucchini half-moon*'),
    ), half_frames=True),
    9: Step(wash_and_slice, (
        (12, 'Running water'), (34, 'Paper towel*'), (64, 'Blade'), (105, 'Scallion ring*'),
    ), half_frames=True),
    10: Step(partial(fry_batch, ingredient=scallions), (
        (12, 'Oil stream'), (25, 'Skillet grip'), (47, 'Scallion ring*'),
        (83, 'Turner blade'), (105, 'Scallion ring*'),
    ), half_frames=True),
    11: Step(add_batches, (
        (1, 'Skillet grip.001'), (27, 'Scallion ring*'), (56, 'Zucchini half-moon*'),
        (74, 'Chickpea*'), (105, 'Chickpea*'),
    ), half_frames=True),
    12: Step(milk_and_broth, (
        (9, 'Can wall'), (27, 'Coconut stream'), (53, 'Coconut broth'),
        (71, 'Grip'), (78, 'Water jet'), (105, 'Coconut broth'),
    ), half_frames=True),
    13: Step(season_curry, (
        (25, 'Salt jar'), (34, 'Salt crystal*'), (68, 'Pepper jar'), (79, 'Peppercorn*'),
    ), half_frames=True),
    14: Step(bring_to_boil, (
        (28, 'Dial'), (42, 'Turner blade'), (77, 'Stock bubble*'), (105, 'Rising steam*'),
    ), half_frames=True),
    15: Step(red_curry, (
        (13, 'Sample cup'), (28, 'Red curry paste'), (50, 'Cream swirl*'),
        (70, 'Turner blade'), (105, 'Red coconut curry'),
    ), half_frames=True),
}
