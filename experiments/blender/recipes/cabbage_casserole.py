"""Savoy cabbage, browned pork and beef, kidney beans and a golden egg and cheese crust."""

from functools import partial

from operations.beat_eggs import beat_pair
from operations.covered_gratin import covered, finish
from operations.fresh_cabbage import shred
from operations.grate_mozzarella import grate_mozzarella
from operations.gratin_topping import pour_eggs, scatter
from operations.grease_dish import butter_dish
from operations.savoy_mixture import fold, spread
from operations.savoy_skillet import brown, season
from operations.steep_cabbage import drain, steep
from recipes.preparations import PREHEAT_OVEN
from recipes.step import Step

STEPS = {
    1: Step(partial(shred, savoy=True), (
        (1, 'Cabbage heart*'), (28, 'Blade'), (77, 'Cabbage ribbons*'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    2: Step(steep, (
        (1, 'Cabbage ribbons*'), (24, 'Broth stream'), (47, 'Rising steam*'),
        (73, 'Lid collar'), (105, 'Enamel knob'),
    ), half_frames=True),
    3: Step(drain, (
        (1, 'Cabbage ribbons*'), (37, 'Stock into sieve'), (53, 'Cabbage ribbons*'),
        (70, 'Draining water*'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    4: PREHEAT_OVEN,
    5: Step(brown, (
        (1, 'Butter pat'), (23, 'Melted butter'), (39, 'Mince crumble*'),
        (73, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    6: Step(season, (
        (24, 'Salt jar'), (34, 'Salt crystal*'), (69, 'Pepper jar'), (84, 'Peppercorn*'),
    ), half_frames=True),
    7: Step(fold, (
        (1, 'Mince crumble*'), (24, 'Cabbage ribbons*'), (50, 'Scoop floor'),
        (63, 'Kidney bean*'), (88, 'Turner blade'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    8: Step(butter_dish, (
        (1, 'Butter pat'), (34, 'Butter pat'), (69, 'Butter streak*'), (105, 'Butter streak*'),
    )),
    9: Step(spread, (
        (1, 'Skillet grip'), (37, 'Cabbage ribbons*'), (56, 'Kidney bean*'),
        (82, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    10: Step(partial(grate_mozzarella, yellow=True), (
        (1, 'Yellow cheese'), (36, 'Coarse teeth'), (47, 'Yellow cheese'), (105, 'Cheese shred*'),
    ), half_frames=True),
    11: Step(scatter, (
        (1, 'Cheese shred*'), (32, 'Maple'), (58, 'Cheese shred*'), (105, 'Cheese shred*'),
    ), half_frames=True),
    12: Step(partial(beat_pair, eggs=3), (
        (1, 'Raw yolk*'), (25, 'Whisk loop*'), (47, 'Custard streak*'), (105, 'Beaten eggs'),
    ), half_frames=True),
    13: Step(pour_eggs, (
        (1, 'Beaten eggs'), (28, 'Egg stream'), (67, 'Egg stream'), (105, 'Egg glaze*'),
    ), half_frames=True),
    14: Step(covered, (
        (1, 'Stoneware dome'), (10, 'Enamel knob'), (35, 'Door handle'), (105, 'Stoneware dome'),
    ), half_frames=True),
    15: Step(finish, (
        (1, 'Stoneware dome'), (12, 'Door handle'), (34, 'Enamel knob'),
        (65, 'Door handle'), (94, 'Rising steam*'), (105, 'Cheese shred*'),
    ), half_frames=True),
}
