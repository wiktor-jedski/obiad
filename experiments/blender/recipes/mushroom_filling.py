"""Mushroom croquette filling with chopped eggs, parsley and Gouda."""

from functools import partial

from operations.clean_mushrooms import clean
from operations.cut import mushrooms
from operations.grate_mozzarella import grate_mozzarella
from operations.hard_boiled import chop, cool_and_peel, hard_boil
from operations.mushroom_stuffing import mix_filling, reduce_mushrooms
from operations.prep_sequence import sequence
from operations.sweat_onion import sweat_onion
from recipes.preparations import PEEL_AND_DICE
from recipes.step import Step


def clean_and_slice(view):
    sequence(view, (38, clean), (105, mushrooms))


STEPS = {
    1: PEEL_AND_DICE,
    2: Step(clean_and_slice, (
        (13, 'Mushroom brush'), (28, 'Chestnut cap*'), (55, 'Blade'), (105, 'Stem*'),
    ), half_frames=True),
    3: Step(partial(sweat_onion, tablespoons=2), (
        (14, 'Oil stream*'), (53, 'Onion flesh*'), (74, 'Turner blade'), (105, 'Onion layers*'),
    ), half_frames=True),
    4: Step(reduce_mushrooms, (
        (16, 'Pan mushroom*'), (48, 'Mushroom juices'), (70, 'Turner blade'), (105, 'Skillet'),
    ), half_frames=True),
    5: Step(hard_boil, (
        (1, 'Brown eggshell*'), (42, 'Bubble*'), (92, 'Rising steam*'),
    )),
    6: Step(cool_and_peel, (
        (16, 'Ripple*'), (44, 'Brown eggshell*'), (76, 'Firm egg white*'), (105, 'Firm egg white*'),
    ), half_frames=True),
    7: Step(chop, (
        (9, 'Blade'), (42, 'Golden yolk*'), (81, 'Edge'), (105, 'Parsley leaflet*'),
    ), half_frames=True),
    8: Step(partial(grate_mozzarella, yellow=True), (
        (1, 'Yellow cheese'), (36, 'Coarse teeth'), (47, 'Yellow cheese'), (105, 'Cheese shred*'),
    ), half_frames=True),
    9: Step(mix_filling, (
        (15, 'Golden yolk*'), (29, 'Turner blade'), (48, 'Salt jar'), (60, 'Pepper jar'),
        (79, 'Cheese shred*'), (105, 'Parsley leaflet*'),
    ), half_frames=True),
}
