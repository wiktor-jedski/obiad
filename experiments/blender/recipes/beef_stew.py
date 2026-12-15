"""Beef stew: sear the chuck in batches, deglaze and braise."""

from functools import partial

from operations.braise_finish import add_spices, braise, finish_stew, reduce
from operations.braise_pour import pour_pan, top_up
from operations.carrot_rounds import rinse_and_peel, thick_rounds
from operations.chuck_batches import sear_batches
from operations.chuck_prep import blot_steaks, cube_steaks
from operations.deglaze import GARLIC, ONION, PAPRIKA, PASTE, WATER, pan_sauce
from operations.preheat import heat_skillet
from recipes.preparations import (
    boil_kettle,
    chop_onions_and_garlic,
    peel_onions_and_garlic,
)
from recipes.step import Step

STEPS = {
    1: Step(blot_steaks, (
        (1, 'Beef steak*'), (45, 'Paper towel*'), (105, 'Beef steak*'),
    )),
    2: Step(cube_steaks, (
        (1, 'Beef steak*'), (19, 'Blade'), (50, 'Chuck strip*'), (105, 'Beef cube*'),
    ), half_frames=True),
    3: peel_onions_and_garlic(bulbs=2, cloves=2),
    4: chop_onions_and_garlic(bulbs=2, cloves=2),
    5: Step(rinse_and_peel, (
        (11, 'Running water'), (52, 'Peeler blade'), (84, 'Vegetable peel*'), (105, 'Peeled carrot*'),
    ), half_frames=True),
    6: Step(thick_rounds, (
        (1, 'Root*'), (37, 'Blade'), (68, 'Edge'), (105, 'Root*'),
    )),
    7: boil_kettle(700),
    8: Step(heat_skillet, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    9: Step(sear_batches, (
        (7, 'Beef cube*'), (15, 'Turner rib*'), (43, 'Turner grip'),
        (70, 'Turner rib*'), (105, 'Beef cube*'),
    ), half_frames=True),
    10: Step(partial(pan_sauce, stage=ONION), (
        (1, 'Onion flesh*'), (32, 'Maple'), (69, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    11: Step(partial(pan_sauce, stage=GARLIC), (
        (1, 'Minced garlic*'), (23, 'Maple'), (63, 'Turner blade'), (105, 'Minced garlic*'),
    ), half_frames=True),
    12: Step(partial(pan_sauce, stage=PASTE), (
        (8, 'Tomato paste'), (30, 'Tomato paste'), (58, 'Turner blade'), (105, 'Blended paste'),
    ), half_frames=True),
    13: Step(partial(pan_sauce, stage=PAPRIKA), (
        (9, 'Sweet paprika'), (25, 'Ground spice*'), (61, 'Turner blade'), (105, 'Blended paste'),
    ), half_frames=True),
    14: Step(partial(pan_sauce, stage=WATER), (
        (1, 'Browned bits*'), (34, 'Water jet'), (73, 'Turner blade'), (105, 'Pan juices'),
    ), half_frames=True),
    15: Step(pour_pan, (
        (1, 'Deglazed jus'), (38, 'Onion flesh*'), (52, 'Pan stream'), (105, 'Beef cube*'),
    ), half_frames=True),
    16: Step(top_up, (
        (1, 'Jug water'), (44, 'Water jet'), (73, 'Water jet'), (105, 'Braising liquid'),
    ), half_frames=True),
    17: Step(add_spices, (
        (9, 'Allspice berry*'), (18, 'Bay blade'), (46, 'Root*'), (91, 'Salt crystal*'), (105, 'Heart*'),
    ), half_frames=True),
    18: Step(braise, (
        (21, 'Lid collar'), (36, 'Heat indicator'), (55, 'Beech paddle'), (105, 'Glass dome'),
    ), half_frames=True),
    19: Step(reduce, (
        (1, 'Enamel knob'), (51, 'Braising liquid'), (66, 'Rising steam*'), (105, 'Beef cube*'),
    )),
    20: Step(finish_stew, (
        (13, 'Pepper grinder'), (50, 'Marjoram'), (82, 'Fine salt'), (105, 'Seasoning flake*'),
    ), half_frames=True),
}
