"""Radish pie with layered phyllo pastry and a savoury custard."""

from functools import partial

from operations.baked_toppings import (
    bake_again,
    cool_pie,
    finish_pie,
    scatter_nuts,
)
from operations.butter import melt
from operations.chop_aromatics import onion_and_parsley
from operations.dice_radishes import dice
from operations.egg_cream import beat_cream
from operations.fill_pastry import transfer
from operations.grease_tin import grease
from operations.line_pastry import line_pan
from operations.radish_prep import (
    cool_radishes,
    oil_radishes,
    roast_radishes,
    trim,
    wash,
)
from operations.saute_roots import saute
from operations.set_custard import crumble_chevre, first_bake, pour_custard
from recipes.preparations import PREHEAT_OVEN
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: Step(wash, (
        (1, 'Radish greens*'), (32, 'Running water'), (63, 'Radish skin*'), (94, 'Draining water*'),
    )),
    3: Step(trim, (
        (1, 'Radish greens*'), (31, 'Blade'), (44, 'Edge'), (105, 'Radish skin*'),
    )),
    4: Step(oil_radishes, (
        (1, 'Radish skin*'), (26, 'Oil stream'), (53, 'Olive glass'), (105, 'Oil on peel*'),
    ), half_frames=True),
    5: Step(roast_radishes, (
        (1, 'Radish skin*'), (32, 'Door handle'), (52, 'Pilot light*'), (105, 'Radish skin*'),
    ), half_frames=True),
    6: Step(cool_radishes, (
        (1, 'Rising steam*'), (48, 'Radish skin*'), (75, 'Shelf edge*'), (105, 'Dipping dish wall'),
    ), half_frames=True),
    7: Step(dice, (
        (1, 'Diced radish*'), (14, 'Blade'), (76, 'Edge'), (105, 'Diced radish*'),
    )),
    8: Step(grease, (
        (1, 'Butter pat'), (24, 'Butter trail'), (61, 'Butter pat'), (105, 'Buttered base'),
    )),
    9: Step(line_pan, (
        (1, 'Phyllo sheet'), (37, 'Phyllo sheet*'), (74, 'Phyllo sheet*'), (105, 'Phyllo sheet*'),
    )),
    10: Step(onion_and_parsley, (
        (1, 'Aromatic*'), (32, 'Blade'), (76, 'Walnut handle'), (105, 'Parsley leaflet*'),
    )),
    11: Step(melt, (
        (7, 'Butter pat'), (42, 'Heat indicator'), (58, 'Butter pat'), (105, 'Butter pool'),
    )),
    12: Step(partial(saute, roots=False), (
        (1, 'Onion flesh*'), (23, 'Maple'), (68, 'Turner blade'), (105, 'Onion layers*'),
    ), half_frames=True),
    13: Step(partial(saute, roots=True), (
        (1, 'Roasted radish cube*'), (29, 'Maple'), (54, 'Dry sherry stream'),
        (84, 'Turner blade'), (105, 'Roasted radish cube*'),
    ), half_frames=True),
    14: Step(transfer, (
        (1, 'Skillet grip'), (24, 'Heating element'), (58, 'Roasted radish cube*'),
        (105, 'Phyllo sheet*'),
    ), half_frames=True),
    15: Step(beat_cream, (
        (1, 'Raw yolk*'), (31, 'Whisk grip'), (56, 'Custard streak*'), (105, 'Egg cream'),
    )),
    16: Step(pour_custard, (
        (1, 'Beaten cream'), (31, 'Egg mixture stream'), (58, 'Egg mixture stream'),
        (105, 'Savoury custard'),
    ), half_frames=True),
    17: Step(crumble_chevre, (
        (1, 'Goat cheese*'), (36, 'Goat cheese*'), (67, 'Goat cheese*'), (105, 'Savoury custard'),
    ), half_frames=True),
    18: Step(first_bake, (
        (1, 'Goat cheese*'), (32, 'Door handle'), (52, 'Pilot light*'), (105, 'Phyllo sheet*'),
    ), half_frames=True),
    19: Step(scatter_nuts, (
        (1, 'Walnut kernel*'), (24, 'Maple'), (52, 'Walnut kernel*'), (105, 'Goat cheese*'),
    ), half_frames=True),
    20: Step(bake_again, (
        (1, 'Walnut kernel*'), (19, 'Pie tin wall'), (35, 'Door handle'), (105, 'Pilot light*'),
    ), half_frames=True),
    21: Step(finish_pie, (
        (8, 'Door handle'), (35, 'Walnut kernel*'), (72, 'Chopped parsley*'), (105, 'Phyllo sheet*'),
    ), half_frames=True),
    22: Step(cool_pie, (
        (1, 'Cork mat'), (21, 'Pie tin wall'), (38, 'Rising steam*'), (105, 'Chopped parsley*'),
    )),
}
